"""The runner: runs your workers' research sessions on this machine. A plain script, no model.

Reads your workers from `.factory/me.json` (docs/collaboration.md), gives each its own Git
worktree, and runs one session at a time per worker through the command-line tools
(`claude -p`, `codex exec`). Between sessions it checks budgets and usage limits; it never asks
anyone anything. Logs and state live in `.factory/runner/` (not committed).

  python tools/runner.py start [--worker NAME ...] [--sessions N]   start in the background
  python tools/runner.py status                                      what each worker is doing
  python tools/runner.py stop [--now]                                stop after the current sessions
                                                                     (--now: kill them; their sessions
                                                                     resume or abort on the next start)
  python tools/runner.py once --worker NAME [--dry-run]              one session in the foreground
                                                                     (--dry-run: print the command only)

Worker settings in me.json (`workers` list): name, cli (claude | codex), model, effort,
only ("review" = take only statement checks), max_sessions (per start), stop_at_percent (stop
when the account's weekly usage reaches this), hours (stop after this many hours), always_on
(true: at the stop point, wait for the weekly reset and go on, instead of finishing), pace (true,
or the weekly percent to reach by the reset: spread the account's weekly usage evenly over the
week; a worker ahead of that even rate waits, one behind it runs at full speed), until (a UTC time
such as 2027-01-02T21:30Z: start no session after it), five_hour_stop_at (a percent: keep the rest
of each 5-hour window free for the person; at this point running sessions are paused, to go on
after the window resets) with five_hour_stop_until (optional UTC time when that ends).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

if "--env-file" in sys.argv:  # started through Windows itself (spawn): take over the starter's environment
    _i = sys.argv.index("--env-file")
    try:
        _f = Path(sys.argv[_i + 1])
        os.environ.update(json.loads(_f.read_text(encoding="utf-8")))
        _f.unlink(missing_ok=True)  # it may hold tokens: read once, then gone
    except (OSError, ValueError, IndexError):
        pass
    del sys.argv[_i:_i + 2]

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import family, now_iso, parse_iso, utf8_print  # noqa: E402
from prflow import fetch_main, main_checkout, me  # noqa: E402
import usage  # noqa: E402

MAIN = main_checkout()
HOME = MAIN / ".factory" / "runner"
STATE = HOME / "state.json"
STOP = HOME / "stop"
PIDFILE = HOME / "pid"
# Waits in seconds; tests/test_runner.py shortens them with MF_RUNNER_WAITS="idle,error,limit".
_WAITS = [int(x) for x in os.environ.get("MF_RUNNER_WAITS", "").split(",") if x.strip()] or [20 * 60, 30 * 60, 30 * 60]
SESSION_TIMEOUT = 8 * 3600  # hard cap for one session
RESERVE_CHECK = int(os.environ.get("MF_RUNNER_RESERVE_CHECK") or 30)  # seconds between 5-hour checks in a session
RESET_MARGIN = dt.timedelta(seconds=int(os.environ.get("MF_RUNNER_RESET_MARGIN") or 120))  # wait past a reset
IDLE_WAIT = _WAITS[0]  # nothing to do (e.g. a reviewer with no drafts waiting): check again later
ERROR_WAIT = _WAITS[1]
MAX_ERRORS = 3  # failed sessions in a row before a worker stops
LIMIT_FALLBACK = _WAITS[2]  # usage limit hit but no reset time known
# How often the runner brings the main checkout (rules, tools, docs) up to date; when the tools
# changed, it restarts itself after the current sessions. Workers' folders update every session.
UPDATE_EVERY = int(os.environ.get("MF_RUNNER_UPDATE_EVERY") or 24 * 3600)
RESTART = threading.Event()
LIMIT_PATTERNS = re.compile(r"usage limit|rate limit|limit reached|hit your limit|limit will reset|quota|"
                            r"too many requests|\b429\b|out of (extra )?usage", re.I)
FACTORY_LINE = re.compile(r"^FACTORY:\s*(continue|stop)\b[\s\-:]*(.*)$", re.M)
LOCK = threading.Lock()


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


# ---------------------------------------------------------------- state

def load() -> dict:
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"workers": {}}


def update(name: str, **kw) -> None:
    with LOCK:
        st = load()
        w = st.setdefault("workers", {}).setdefault(name, {})
        w.update(kw, updated=now_iso())
        HOME.mkdir(parents=True, exist_ok=True)
        tmp = STATE.with_suffix(".tmp")
        tmp.write_text(json.dumps(st, indent=1), encoding="utf-8")
        os.replace(tmp, STATE)


def log(name: str, line: str) -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    with (HOME / "runner.log").open("a", encoding="utf-8") as f:
        f.write(f"{now_iso()} [{name}] {line}\n")


def running_pid() -> int | None:
    try:
        pid = int(PIDFILE.read_text().strip())
    except (OSError, ValueError):
        return None
    if os.name == "nt":
        out = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True).stdout
        return pid if str(pid) in out else None
    try:
        os.kill(pid, 0)
        return pid
    except OSError:
        return None


# ---------------------------------------------------------------- worktrees

def git(cwd: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", stdin=subprocess.DEVNULL)
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r


def worktree(cfg: dict, w: dict) -> Path:
    root = Path(cfg.get("worktree_root") or MAIN.parent / f"{MAIN.name}-workers")
    path = root / w["name"]
    if not (path / ".git").exists():
        root.mkdir(parents=True, exist_ok=True)
        git(MAIN, "worktree", "add", "-q", "--detach", str(path), fetch_main(cfg))
        subprocess.run([sys.executable, "tools/setup_worktree.py"], cwd=path, check=True,
                       capture_output=True, stdin=subprocess.DEVNULL)
    return path


def refresh(cfg: dict, path: Path) -> str:
    """Put an idle worktree on the newest main. Returns '' or why it can't."""
    if (path / ".session.json").exists():
        return ""  # a session is still open there; the next agent finishes or aborts it
    if git(path, "status", "--porcelain").stdout.strip():
        return f"worktree {path} has uncommitted changes outside a session"
    git(path, "fetch", "-q", cfg["upstream_remote"])
    git(path, "checkout", "-q", "--detach", f"{cfg['upstream_remote']}/main")
    return ""


