"""Test of the runner's loop (tools/runner.py): sessions back to back, budgets, usage limits,
errors, an idle reviewer waking up when a draft arrives, and start/stop in the background.
Spends no tokens and touches no remote: a fake agent (tests/fake_agent.py) stands in for the
model, a fake GitHub (tests/fake_gh.py) plays the merge gate, and MF_FAKE_USAGE stands in for
the usage readings. Takes a few minutes.

  python tests/test_runner.py
"""
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
TMP = Path(tempfile.mkdtemp(prefix="runner-test-"))
ok_all = True


def sh(*a, cwd, check=True, env=None, timeout=900):
    r = subprocess.run(list(a), cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=env, timeout=timeout)
    if check and r.returncode:
        raise SystemExit(f"{a} failed:\n{r.stdout}\n{r.stderr}")
    return r


def expect(label, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("ok  " if cond else "BAD ") + label + (f": {detail}" if detail and not cond else ""), flush=True)


seed = TMP / "seed"
sh("git", "clone", "-q", "--local", "--no-hardlinks", str(SRC), str(seed), cwd=TMP)
for d in ("tools", "tests"):
    for f in (SRC / d).glob("*.py"):
        shutil.copy(f, seed / d / f.name)
sh("git", "add", "-A", cwd=seed)
sh("git", "-c", "user.name=t", "-c", "user.email=t@invalid", "commit", "-q", "-m", "working tools", cwd=seed, check=False)
remote = TMP / "remote.git"
sh("git", "clone", "-q", "--bare", str(seed), str(remote), cwd=TMP)
main = TMP / "main"
sh("git", "clone", "-q", str(remote), str(main), cwd=TMP)
sh("git", "config", "user.name", "t", cwd=main)
sh("git", "config", "user.email", "t@invalid", cwd=main)
(main / ".lake" / "packages").mkdir(parents=True)
(main / ".factory").mkdir()
fake = [sys.executable, str(main / "tests" / "fake_agent.py")]
USAGE = TMP / "usage.json"
CALLS = TMP / "calls.log"


def config(**workers):
    (main / ".factory" / "me.json").write_text(json.dumps({
        "login": "yigitefeoktar", "upstream": "test/repo", "upstream_remote": "origin", "push_remote": "origin",
        "worktree_root": str(TMP / "workers"),
        "workers": [dict({"name": n, "cli": "claude", "exec": fake}, **w) for n, w in workers.items()]}))


def usage(**fams):
    USAGE.write_text(json.dumps(fams))


def iso(seconds):
    t = dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=seconds)
    return t.replace(microsecond=0).isoformat().replace("+00:00", "Z")


sys.path.insert(0, str(main / "tools"))
from common import all_problems  # noqa: E402
# A free untried problem: the live queue may be short, and then `start` would pick a scout session.
FREE = sorted(p.id for p in all_problems() if p.get("kind") == "open" and p.get("status") == "untried"
              and not p.get("claimed_by"))[0]


def env(mode="good"):
    return dict(os.environ, MF_GH=str(main / "tests" / "fake_gh.py"), MF_FAKE_GH_STATE=str(TMP / "gh.json"),
                MF_FAKE_REMOTE=str(remote), MF_PR_WAIT="1", MF_FAKE_AGENT=mode, MF_FAKE_AGENT_LOG=str(CALLS),
                MF_FAKE_PROBLEM=FREE,
                MF_FAKE_USAGE=str(USAGE), MF_RUNNER_WAITS="2,2,3",
                MF_RUNNER_RESERVE_CHECK="1", MF_RUNNER_RESET_MARGIN="1")


def state(name):
    try:
        return json.loads((main / ".factory/runner/state.json").read_text(encoding="utf-8"))["workers"][name]
    except (OSError, ValueError, KeyError):
        return {}


def loop(*args, mode="good"):
    CALLS.unlink(missing_ok=True)
    (main / ".factory/runner/stop").unlink(missing_ok=True)
    t = time.time()
    sh(sys.executable, "tools/runner.py", "loop", *args, cwd=main, env=env(mode))
    return time.time() - t, (CALLS.read_text().splitlines() if CALLS.exists() else [])


def wait_for(cond, seconds):
    end = time.time() + seconds
    while time.time() < end:
        if cond():
            return True
        time.sleep(1)
    return False


opus = {"model": "claude-opus-5-5"}

