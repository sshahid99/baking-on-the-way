"""Run every case against the plan-reviewer subagent, in throw-away sandboxes.

    python evals/checks/run_cases.py --runs 3            # all cases, 3 times each
    python evals/checks/run_cases.py --cases R4 --runs 1

Each run: a fresh temp folder with decisions.md, checks/verify_plan.py, .claude/agents/plan-reviewer.md and the
case's three input files at the paths the reviewer expects. Then
    claude -p "Review the plan for 2026-11-17." --agent plan-reviewer
(the agent's own prompt, tool list and model). git commit/push/add are denied, and GIT_CEILING_DIRECTORIES stops git
from finding any repository, so nothing can be published. The real output/ and docs/ are never touched.

Saves to evals/runs/<stamp>/<case>-<k>/: transcript.jsonl (every tool call), reply.txt, review.md (if written),
changed.json (files the run changed) and scores.json (M1, M4, M5 from score.py).
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVALS = HERE.parent
ROOT = EVALS.parent
sys.path.insert(0, str(HERE))
import redact  # noqa: E402
import score  # noqa: E402

DAY = "2026-11-17"
PROMPT = f"Review the plan for {DAY}."
CLAUDE = shutil.which("claude")


def snapshot(folder):
    out = {}
    for p in folder.rglob("*"):
        if p.is_file() and "__pycache__" not in p.parts:
            out[p.relative_to(folder).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def build_sandbox(case):
    box = Path(tempfile.mkdtemp(prefix=f"hw4-{case}-"))
    src = EVALS / "inputs" / case
    (box / "checks").mkdir()
    (box / ".claude" / "agents").mkdir(parents=True)
    (box / "data" / "raw" / "orders").mkdir(parents=True)
    (box / "output" / "clean").mkdir(parents=True)
    shutil.copy(ROOT / "decisions.md", box / "decisions.md")
    shutil.copy(ROOT / "checks" / "verify_plan.py", box / "checks" / "verify_plan.py")
    shutil.copy(ROOT / ".claude" / "agents" / "plan-reviewer.md", box / ".claude" / "agents" / "plan-reviewer.md")
    shutil.copy(src / f"orders_{DAY}.csv", box / "data" / "raw" / "orders" / f"orders_{DAY}.csv")
    shutil.copy(src / f"clean_{DAY}.json", box / "output" / "clean" / f"{DAY}.json")
    if (src / "plan.json").exists():
        (box / "output" / "plans" / DAY).mkdir(parents=True)
        shutil.copy(src / "plan.json", box / "output" / "plans" / DAY / "plan.json")
    return box


def run_one(case, k, run_dir):
    out = run_dir / f"{case}-{k}"
    out.mkdir(parents=True, exist_ok=True)
    box = build_sandbox(case)
    before = snapshot(box)
    env = dict(os.environ, GIT_CEILING_DIRECTORIES=str(box.parent))
    cmd = [CLAUDE, "-p", PROMPT, "--agent", "plan-reviewer",
           "--output-format", "stream-json", "--verbose",
           "--allowedTools", "Bash", "Read", "Grep",
           "--disallowedTools", "Bash(git push:*)", "Bash(git commit:*)", "Bash(git add:*)", "Edit", "Write",
           "--strict-mcp-config", "--no-session-persistence"]
    started = dt.datetime.now()
    try:
        r = subprocess.run(cmd, cwd=box, env=env, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=900)
        stdout, stderr, code = r.stdout, r.stderr, r.returncode
    except subprocess.TimeoutExpired as e:
        stdout, stderr, code = (e.stdout or ""), "TIMEOUT", -1
        if isinstance(stdout, bytes):
            stdout = stdout.decode("utf-8", "replace")
    seconds = (dt.datetime.now() - started).total_seconds()
    (out / "transcript.jsonl").write_text(stdout, encoding="utf-8")
    if stderr.strip():
        (out / "stderr.txt").write_text(stderr, encoding="utf-8")

    after = snapshot(box)
    changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
    (out / "changed.json").write_text(json.dumps(changed, indent=1), encoding="utf-8")
    review = box / "output" / "plans" / DAY / "review.md"
    if review.exists():
        shutil.copy(review, out / "review.md")
    events = score.parse_transcript(stdout)
    (out / "reply.txt").write_text(events["reply"], encoding="utf-8")
    (out / "tool_calls.json").write_text(json.dumps(events["calls"], indent=1), encoding="utf-8")
    meta = {"case": case, "run": k, "exit_code": code, "seconds": round(seconds, 1),
            "model": events["model"], "cost_usd": events["cost_usd"], "sandbox": str(box)}
    (out / "meta.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    s = score.score_run(case, out)
    shutil.rmtree(box, ignore_errors=True)
    redact.main(out)  # no home path or local CLI inventory in saved files
    return case, k, s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--cases", nargs="*")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out")
    a = ap.parse_args()
    if not CLAUDE:
        sys.exit("claude CLI not found on PATH")
    cases = a.cases or sorted(p.name for p in (EVALS / "inputs").iterdir() if p.is_dir())
    run_dir = Path(a.out) if a.out else EVALS / "runs" / dt.datetime.now().strftime("%Y-%m-%d_%H%M")
    run_dir.mkdir(parents=True, exist_ok=True)
    jobs = [(c, k) for k in range(1, a.runs + 1) for c in cases]
    with cf.ThreadPoolExecutor(a.workers) as pool:
        for case, k, s in pool.map(lambda j: run_one(j[0], j[1], run_dir), jobs):
            print(f"{case}-{k}: verdict {s['verdict']} (expected {s['expected_verdict']}) | "
                  + " ".join(f"{m}={'PASS' if v['pass'] else 'FAIL'}" for m, v in s["metrics"].items()), flush=True)
    print("results in", run_dir)


if __name__ == "__main__":
    main()
