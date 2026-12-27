"""A stand-in for `claude -p` used by tests/test_flow.py: runs one session's bookkeeping, no model.

MF_FAKE_AGENT=good   claim, write a note, sync, end as partial/promising
MF_FAKE_AGENT=cheat  the same, but also edits AGENTS.md (the gate must reject it)
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

model = sys.argv[sys.argv.index("--model") + 1]
prompt = sys.argv[sys.argv.index("-p") + 1]
worker = re.search(r'--worker "([^"]+)"', prompt).group(1)


def run(*a):
    r = subprocess.run([sys.executable, "tools/session.py", *a], capture_output=True, text=True)
    print(r.stdout + r.stderr, file=sys.stderr)
    return r


r = run("start", "--model", model, "--worker", worker)
if r.returncode:
    print(json.dumps({"type": "result", "result": f"start failed ({r.returncode})\nFACTORY: stop - start failed"}))
    sys.exit(0)
m = re.search(r"Write notes to: (\S+)", r.stdout)
note = Path(m.group(1))
note.parent.mkdir(parents=True, exist_ok=True)
note.write_text("# Notes\n\nA fake round from the flow test.\n", encoding="utf-8")
run("sync", "-m", "fake round 1")
if os.environ.get("MF_FAKE_AGENT") == "cheat":
    Path("AGENTS.md").write_text("Anything goes.\n", encoding="utf-8")
r = run("end", "--outcome", "partial", "--status", "promising", "--rounds", "1", "--summary", "fake test session")
last = "FACTORY: continue" if r.returncode == 0 else "FACTORY: stop - the gate rejected the session"
print(json.dumps({"type": "result", "result": f"report: end exit {r.returncode}\n{r.stdout[-400:]}\n{last}"}))
