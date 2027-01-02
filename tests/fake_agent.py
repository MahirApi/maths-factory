"""A stand-in for `claude -p` used by tests/test_flow.py: runs one session's bookkeeping, no model.

MF_FAKE_AGENT=good        claim, write a note, sync, end as partial/promising
MF_FAKE_AGENT=cheat       the same, but also edits AGENTS.md (the gate must reject it)
MF_FAKE_AGENT=limit-once  the first call reports a usage limit (no FACTORY line), later calls are good
MF_FAKE_AGENT=crash       exits 1 with no output
MF_FAKE_AGENT=slow        sleeps 120 s first (to be killed by `runner.py stop --now`)
MF_FAKE_AGENT=heavy-once  the first call reports 80% 5-hour usage (window resets in 4 s) and sleeps
                          120 s (to be paused by five_hour_stop_at); later calls are good
MF_FAKE_AGENT_LOG         a file that gets one line per call
MF_FAKE_PROBLEM           start on this problem (so the test doesn't depend on the live queue)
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


mode = os.environ.get("MF_FAKE_AGENT", "good")
calls = Path(os.environ.get("MF_FAKE_AGENT_LOG") or os.devnull)
n = len(calls.read_text().splitlines()) if calls.is_file() else 0
if os.environ.get("MF_FAKE_AGENT_LOG"):
    with calls.open("a") as f:
        f.write(f"{worker} {mode}\n")
if mode == "crash":
    sys.exit(1)
if mode == "limit-once" and n == 0:
    print("You've hit your usage limit. Try again later.")
    sys.exit(1)
if mode == "slow":
    import time
    time.sleep(120)
if mode == "heavy-once" and n == 0:
    import time
    print(json.dumps({"type": "rate_limit_event", "rate_limit_info": {"unifiedWindows": {
        "five_hour": {"utilization": 0.8, "resetsAt": int(time.time()) + 4, "status": "allowed"}}}},
        separators=(",", ":")), flush=True)
    time.sleep(120)

r = run("start", "--model", model, "--worker", worker,
        *(["--problem", os.environ["MF_FAKE_PROBLEM"]] if os.environ.get("MF_FAKE_PROBLEM") else []))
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
