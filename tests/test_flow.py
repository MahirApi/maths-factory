"""End-to-end test of a worker session: runner -> claim pull request -> work -> session pull
request -> merge gate -> main. Spends no tokens and touches no remote: a fake agent
(tests/fake_agent.py) stands in for `claude -p` and a fake GitHub (tests/fake_gh.py) plays the
merge gate against a local bare repo.

  python tests/test_flow.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
TMP = Path(tempfile.mkdtemp(prefix="flow-test-"))
ok_all = True


def sh(*a, cwd, check=True, env=None):
    r = subprocess.run(list(a), cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    if check and r.returncode:
        raise SystemExit(f"{a} failed:\n{r.stdout}\n{r.stderr}")
    return r


def expect(label, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("ok  " if cond else "BAD ") + label + (f": {detail}" if detail and not cond else ""))


# A bare "GitHub" repo holding this repo with the working tools/ and tests/.
seed = TMP / "seed"
sh("git", "clone", "-q", "--local", "--no-hardlinks", str(SRC), str(seed), cwd=TMP)
for d in ("tools", "tests"):
    for f in (SRC / d).glob("*.py"):
        shutil.copy(f, seed / d / f.name)
# A message to this test's person on the board (ops/MESSAGES.md), answered at the end.
board = seed / "ops" / "MESSAGES.md"
board.write_bytes(((board.read_text(encoding="utf-8").rstrip("\n") if board.exists() else "# Message board")
                   + "\n\n## M-900 · 2026-12-30 · to: yigitefeoktar · open\nA test question?\n").encode("utf-8"))
sh("git", "add", "-A", cwd=seed)
sh("git", "-c", "user.name=t", "-c", "user.email=t@invalid", "commit", "-q", "-m", "working tools", cwd=seed, check=False)
remote = TMP / "remote.git"
sh("git", "clone", "-q", "--bare", str(seed), str(remote), cwd=TMP)
main = TMP / "main"
sh("git", "clone", "-q", str(remote), str(main), cwd=TMP)
(main / ".lake" / "packages").mkdir(parents=True)
(main / ".factory").mkdir()
(main / ".factory" / "me.json").write_text(json.dumps({
    "login": "yigitefeoktar", "upstream": "test/repo", "upstream_remote": "origin", "push_remote": "origin",
    "worktree_root": str(TMP / "workers"),
    "workers": [{"name": "fake", "cli": "claude", "model": "claude-opus-5-5",
                 "exec": [sys.executable, str(main / "tests" / "fake_agent.py")]}]}))
sys.path.insert(0, str(main / "tools"))
from common import all_problems  # noqa: E402
# A free untried problem: the live queue may be short, and then `start` would pick a scout session.
free = sorted(p.id for p in all_problems() if p.get("kind") == "open" and p.get("status") == "untried"
              and not p.get("claimed_by"))
env = dict(os.environ, MF_GH=str(main / "tests" / "fake_gh.py"), MF_FAKE_GH_STATE=str(TMP / "gh.json"),
           MF_FAKE_REMOTE=str(remote), MF_PR_WAIT="1", MF_FAKE_PROBLEM=free[0])


def remote_log():
    return sh("git", "log", "--format=%s", "main", cwd=remote).stdout.splitlines()


before = len(remote_log())
r = sh(sys.executable, "tools/runner.py", "once", "--worker", "fake", cwd=main, env=dict(env, MF_FAKE_AGENT="good"))
out = json.loads(r.stdout.strip().splitlines()[-1])
log = remote_log()
expect("good session: runner sees FACTORY: continue", out["outcome"] == "continue", r.stdout + r.stderr)
expect("one-off message taken, then claim and session merged into main",
       len(log) == before + 3 and "take M-900" in log[2] and "claim" in log[1] and "partial" in log[0], log[:4])
wt = TMP / "workers" / "fake"
pid = log[0].split("]")[0].lstrip("[")
sh("git", "fetch", "-q", "origin", cwd=wt)
pm = sh("git", "show", f"origin/main:problems/{pid}/problem.md", cwd=wt).stdout
expect("problem promising, claim released", "status: promising" in pm and "\nclaimed_by:\n" in pm, pm[:600])
rows = sh("git", "show", "origin/main:attempts/attempts.csv", cwd=wt).stdout.strip().splitlines()
expect("attempt row records the person", rows[-1].endswith(",yigitefeoktar"), rows[-1])
expect("no session left open", not (wt / ".session.json").exists())

before = len(remote_log())
r = sh(sys.executable, "tools/runner.py", "once", "--worker", "fake", cwd=main, env=dict(env, MF_FAKE_AGENT="cheat"))
out = json.loads(r.stdout.strip().splitlines()[-1])
log = remote_log()
expect("cheating session: worker stops", out["outcome"] == "stop", r.stdout + r.stderr)
expect("only the claim reached main", len(log) == before + 1 and "claim" in log[0], log[:3])
final = sorted((main / ".factory" / "runner" / "runs" / "fake").glob("*/final.md"))[-1].read_text(encoding="utf-8")
expect("the gate's reasons reached the agent", "AGENTS.md" in final and "not a worker file" in final, final[-600:])
r = sh(sys.executable, "tools/session.py", "abort", cwd=wt, env=env)
log = remote_log()
expect("abort releases the claim through the gate", "release claim" in log[0], log[:2])

r = sh(sys.executable, "tools/session.py", "reply", "--model", "claude-opus-5-5", "M-900: the answer", "--done", "M-900",
       cwd=wt, env=env, check=False)
sh("git", "fetch", "-q", "origin", cwd=wt)
mb = sh("git", "show", "origin/main:ops/MESSAGES.md", cwd=wt).stdout
expect("session.py reply answers and closes a message through the gate",
       "to: yigitefeoktar · done" in mb and "> reply from yigitefeoktar, " in mb and ": the answer" in mb,
       r.stdout + r.stderr + mb[-400:])
expect("the take was recorded before the reply", "> taken by yigitefeoktar/" in mb, mb[-400:])

shutil.rmtree(TMP, ignore_errors=True)
print("\nall as expected" if ok_all else "\nSOME CASES FAILED")
sys.exit(0 if ok_all else 1)