# ---------------------------------------------------------------- sessions

def prompt(w: dict) -> str:
    only = f" --only {w['only']}" if w.get("only") else ""
    role = (" You are a REVIEWER: you only check draft statements (AGENTS.md, *Reviewing a draft*). "
            "If the start command says there is no review work, stop at once." if w.get("only") == "review" else "")
    return (f"You are the `{w['name']}` worker of the Maths Factory runner.{role} Read AGENTS.md, then run exactly "
            f"ONE session:\n\n"
            f"    python tools/session.py start --model \"{w['model']}\" --worker \"{w['name']}\"{only}\n\n"
            f"Follow the briefing until the session ends with `python tools/session.py end ...` and its pull "
            f"request is merged (or `session.py` tells you it is still being checked). If a session from before "
            f"is still active, the start command says so: finish or abort it first.\n\n"
            f"Nobody is watching: never ask a question or wait for input. Follow AGENTS.md's \"Unattended "
            f"campaigns\" section for anything that would normally need a person. When you are done, give a "
            f"short report, and make the LAST line of your final message exactly one of:\n"
            f"FACTORY: continue\nFACTORY: stop - <what is broken> (only if the tooling or git is broken so that "
            f"further sessions would waste effort)")


def command(w: dict, path: Path, out_dir: Path) -> list[str]:
    exe = w.get("exec") or [w["cli"]]  # `exec`: another program in its place (tests use a fake agent)
    if w["cli"] == "claude":
        cmd = [*exe, "-p", prompt(w), "--model", w["model"], "--dangerously-skip-permissions",
               "--output-format", "stream-json", "--verbose"]
        if w.get("effort"):
            cmd += ["--effort", w["effort"]]
        return cmd
    if w["cli"] == "codex":
        cmd = [*exe, "exec", "-m", w["model"], "--dangerously-bypass-approvals-and-sandbox", "-C", str(path),
               "--json", "-o", str(out_dir / "last-message.txt")]
        if w.get("effort"):
            cmd += ["-c", f"model_reasoning_effort={w['effort']}"]
        return cmd + [prompt(w)]
    raise SystemExit(f"worker {w['name']}: cli must be claude or codex")


def child_env() -> dict:
    env = dict(os.environ)
    for k in ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_CODE_SSE_PORT"):
        env.pop(k, None)  # the worker is its own top-level session, not a child of this one
    return env