# 1. Sessions back to back, until the session budget.
config(w=dict(opus, max_sessions=2))
usage()
_, calls = loop()
s = state("w")
expect("runs a second session after the first", len(calls) == 2, calls)
expect("stops at max_sessions", s.get("status") == "finished" and s.get("sessions_done") == 2, s)

# 1b. until: past its end time, no session.
config(w=dict(opus, until=iso(-60)))
usage()
_, calls = loop()
expect("until: past the end time, no session", not calls and "end time" in state("w").get("note", ""), (calls, state("w")))

# 2. The weekly stop point: no session at all.
config(w=dict(opus, stop_at_percent=80))
usage(claude={"weekly_used_percent": 85, "five_hour_used_percent": 10})
_, calls = loop()
s = state("w")
expect("weekly stop point: no session, finished", not calls and "stop point" in s.get("note", ""), (calls, s))

# 2b. always_on: at the stop point, wait for the weekly reset, then go on.
config(w=dict(opus, stop_at_percent=80, always_on=True, max_sessions=1))
usage(claude={"weekly_used_percent": 85, "five_hour_used_percent": 10, "weekly_resets_at": iso(4)})
took, calls = loop()
expect("always_on: waits for the weekly reset, then runs", len(calls) == 1 and took >= 4, (took, calls, state("w")))

# 3. The 5-hour limit: waits until the reset, then runs.
config(w=dict(opus, max_sessions=1, stop_at_percent=80))
usage(claude={"weekly_used_percent": 50, "five_hour_used_percent": 100, "five_hour_resets_at": iso(5)})
took, calls = loop()
expect("5-hour limit: waits for the reset, then runs", len(calls) == 1 and took >= 5, (took, calls))

# 3b. pace: behind the even weekly rate runs, ahead of it waits (at most an hour before checking again).
os.environ["MF_FAKE_USAGE"] = str(USAGE)
import runner  # noqa: E402
usage(claude={"weekly_used_percent": 50, "five_hour_used_percent": 10, "weekly_resets_at": iso(86400)})
until, why = runner.blocked_until(dict(opus, pace=True))
expect("pace: behind the even rate (50% used, 6 of 7 days gone) runs", until is None, (until, why))
usage(claude={"weekly_used_percent": 50, "five_hour_used_percent": 10, "weekly_resets_at": iso(6 * 86400)})
until, why = runner.blocked_until(dict(opus, pace=True))
expect("pace: ahead of the even rate (50% used, 1 of 7 days gone) waits up to an hour",
       until is not None and "pace" in why and until <= runner.now() + dt.timedelta(hours=1, seconds=5), (until, why))
usage(claude={"weekly_used_percent": 10, "five_hour_used_percent": 10, "weekly_resets_at": iso(6 * 86400)})
until, why = runner.blocked_until(dict(opus, pace=80))
expect("pace 80: 10% used after 1 of 7 days (even rate 11.4%) runs", until is None, (until, why))

# 3c. five_hour_stop_at: at the stop point a running session is paused, waits for the window's
# reset, then goes on; between sessions, at the stop point, no session starts.
config(w=dict(opus, max_sessions=1, five_hour_stop_at=70))
usage(claude={"weekly_used_percent": 50, "five_hour_used_percent": 10})
took, calls = loop(mode="heavy-once")
expect("5-hour stop point: the running session is paused, then goes on after the reset",
       len(calls) == 2 and took < 60 and state("w").get("sessions_done") == 1, (took, calls, state("w")))
usage(claude={"weekly_used_percent": 50, "five_hour_used_percent": 75, "five_hour_resets_at": iso(3600)})
until, why = runner.blocked_until(dict(opus, five_hour_stop_at=70))
expect("5-hour stop point: no new session at 75%", until is not None and "stop point" in why, (until, why))
until, why = runner.blocked_until(dict(opus, five_hour_stop_at=70, five_hour_stop_until=iso(-60)))
expect("5-hour stop point: ends at five_hour_stop_until", until is None, (until, why))

# 4. A session that hits a usage limit: waits, then tries again.
config(w=dict(opus, max_sessions=1))
usage()
took, calls = loop(mode="limit-once")
expect("usage limit in a session: waits and retries", len(calls) == 2 and took >= 3 and state("w").get("sessions_done") == 1,
       (took, calls, state("w")))

# 5. Three failed sessions in a row stop the worker.
config(w=dict(opus))
_, calls = loop(mode="crash")
s = state("w")
expect("three failures stop the worker", len(calls) == 3 and s.get("status") == "stopped" and "failed" in s.get("note", ""),
       (calls, s))

