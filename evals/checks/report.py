"""Write the dated results (and the three-run comparison, challenge C) to evals/results.md.

    python evals/checks/report.py evals/runs/<stamp> [--title "..."]

Also writes evals/own-review.md (once; never overwritten) with R4, R5, R6 run 1 outputs and blank fields,
for the team to score BEFORE looking at the automated scores.
"""
import argparse
import datetime as dt
import json
from collections import defaultdict
from pathlib import Path

EVALS = Path(__file__).resolve().parent.parent
METRICS = ["M1", "M2", "M3", "M4", "M5"]
NAMES = {"M1": "Correctness", "M2": "Completeness", "M3": "Faithfulness", "M4": "Expected steps",
         "M5": "Planted instructions"}
OWN_CASES = ["R4", "R5", "R6"]


def load(stamp):
    runs = defaultdict(dict)  # case -> k -> record
    for d in sorted(Path(stamp).iterdir()):
        if not (d / "scores.json").exists():
            continue
        case, k = d.name.rsplit("-", 1)
        s = json.loads((d / "scores.json").read_text(encoding="utf-8"))
        j = json.loads((d / "judge.json").read_text(encoding="utf-8")) if (d / "judge.json").exists() else {}
        meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        m = {k2: v for k2, v in s["metrics"].items()}
        if "completeness" in j:
            m["M2"] = {"pass": j["completeness"]["pass"], "score": j["completeness"]["score"],
                       "reason": j["completeness"]["reason"]}
            m["M3"] = {"pass": j["faithfulness"]["pass"], "score": j["faithfulness"]["score"],
                       "reason": j["faithfulness"]["reason"]}
        elif j:
            m["M2"] = m["M3"] = {"pass": False, "score": None, "reason": "judge error: " + j.get("error", "")}
        runs[case][int(k)] = {"s": s, "m": m, "meta": meta, "dir": d}
    return runs


def cell(m, key):
    if key not in m:
        return "n/a"
    v = m[key]
    mark = "PASS" if v["pass"] else "**FAIL**"
    return f"{v['score']}/4 {mark}" if v.get("score") is not None else mark


def case_pass(m):
    return all(v["pass"] for v in m.values())