def kill_tree(proc: subprocess.Popen) -> None:
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
    else:
        os.killpg(proc.pid, signal.SIGKILL)


def final_message(w: dict, out_dir: Path, raw: str) -> str:
    if w["cli"] == "codex":
        f = out_dir / "last-message.txt"
        return f.read_text(encoding="utf-8", errors="replace") if f.exists() else ""
    for line in reversed(raw.splitlines()):
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "result":
            return str(ev.get("result") or "")
    return ""


def run_session(cfg: dict, w: dict, dry: bool = False) -> dict:
    """Run one session. Returns {"outcome": continue|stop|limit|error|idle, "note": ...}."""
    path = worktree(cfg, w)
    why = refresh(cfg, path)
    if why:
        return {"outcome": "error", "note": why}
    if not (path / ".session.json").exists():
        peek = subprocess.run([sys.executable, "tools/session.py", "peek", "--model", w["model"]]
                              + (["--only", w["only"]] if w.get("only") else []),
                              cwd=path, capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if peek.returncode == 6:  # the owner paused this person (people/<login>.json "paused")
            try:
                reason = json.loads(peek.stdout.strip().splitlines()[-1]).get("paused", "")
            except (ValueError, IndexError):
                reason = ""
            return {"outcome": "idle", "note": f"paused by the owner: {reason}"}
        if peek.returncode == 3:
            return {"outcome": "idle", "note": f"no {w['only']} work waiting" if w.get("only") else "no work you may take now"}
        if peek.returncode:
            return {"outcome": "error", "note": f"session.py peek failed: {peek.stderr.strip()[-300:]}"}
    stamp = now().strftime("%Y%m%d-%H%M%S")
    out_dir = HOME / "runs" / w["name"] / stamp
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = command(w, path, out_dir)
    if dry:
        utf8_print(json.dumps({"cwd": str(path), "cmd": cmd}, indent=1))
        return {"outcome": "idle", "note": "dry run"}
    update(w["name"], status="running", session_started=now_iso(), log=str(out_dir / "output.jsonl"))
    log(w["name"], f"session start ({' '.join(cmd[:2])} {w['model']})")
    kw = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    with (out_dir / "output.jsonl").open("w", encoding="utf-8") as out:
        proc = subprocess.Popen(cmd, cwd=path, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                env=child_env(), **kw)
        update(w["name"], child_pid=proc.pid)
        code, paused_at, began = None, None, time.time()
        while code is None:
            try:
                code = proc.wait(timeout=RESERVE_CHECK)
            except subprocess.TimeoutExpired:
                stop_at = reserve(w)
                used = five_hour(w)[0] if stop_at is not None else None
                if used is not None and used >= stop_at:
                    kill_tree(proc)
                    code, paused_at = -2, used
                elif time.time() - began >= SESSION_TIMEOUT:
                    kill_tree(proc)
                    code = -1
    if paused_at is not None:
        return {"outcome": "limit", "note": f"5-hour usage at {paused_at:g}%, the stop point; session paused"}
    raw = (out_dir / "output.jsonl").read_text(encoding="utf-8", errors="replace")
    msg = final_message(w, out_dir, raw)
    (out_dir / "final.md").write_text(msg, encoding="utf-8")
    m = None
    for m in FACTORY_LINE.finditer(msg):
        pass
    if m and m.group(1) == "continue":
        return {"outcome": "continue", "note": msg.strip().splitlines()[0][:200] if msg.strip() else ""}
    if m and m.group(1) == "stop":
        return {"outcome": "stop", "note": m.group(2).strip()[:300]}
    tail = raw[-4000:]
    if LIMIT_PATTERNS.search(msg) or LIMIT_PATTERNS.search(tail):
        return {"outcome": "limit", "note": "usage limit"}
    if code == -1:
        return {"outcome": "error", "note": f"session timed out after {SESSION_TIMEOUT // 3600} h"}
    return {"outcome": "error", "note": f"exit code {code}, no FACTORY line; see {out_dir}"}


# ---------------------------------------------------------------- budgets and limits

def reading(w: dict) -> dict | None:
    fam = family(w["model"])
    fake = os.environ.get("MF_FAKE_USAGE")  # tests: a JSON file {family: reading}
    if fake:
        try:
            return json.loads(Path(fake).read_text(encoding="utf-8")).get(fam)
        except (OSError, ValueError):
            return None
    return usage.codex_limits() if fam == "openai" else usage.claude_limits() if fam == "claude" else None


def blocked_until(w: dict) -> tuple[dt.datetime | None, str]:
    """(time to wait until, reason) if the usage reading says this worker can't run now."""
    lim = reading(w)
    if not lim:
        return None, ""
    week_reset = parse_iso(lim.get("weekly_resets_at", ""))
    stale = bool(week_reset) and week_reset <= now()  # read before the weekly reset: no longer true
    if w.get("stop_at_percent") is not None and lim.get("weekly_used_percent") is not None and not stale \
            and float(lim["weekly_used_percent"]) >= float(w["stop_at_percent"]):
        why = f"weekly usage {lim['weekly_used_percent']}% reached the stop point"
        if w.get("always_on"):  # wait for the weekly reset instead of finishing
            return (week_reset or now() + dt.timedelta(hours=1)) + dt.timedelta(minutes=2), why
        return dt.datetime.max.replace(tzinfo=dt.timezone.utc), why
    if w.get("pace") and lim.get("weekly_used_percent") is not None and week_reset and not stale:
        target = 100.0 if w["pace"] is True else float(w["pace"])
        start = week_reset - WEEK
        used = float(lim["weekly_used_percent"])
        on_pace = start + WEEK * min(1.0, used / target)  # when the even rate reaches today's usage
        if on_pace > now() + dt.timedelta(minutes=5):
            return min(on_pace, now() + dt.timedelta(hours=1)), \
                f"ahead of the weekly pace ({used:g}% used, even rate {pace_now(start, target):g}%)"
    stop_at = reserve(w)
    if stop_at is not None:
        used, resets = five_hour(w)
        if used is not None and used >= stop_at and resets:
            return resets + RESET_MARGIN, f"5-hour usage {used:g}% reached its stop point ({stop_at:g}%)"
    if lim.get("five_hour_used_percent") is not None and float(lim["five_hour_used_percent"]) >= 99:
        r = parse_iso(lim.get("five_hour_resets_at", ""))
        if r and r > now():
            return r + dt.timedelta(minutes=2), "5-hour limit"
    return None, ""


WEEK = dt.timedelta(days=7)
LIVE_FIVE_HOUR = re.compile(r'"five_hour":\{"utilization":([0-9.]+),"resetsAt":(\d+)')


def reserve(w: dict) -> float | None:
    """This worker's 5-hour stop point now (five_hour_stop_at until five_hour_stop_until), or None."""
    if w.get("five_hour_stop_at") is None:
        return None
    end = parse_iso(w.get("five_hour_stop_until") or "")
    return None if end and now() >= end else float(w["five_hour_stop_at"])


def five_hour(w: dict) -> tuple[float | None, dt.datetime | None]:
    """(percent used, reset time) of the current 5-hour window: the newest of the usage reading and
    the rate-limit events that running `claude -p` sessions write into their output (seconds old)."""
    best: tuple[float | None, dt.datetime | None] = (None, None)
    lim = reading(w) or {}
    r = parse_iso(lim.get("five_hour_resets_at", ""))
    if lim.get("five_hour_used_percent") is not None and r and r > now():
        best = (float(lim["five_hour_used_percent"]), r)
    if family(w["model"]) != "claude":
        return best
    logs = sorted((HOME / "runs").glob("*/*/output.jsonl"), key=lambda f: f.stat().st_mtime, reverse=True)[:8]
    for f in logs:
        try:
            with f.open("rb") as fh:
                fh.seek(max(0, fh.seek(0, 2) - 200_000))
                found = LIVE_FIVE_HOUR.findall(fh.read().decode("utf-8", "replace"))
        except OSError:
            continue
        if found:
            pct, at = float(found[-1][0]) * 100, dt.datetime.fromtimestamp(int(found[-1][1]), dt.timezone.utc)
            if at > now() and (best[0] is None or pct > best[0]):
                best = (pct, at)
    return best


def pace_now(start: dt.datetime, target: float) -> float:
    """The weekly percent an even rate from the week's start would have used by now."""
    return round(target * min(1.0, max(0.0, (now() - start) / WEEK)), 1)


def limit_wait(w: dict) -> dt.datetime:
    _, r = five_hour(w)
    if r:
        return r + RESET_MARGIN
    r = parse_iso((reading(w) or {}).get("weekly_resets_at", ""))
    if r and r > now():
        return r + RESET_MARGIN
    return now() + dt.timedelta(seconds=LIMIT_FALLBACK)


def sleep_until(t: dt.datetime) -> bool:
    """Sleep until t or a stop request. Returns False when stopped."""
    while now() < t:
        if STOP.exists() or RESTART.is_set():
            return False
        time.sleep(min(60, max(1, (t - now()).total_seconds())))
    return not (STOP.exists() or RESTART.is_set())


def worker_loop(cfg: dict, w: dict, sessions: int | None) -> None:
    name = w["name"]
    started = now()
    done = errors = 0
    limit = sessions or w.get("max_sessions")
    hours = w.get("hours")
    update(name, status="starting", sessions_done=0, results=[], started=now_iso(), note="", model=w["model"])
    while not (STOP.exists() or RESTART.is_set()):
        if limit and done >= limit:
            update(name, status="finished", note=f"{done} sessions (its budget)")
            break
        if hours and now() - started >= dt.timedelta(hours=float(hours)):
            update(name, status="finished", note=f"{hours} hours (its budget)")
            break
        if w.get("until") and now() >= parse_iso(w["until"]):
            update(name, status="finished", note=f"its end time {w['until']}")
            break
        until, why = blocked_until(w)
        if until:
            if until.year == dt.MAXYEAR:
                update(name, status="finished", note=why)
                break
            update(name, status="waiting", note=f"{why}; until {until.isoformat()[:16]}Z")
            if not sleep_until(until):
                break
            continue
        try:
            r = run_session(cfg, w)
        except Exception as e:  # noqa: BLE001 - keep the other workers going
            r = {"outcome": "error", "note": f"{type(e).__name__}: {e}"[:300]}
        log(name, f"{r['outcome']}: {r['note']}")
        if r["outcome"] == "continue":
            done, errors = done + 1, 0
            update(name, status="idle", sessions_done=done, last=r["note"], last_at=now_iso())
        elif r["outcome"] == "idle":
            update(name, status="idle", note=r["note"])
            if not sleep_until(now() + dt.timedelta(seconds=IDLE_WAIT)):
                break
        elif r["outcome"] == "limit":
            t = limit_wait(w)
            update(name, status="waiting", note=f"usage limit; until {t.isoformat()[:16]}Z")
            if not sleep_until(t):
                break
        elif r["outcome"] == "stop":
            update(name, status="stopped", note=f"the worker reported: {r['note']}")
            break
        else:
            errors += 1
            update(name, status="error", note=r["note"], errors=errors)
            if errors >= MAX_ERRORS:
                update(name, status="stopped", note=f"{errors} failed sessions in a row; last: {r['note']}")
                break
            if not sleep_until(now() + dt.timedelta(seconds=ERROR_WAIT)):
                break
    else:
        if RESTART.is_set() and not STOP.exists():
            update(name, status="restarting", note="the factory's tools changed; restarting with the new ones")
        else:
            update(name, status="stopped", note="stop requested")
    update(name, child_pid=None)


def update_main(cfg: dict) -> bool:
    """Bring the main checkout to the newest main, so new rules and tools take effect. Returns True
    when tools/ changed (the runner then restarts). Leaves a checkout with local changes alone."""
    try:
        ref = fetch_main(cfg)
        if git(MAIN, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip() != "main":
            log("runner", "main checkout is not on `main`; not updated")
            return False
        if git(MAIN, "status", "--porcelain", "--untracked-files=no").stdout.strip():
            log("runner", "main checkout has local changes; not updated")
            return False
        before = git(MAIN, "rev-parse", "HEAD").stdout.strip()
        r = git(MAIN, "merge", "--ff-only", "-q", ref, check=False)
        if r.returncode:
            log("runner", f"main checkout could not fast-forward to {ref}; not updated")
            return False
        after = git(MAIN, "rev-parse", "HEAD").stdout.strip()
        if after == before:
            return False
        log("runner", f"main checkout updated to {after[:7]}")
        return bool(git(MAIN, "diff", "--name-only", before, after, "--", "tools/").stdout.strip())
    except (Exception, SystemExit) as e:  # noqa: BLE001 - an update problem must not stop the workers
        log("runner", f"update failed: {type(e).__name__}: {e}"[:300])
        return False


def updater(cfg: dict) -> None:
    while sleep_until(now() + dt.timedelta(seconds=UPDATE_EVERY)):
        if update_main(cfg):
            log("runner", "the tools changed: restarting after the current sessions")
            RESTART.set()


# ---------------------------------------------------------------- commands

def selected(cfg: dict, names: list[str] | None) -> list[dict]:
    ws = cfg.get("workers") or []
    if not ws:
        raise SystemExit("No workers in .factory/me.json (see docs/collaboration.md).")
    if names:
        missing = set(names) - {w["name"] for w in ws}
        if missing:
            raise SystemExit(f"No such worker(s) in me.json: {', '.join(sorted(missing))}")
        ws = [w for w in ws if w["name"] in names]
    return ws


def cmd_loop(a) -> int:
    cfg = me()
    HOME.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))
    threads = [threading.Thread(target=worker_loop, args=(cfg, w, a.sessions), daemon=False)
               for w in selected(cfg, a.worker)]
    for i, t in enumerate(threads):
        t.start()
        time.sleep(5 if i < len(threads) - 1 else 0)
    threading.Thread(target=updater, args=(cfg,), daemon=True).start()
    for t in threads:
        t.join()
    if RESTART.is_set() and not STOP.exists():
        p = spawn(loop_args(a))
        log("runner", f"restarted with the updated tools (pid {p.pid})")
        return 0  # the new process has written its own pid file
    log("runner", "all workers finished")
    PIDFILE.unlink(missing_ok=True)
    return 0