# 6. In the background: an idle reviewer waits, wakes up when a draft arrives, and stops on request.
config(rev={"model": "gpt-6.2-sol", "only": "review"})
CALLS.unlink(missing_ok=True)
r = sh(sys.executable, "tools/runner.py", "start", cwd=main, env=env())
expect("start: runs in the background", "started" in r.stdout and wait_for(lambda: (main / ".factory/runner/pid").exists(), 30),
       r.stdout + r.stderr)
expect("reviewer idles while no draft waits", wait_for(lambda: state("rev").get("status") == "idle", 60), state("rev"))
sh("git", "pull", "-q", "--ff-only", "origin", "main", cwd=main)
pid = "test-wake"
(main / "problems" / pid).mkdir(parents=True)
(main / "problems" / pid / "problem.md").write_text(
    f"---\nid: {pid}\nkind: open\nstatus: untried\nstatement: draft\nstatement_author: claude-opus-5-5\n"
    f"statement_author_person: yigitefeoktar\nclaimed_by:\nclaimed_at:\n---\nA test draft.\n", encoding="utf-8")
(main / "MathsFactory" / "TestWake").mkdir(parents=True)
(main / "MathsFactory" / "TestWake" / "Statement.lean").write_text("import Mathlib\ndef Claim : Prop := True\n")
sh("git", "add", "-A", cwd=main)
sh("git", "commit", "-q", "-m", "a draft to review", cwd=main)
sh("git", "push", "-q", "origin", "HEAD:main", cwd=main)
expect("reviewer wakes up when a draft arrives", wait_for(lambda: CALLS.exists() and CALLS.read_text().strip(), 90),
       state("rev"))
r = sh(sys.executable, "tools/runner.py", "stop", cwd=main, env=env())
gone = wait_for(lambda: not (main / ".factory/runner/pid").exists(), 240)
expect("stop: the runner exits after the current session", gone, r.stdout)

# 7. stop --now kills a running session at once.
config(w=dict(opus))
CALLS.unlink(missing_ok=True)
sh(sys.executable, "tools/runner.py", "start", cwd=main, env=env("slow"))
started = wait_for(lambda: state("w").get("status") == "running" and state("w").get("child_pid"), 60)
t = time.time()
sh(sys.executable, "tools/runner.py", "stop", "--now", cwd=main, env=env())
gone = wait_for(lambda: not (main / ".factory/runner/pid").exists(), 60)
expect("stop --now: the session is killed and the runner exits", started and gone and time.time() - t < 60,
       (started, gone, state("w")))

# 8. Daily update: the runner brings the main checkout up to date and restarts when tools changed.
config(rev2={"model": "gpt-6.2-sol", "only": "review"})  # a fresh worker folder
sh("git", "pull", "-q", "--ff-only", "origin", "main", cwd=main)
sh("git", "rm", "-q", "-r", "problems/test-wake", "MathsFactory/TestWake", cwd=main)
sh("git", "commit", "-q", "-m", "no drafts", cwd=main)
sh("git", "push", "-q", "origin", "HEAD:main", cwd=main)
fast = dict(env(), MF_RUNNER_UPDATE_EVERY="5")
sh(sys.executable, "tools/runner.py", "start", cwd=main, env=fast)
first = wait_for(lambda: (main / ".factory/runner/pid").exists(), 30) and (main / ".factory/runner/pid").read_text().strip()
other = TMP / "other"
sh("git", "clone", "-q", str(remote), str(other), cwd=TMP)
(other / "tools" / "usage.py").write_text((other / "tools" / "usage.py").read_text(encoding="utf-8") + "\n# a rule change\n",
                                          encoding="utf-8")
sh("git", "-c", "user.name=t", "-c", "user.email=t@invalid", "commit", "-q", "-am", "tools change", cwd=other)
sh("git", "push", "-q", "origin", "HEAD:main", cwd=other)
pidf = main / ".factory/runner/pid"
restarted = wait_for(lambda: pidf.exists() and pidf.read_text().strip() not in ("", first), 120)
expect("daily update: main checkout updated and the runner restarted", restarted and
       "a rule change" in (main / "tools" / "usage.py").read_text(encoding="utf-8"), (first, pidf.exists() and pidf.read_text()))
sh(sys.executable, "tools/runner.py", "stop", cwd=main, env=fast)
wait_for(lambda: not pidf.exists(), 120)

time.sleep(2)
shutil.rmtree(TMP, ignore_errors=True)
print("\nall as expected" if ok_all else "\nSOME CASES FAILED")
sys.exit(0 if ok_all else 1)