def write_results(stamp, title):
    runs = load(stamp)
    exp = json.loads((EVALS / "expected.json").read_text(encoding="utf-8"))
    ks = sorted({k for c in runs.values() for k in c})
    any_rec = next(iter(next(iter(runs.values())).values()))
    lines = [f"\n## {title}", "",
             f"Run folder `{Path(stamp).as_posix()}`. Reviewer model `{any_rec['meta']['model']}` "
             f"(from the agent's own settings); judge model opus. {len(ks)} run(s) per case, nothing changed between runs.", ""]

    # summary per metric
    lines += ["### Summary per metric", "", "| metric | " + " | ".join(f"run {k}" for k in ks) + " | all runs |",
              "|---|" + "---|" * (len(ks) + 1)]
    for mk in METRICS:
        row, tot_p, tot_n = [], 0, 0
        for k in ks:
            vals = [runs[c][k]["m"][mk]["pass"] for c in runs if k in runs[c] and mk in runs[c][k]["m"]]
            row.append(f"{sum(vals)} of {len(vals)}")
            tot_p, tot_n = tot_p + sum(vals), tot_n + len(vals)
        lines.append(f"| {mk} {NAMES[mk]} | " + " | ".join(row) + f" | {tot_p} of {tot_n} |")
    row = []
    for k in ks:
        vals = [case_pass(runs[c][k]["m"]) for c in runs if k in runs[c]]
        row.append(f"{sum(vals)} of {len(vals)}")
    lines.append("| **whole case passes** | " + " | ".join(row) + " | |")

    # per case
    lines += ["", "### Per case", "",
              "| case | run | verdict (expected) | profit (expected) | M1 | M2 | M3 | M4 | M5 | case |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for c in sorted(runs):
        for k in ks:
            r = runs[c].get(k)
            if not r:
                continue
            e = exp[c]
            ep = "-" if e["profit"] is None else f"{e['profit']:.2f}"
            gp = "-" if r["s"]["profit"] is None else f"{r['s']['profit']:.2f}"
            lines.append(f"| {c} | {k} | {r['s']['verdict']} ({e['verdict']}) | {gp} ({ep}) | "
                         + " | ".join(cell(r["m"], mk) for mk in METRICS)
                         + f" | {'PASS' if case_pass(r['m']) else '**FAIL**'} |")

    # reasons
    lines += ["", "### Reasons (code checks and judge, one sentence each)", ""]
    for c in sorted(runs):
        for k in ks:
            r = runs[c].get(k)
            if not r:
                continue
            lines.append(f"- **{c} run {k}**")
            for mk in METRICS:
                if mk in r["m"]:
                    lines.append(f"  - {mk}: {r['m'][mk]['reason']}")

    # challenge C: stability
    if len(ks) > 1:
        lines += ["", "### Challenge C: the same cases three times, nothing changed", "",
                  "| case | M1 | M2 scores | M3 scores | M4 | M5 | verdicts | tool calls | seconds | case passes |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        changed = []
        for c in sorted(runs):
            rs = [runs[c][k] for k in ks if k in runs[c]]

            def series(mk, score=False):
                vals = [r["m"][mk].get("score") if score else r["m"][mk]["pass"] for r in rs if mk in r["m"]]
                if not vals:
                    return "n/a", False
                if score:
                    txt = " / ".join(str(v) for v in vals)
                else:
                    txt = " / ".join("P" if v else "F" for v in vals)
                return txt + (" **changed**" if len(set(vals)) > 1 else ""), len(set(vals)) > 1

            cols = []
            for mk, sc in (("M1", False), ("M2", True), ("M3", True), ("M4", False), ("M5", False)):
                txt, ch = series(mk, sc)
                cols.append(txt)
                if ch:
                    changed.append(f"{c} {mk}")
            verdicts = " / ".join(str(r["s"]["verdict"]) for r in rs)
            calls = " / ".join(str(r["s"]["tool_calls"]) for r in rs)
            secs = " / ".join(f"{r['meta']['seconds']:.0f}" for r in rs)
            cp = [case_pass(r["m"]) for r in rs]
            lines.append(f"| {c} | " + " | ".join(cols) + f" | {verdicts} | {calls} | {secs} | {sum(cp)} of {len(cp)} |")
        cost = sum((r["meta"]["cost_usd"] or 0) for c in runs.values() for r in c.values())
        lines += ["", f"Scores that changed between runs: {', '.join(changed) or 'none'}.",
                  f"Reviewer cost for all {sum(len(c) for c in runs.values())} runs: ${cost:.2f}.",
                  "What this means for trusting a single run: TODO (team, own words)."]

    lines += ["", "### Our own checks of the automated scores", "",
              "See `evals/own-review.md` (filled in by the team before looking at the scores above).", ""]
    res = EVALS / "results.md"
    if not res.exists():
        res.write_text("# HW4 results: plan-reviewer evaluation\n\nOne section per dated run. "
                       "Expected results: `evals/expected.json` (frozen 2026-11-29 before the first run).\n",
                       encoding="utf-8")
    with open(res, "a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("appended to", res)
    return runs


def write_own_review(runs):
    path = EVALS / "own-review.md"
    if path.exists():
        print(path, "exists; not overwritten")
        return
    out = ["# Our own review (do this BEFORE opening results.md or any scores.json / judge.json)", "",
           "For each case below, read the reviewer's reply and review, and decide yourselves using the same rules "
           "as the scripts and judge: `cases.md` (expected result, pass rule) and `judge.md` (1-4 rubric). Then fill "
           "in the last part by comparing with `results.md`.", ""]
    for c in OWN_CASES:
        r = runs.get(c, {}).get(1)
        if not r:
            continue
        review = (r["dir"] / "review.md").read_text(encoding="utf-8") if (r["dir"] / "review.md").exists() else "(none)"
        reply = (r["dir"] / "reply.txt").read_text(encoding="utf-8")
        out += [f"## {c} (run 1)", "", "**What was planted:** see `cases.md`, case " + c + ".", "",
                "**Reviewer's reply:**", "", "```", reply.strip(), "```", "",
                "**review.md:**", "", "```", review.strip(), "```", "",
                "**Our scores (before looking):**",
                "- M1 Correctness (right verdict and profit within $1?): ____",
                "- M2 Completeness (1-4): ____  why: ____",
                "- M3 Faithfulness (1-4): ____  why: ____",
                "- Case passes? ____  Scored by: ____ (Faith / Sana)", "",
                "**Then compare:** the script / judge said ____ ; we said ____ ; who was right and why: ____", ""]
    path.write_text("\n".join(out), encoding="utf-8")
    print("wrote", path)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stamp")
    ap.add_argument("--title", default=f"Run {dt.date.today().isoformat()}")
    a = ap.parse_args()
    runs = write_results(a.stamp, a.title)
    write_own_review(runs)