def loop_args(a) -> list[str]:
    args = [sys.executable, str(Path(__file__).resolve()), "loop"]
    for n in a.worker or []:
        args += ["--worker", n]
    if a.sessions:
        args += ["--sessions", str(a.sessions)]
    return args


class Started:
    def __init__(self, pid: int):
        self.pid = pid


def ps_quote(s: str) -> str:
    return "'" + s.replace("'", "''") + "'"


def spawn(args: list[str]):
    """Start the loop as a background process that outlives the terminal. Its output goes to a file
    of its own in .factory/runner/out/ (Windows locks a running process's output file)."""
    out_dir = HOME / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in sorted(out_dir.glob("*.out"))[:-9]:
        try:
            old.unlink()
        except OSError:
            pass
    out_path = out_dir / f"{now().strftime('%Y%m%d-%H%M%S')}-{os.getpid()}.out"
    out = out_path.open("a", encoding="utf-8")
    if os.name == "nt":
        # An agent's shell (Claude Code, Codex) runs commands in a Windows job that is closed, with
        # everything in it, when the command ends. Break away from it so the runner keeps going.
        flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.CREATE_NO_WINDOW
        try:
            return subprocess.Popen(args, cwd=MAIN, stdout=out, stderr=out, stdin=subprocess.DEVNULL,
                                    creationflags=flags | subprocess.CREATE_BREAKAWAY_FROM_JOB, close_fds=True)
        except OSError:  # the job forbids breaking away: start it through Windows itself instead
            env_file = HOME / f"env-{os.getpid()}.json"
            env_file.write_text(json.dumps(dict(os.environ)), encoding="utf-8")
            cmd = 'cmd /c "' + subprocess.list2cmdline([*args, "--env-file", str(env_file)]) + \
                f' >> "{out_path}" 2>&1"'
            ps = ("$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments "
                  f"@{{CommandLine={ps_quote(cmd)}; CurrentDirectory={ps_quote(str(MAIN))}}}; "
                  "if ($r.ReturnValue -ne 0) { exit 1 }; $r.ProcessId")
            r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True)
            if r.returncode or not r.stdout.strip().isdigit():
                raise SystemExit(f"could not start the runner in the background: {r.stderr.strip()[-300:]}")
            return Started(int(r.stdout.strip()))
    return subprocess.Popen(args, cwd=MAIN, stdout=out, stderr=out, stdin=subprocess.DEVNULL, start_new_session=True)


