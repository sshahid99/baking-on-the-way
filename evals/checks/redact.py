"""Remove local machine details from saved runs (home folder path, the CLI's startup inventory).

    python evals/checks/redact.py evals/runs/<stamp>

Keeps what scoring needs: every tool call, the reply, the model, cost. Safe to run more than once.
"""
import json
import re
import sys
from pathlib import Path

HOME = re.compile(r"(?i)([A-Z]:[\\/]+|/[a-z]/)Users[\\/]+[^\\/\"'\s]+")
KEEP_INIT = ("type", "subtype", "model", "tools", "claude_code_version", "permissionMode")


def scrub(text):
    return HOME.sub("<home>", text)


def redact_file(p):
    if p.name == "transcript.jsonl":
        out = []
        for line in p.read_text(encoding="utf-8").splitlines():
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                out.append(scrub(line))
                continue
            if ev.get("type") == "system" and ev.get("subtype") == "init":
                ev = {k: ev[k] for k in KEEP_INIT if k in ev}
            out.append(scrub(json.dumps(ev, ensure_ascii=False)))
        new = ("\n".join(out) + "\n").encode("utf-8")
        if new != p.read_bytes().replace(b"\r\n", b"\n"):  # already redacted (line endings aside): leave it
            p.write_bytes(new)
    else:
        new = scrub(p.read_bytes().decode("utf-8"))
        if new.encode("utf-8") != p.read_bytes():
            p.write_bytes(new.encode("utf-8"))


def main(folder):
    for p in Path(folder).rglob("*"):
        if p.is_file() and p.suffix in (".jsonl", ".json", ".txt", ".md"):
            redact_file(p)


if __name__ == "__main__":
    main(sys.argv[1])