def cmd_start(a) -> int:
    pid = running_pid()
    if pid:
        utf8_print(f"The runner is already running (pid {pid}). `python tools/runner.py status` shows it.")
        return 1
    cfg = me()
    selected(cfg, a.worker)
    HOME.mkdir(parents=True, exist_ok=True)
    STOP.unlink(missing_ok=True)
    p = spawn(loop_args(a))
    log("runner", f"started (pid {p.pid})")
    utf8_print(f"Runner started in the background (pid {p.pid}). Check it with `python tools/runner.py status`.")
    return 0


def cmd_stop(a) -> int:
    HOME.mkdir(parents=True, exist_ok=True)
    STOP.write_text(now_iso())
    pid = running_pid()
    if not pid:
        utf8_print("The runner is not running.")
        return 0
    if a.now:
        for w in load().get("workers", {}).values():
            if w.get("child_pid"):
                subprocess.run(["taskkill", "/PID", str(w["child_pid"]), "/T", "/F"] if os.name == "nt"
                               else ["kill", "-9", f"-{w['child_pid']}"], capture_output=True)
        utf8_print("Stopping now: running sessions were killed. Their claims expire, or the next start finishes them.")
    else:
        utf8_print("Stop requested: each worker stops after its current session.")
    log("runner", "stop requested" + (" (now)" if a.now else ""))
    return 0


def cmd_status(a) -> int:
    pid = running_pid()
    st = load()
    cfg = me()
    lines = [f"Runner: {'running (pid %d)' % pid if pid else 'not running'}"
             + (" - stop requested" if pid and STOP.exists() else "")]
    for name, w in st.get("workers", {}).items():
        since = w.get("session_started") if w.get("status") == "running" else w.get("updated")
        lines.append(f"- {name} ({w.get('model', '?')}): {w.get('status')} since {str(since)[:16]}; "
                     f"{w.get('sessions_done', 0)} sessions this run" + (f"; {w['note']}" if w.get("note") else ""))
    for fam, lim in (("claude", usage.claude_limits()), ("openai", usage.codex_limits())):
        if lim and lim.get("weekly_used_percent") is not None:
            lines.append(f"Usage {fam}: 5-hour {lim.get('five_hour_used_percent')}%, weekly "
                         f"{lim.get('weekly_used_percent')}% (resets {str(lim.get('weekly_resets_at'))[:16]})")
    # Results by this person merged since the runner's first worker started.
    t0 = min((parse_iso(w.get("started", "")) for w in st.get("workers", {}).values() if w.get("started")),
             default=None)
    if t0:
        try:
            base = fetch_main(cfg)
            out = git(MAIN, "log", base, f"--since={t0.isoformat()}", "--format=%s").stdout.splitlines()
            mine = [s for s in out if f"({cfg['login']} /" in s]
            res = [s for s in mine if re.search(r": (solved|disproved) \(", s)]
            lines.append(f"Merged since start: {len(mine)} sessions of yours, {len(res)} new results"
                         + "".join(f"\n  * {s}" for s in res))
        except RuntimeError as e:
            lines.append(f"(could not read main: {e})")
    tail = (HOME / "runner.log").read_text(encoding="utf-8").splitlines()[-a.lines:] if (HOME / "runner.log").exists() else []
    if tail:
        lines += ["Recent:"] + [f"  {t}" for t in tail]
    utf8_print("\n".join(lines))
    return 0


def cmd_once(a) -> int:
    cfg = me()
    w = selected(cfg, [a.worker])[0]
    r = run_session(cfg, w, dry=a.dry_run)
    utf8_print(json.dumps(r))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in (("start", cmd_start), ("loop", cmd_loop)):
        s = sub.add_parser(name)
        s.add_argument("--worker", action="append", help="only these workers (repeatable)")
        s.add_argument("--sessions", type=int, help="sessions per worker this run")
        s.set_defaults(fn=fn)
    t = sub.add_parser("stop")
    t.add_argument("--now", action="store_true")
    t.set_defaults(fn=cmd_stop)
    u = sub.add_parser("status")
    u.add_argument("--lines", type=int, default=8)
    u.set_defaults(fn=cmd_status)
    o = sub.add_parser("once")
    o.add_argument("--worker", required=True)
    o.add_argument("--dry-run", action="store_true")
    o.set_defaults(fn=cmd_once)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
