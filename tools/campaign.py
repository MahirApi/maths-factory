"""LEGACY (superseded by tools/runner.py, decision 15). Campaign state and decisions for the
T3 supervisor (see ops/SUPERVISOR.md).

A campaign is one run started by the owner with a budget. State lives in
ops/state/campaign.json (not committed); a log is written to ops/campaigns/<id>.md.

  python tools/campaign.py start --id <id> --control-thread <thread id> \
      --worker codex=<thread id>,<model id>,<thread title> --worker claude=<...> \
      [--codex-spend 50 | --codex-stop-at 90] [--claude-stop-at 90 | --claude-windows 4] [--schedule-id <id>]
  python tools/campaign.py status
      (includes claude_now, the latest Claude usage reading, and claude_pace: burn rate and the
       projected weekly % at the reset; decide sends one behind-pace notice per 6 hours when the
       projection falls 10+ points short of the target, which is --claude-stop-at or 100%)
  python tools/campaign.py check
      (the supervisor's first step: active flag, schedule id, control thread, T3 project and the
       live workers, in a few lines; records the usage reading like status)
  python tools/campaign.py decide --worker <name> --state <idle|running|limit|weekly-limit|error|needs-user|stop-requested> [--note "..."]
      prints JSON: {"action": "start-session"|"wait"|"retire"|"stop-campaign", "message": ..., "reason": ...}
  python tools/campaign.py set-schedule --schedule-id <id>
  python tools/campaign.py revive --worker <name> [--note "..."] [--model <id>] [--only review|any] [--codex-spend 10]
      (control thread only; --only review = a reviewer that claims only statement reviews and
       waits while none are queued; --codex-spend gives this worker its own Codex stop point)
  python tools/campaign.py add-worker --worker <name>=<thread id>,<model id>,<title> [--environment <id>] [--only review]
  python tools/campaign.py pause --worker <name> --until <ISO time | "">   (owner pause; current session finishes)
  python tools/campaign.py stop --reason "..."
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, all_problems, family, now_iso, parse_iso, utf8_print, write_text  # noqa: E402
import usage  # noqa: E402
from session import review_queue  # noqa: E402

STATE = ROOT / "ops" / "state" / "campaign.json"
LOGDIR = ROOT / "ops" / "campaigns"
WINDOW = dt.timedelta(hours=5)
CODEX_TOTAL_CAP = 100.0  # the most a Codex stop point can be (100 = until the weekly limit runs out)
MAX_ERRORS = 3  # failed sessions in a row before a worker is retired
ERROR_BACKOFF = dt.timedelta(minutes=30)
MAX_EMPTY_LIMITS = 3  # limits hit this many windows in a row with no finished session = treat as weekly limit
CLAUDE_FRESH = dt.timedelta(minutes=45)  # older Claude usage readings are not trusted for decisions
PACE_SPAN = dt.timedelta(hours=6)  # burn rate = change over (at most) the last 6 hours of readings
PACE_MIN_SPAN = dt.timedelta(hours=1)  # need at least this much history before projecting
PACE_SHORTFALL = 10.0  # warn when the projection at reset falls this many points short of the target
PACE_NOTICE_EVERY = dt.timedelta(hours=6)  # at most one behind-pace notice per 6 hours
T3_PROJECT = os.environ.get("MF_T3_PROJECT", "")  # T3 project of the worker threads (state "project" overrides)


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def load() -> dict:
    if not STATE.exists():
        return {"active": False}
    return json.loads(STATE.read_text(encoding="utf-8"))


def save(st: dict) -> None:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=1), encoding="utf-8")


def log(st: dict, line: str) -> None:
    LOGDIR.mkdir(parents=True, exist_ok=True)
    f = LOGDIR / f"{st['id']}.md"
    old = f.read_text(encoding="utf-8") if f.exists() else f"# Campaign {st['id']}\n\n"
    write_text(f, old + f"- {now_iso()} {line}\n")


def worker_prompt(w: dict, st: dict) -> str:
    only = f" --only {w['only']}" if w.get("only") else ""
    role = (" You are a REVIEWER: you only check draft statements (AGENTS.md, *Reviewing a draft*). "
            "If the start command says there is no review work, stop at once." if w.get("only") == "review" else "")
    return (f"You are the {w['family']} worker of Maths Factory campaign `{st['id']}`.{role} Read AGENTS.md, then run "
            f"exactly ONE session:\n\n"
            f"    python tools/session.py start --model \"{w['model']}\" --thread \"{w['title']}\"{only}\n\n"
            f"Follow the briefing until the session ends with `python tools/session.py end ...`. If a session from "
            f"before is still active, the start command says so: finish or abort it first.\n\n"
            f"This is an UNATTENDED campaign: the owner is away. Never ask a question or wait for input. Follow "
            f"AGENTS.md's \"Unattended campaigns\" section for anything that would normally need the owner. "
            f"When you are done, give your short report, and make the LAST line of your final message exactly one of:\n"
            f"FACTORY: continue\nFACTORY: stop - <what is broken> (only if the tooling or git is broken so that "
            f"further sessions would waste effort)")


def new_result_since(start: str) -> list[str]:
    t0 = parse_iso(start)
    out = []
    for p in all_problems():
        if p.get("kind") == "open" and p.get("status") in ("solved", "disproved"):
            v = parse_iso(p.get("verified_at"))
            if v and t0 and v >= t0:
                out.append(p.id)
    return out


def claude_now() -> dict | None:
    """The latest Claude usage reading, or None when missing or stale."""
    lim = usage.claude_limits()
    seen = parse_iso(lim.get("observed_at", "")) if lim else None
    return lim if seen and now() - seen <= CLAUDE_FRESH else None


def claude_target(st: dict, w: dict | None = None) -> float:
    return float((w or {}).get("claude_stop_at") or st["budget"].get("claude_stop_at") or 100.0)


def claude_pace(st: dict) -> dict | None:
    """Record the current Claude reading in the state and project weekly usage at the reset.

    Burn rate is the change in weekly % over the last few hours of readings from the same weekly
    window. The caller saves the state."""
    lim = claude_now()
    if not lim:
        return None
    reads = st.setdefault("claude_readings", [])
    reads[:] = [r for r in reads if r["weekly_resets_at"] == lim["weekly_resets_at"]
                and now() - parse_iso(r["at"]) <= dt.timedelta(hours=24)]
    if not reads or parse_iso(lim["observed_at"]) - parse_iso(reads[-1]["at"]) >= dt.timedelta(minutes=10):
        reads.append({"at": lim["observed_at"], "weekly": lim["weekly_used_percent"],
                      "weekly_resets_at": lim["weekly_resets_at"]})
    used, reset = lim["weekly_used_percent"], parse_iso(lim["weekly_resets_at"])
    hours_left = max((reset - now()).total_seconds() / 3600, 0.0) if reset else None
    pace = {"weekly_used_percent": used, "five_hour_used_percent": lim["five_hour_used_percent"],
            "weekly_resets_at": lim["weekly_resets_at"], "hours_left": round(hours_left, 1) if hours_left is not None else None,
            "target_percent": claude_target(st)}
    newest = parse_iso(lim["observed_at"])
    base = next((r for r in reads if newest - parse_iso(r["at"]) <= PACE_SPAN), None)
    span = (newest - parse_iso(base["at"])) if base else dt.timedelta(0)
    if base and span >= PACE_MIN_SPAN and hours_left is not None:
        rate = max(used - base["weekly"], 0.0) / (span.total_seconds() / 3600)
        pace["percent_per_hour"] = round(rate, 2)
        pace["projected_at_reset"] = round(min(used + rate * hours_left, 100.0), 1)
    return pace


def five_hour_full(w: dict) -> dt.datetime | None:
    """If the worker's family has used up its 5-hour window (per the usage reading), when it resets."""
    lim = usage.codex_limits() if w["family"] == "openai" else claude_now() if w["family"] == "claude" else None
    if not lim or lim.get("five_hour_used_percent") is None or float(lim["five_hour_used_percent"]) < 99:
        return None
    reset = parse_iso(lim.get("five_hour_resets_at", ""))
    return reset if reset and reset > now() else None


def pace_notice(st: dict) -> str:
    """A behind-pace warning for the control thread, at most once per PACE_NOTICE_EVERY."""
    if not [w for w in st["workers"].values() if w["family"] == "claude" and not w["retired"]]:
        return ""
    p = claude_pace(st)
    if not p or p.get("projected_at_reset") is None or (p["hours_left"] or 0) < 1:
        return ""
    if p["projected_at_reset"] >= p["target_percent"] - PACE_SHORTFALL:
        return ""
    last = parse_iso(st.get("pace_notified_at", ""))
    if last and now() - last < PACE_NOTICE_EVERY:
        return ""
    st["pace_notified_at"] = now_iso()
    msg = (f"Claude usage is behind pace: weekly {p['weekly_used_percent']:.0f}% now, about "
           f"{p['percent_per_hour']:.1f}%/h, so about {p['projected_at_reset']:.0f}% at the reset "
           f"({p['weekly_resets_at']}, {p['hours_left']:.0f} h away). Target {p['target_percent']:.0f}%.")
    log(st, msg)
    return f"Maths Factory: {msg}"


def budget_left(w: dict, st: dict) -> tuple[bool, str]:
    if w["family"] == "openai":
        lim = usage.codex_limits()
        if not lim or lim.get("weekly_used_percent") is None:
            return True, "codex usage unknown; continuing"
        used = float(lim["weekly_used_percent"])
        stop_at = min(float(w.get("codex_stop_at") or st["budget"].get("codex_stop_at") or CODEX_TOTAL_CAP),
                      CODEX_TOTAL_CAP)
        if used >= stop_at:
            return False, f"Codex weekly usage {used:.0f}% reached the campaign stop point {stop_at:.0f}%"
        return True, f"Codex weekly {used:.0f}% < stop point {stop_at:.0f}%"
    lim = claude_now() if w["family"] == "claude" else None
    if lim and (w.get("claude_stop_at") or st["budget"].get("claude_stop_at")):
        used, stop_at = lim["weekly_used_percent"], claude_target(st, w)
        if used >= stop_at:
            return False, f"Claude weekly usage {used:.0f}% reached the campaign stop point {stop_at:.0f}%"
        return True, f"Claude weekly {used:.0f}% < stop point {stop_at:.0f}%"
    windows = st["budget"].get("windows", {}).get(w["name"])
    if windows is None:
        if lim:
            return True, f"Claude weekly {lim['weekly_used_percent']:.0f}%, 5h {lim['five_hour_used_percent']:.0f}%"
        return True, "no window budget set"
    if w["windows_used"] >= windows and not window_open(w):
        return False, f"{w['windows_used']} of {windows} five-hour windows used"
    return True, f"{w['windows_used']} of {windows} windows used"


def window_open(w: dict) -> bool:
    start = parse_iso(w.get("window_start", ""))
    return bool(start and now() < start + WINDOW and not w.get("limit_hit_in_window"))


def limited_until(w: dict) -> dt.datetime | None:
    """When a usage limit was hit, the earliest time to try again."""
    if not w.get("limit_hit_at"):
        return None
    if w["family"] in ("openai", "claude"):
        lim = usage.codex_limits() if w["family"] == "openai" else usage.claude_limits()
        r = parse_iso(lim.get("five_hour_resets_at", "")) if lim else None
        hit = parse_iso(w["limit_hit_at"])
        if r and r > hit:
            # Only the window the limit was hit in counts. A reading whose window began after
            # the hit (the old window reset, then new use opened another) means the limit is over.
            if r - WINDOW > hit + dt.timedelta(minutes=5):
                return None
            return r + dt.timedelta(minutes=2)
    start = parse_iso(w.get("window_start", "")) or parse_iso(w["limit_hit_at"])
    return start + WINDOW + dt.timedelta(minutes=5)


def cmd_start(a) -> int:
    st = load()
    if st.get("active"):
        raise SystemExit(f"Campaign {st['id']} is already active. Stop it first.")
    workers = {}
    for spec in a.worker:
        name, rest = spec.split("=", 1)
        thread, model, title = [x.strip() for x in rest.split(",", 2)]
        workers[name] = {"name": name, "thread": thread, "model": model, "title": title, "family": family(model),
                         "state": "new", "sessions": 0, "errors": 0, "windows_used": 0, "window_start": "",
                         "limit_hit_at": "", "limit_hit_in_window": False, "retired": ""}
    budget = {"windows": {}}
    lim = usage.codex_limits()
    if a.codex_stop_at is not None:
        budget["codex_stop_at"] = a.codex_stop_at
    elif a.codex_spend is not None:
        base = float(lim["weekly_used_percent"]) if lim and lim.get("weekly_used_percent") is not None else 0.0
        budget["codex_stop_at"] = min(base + a.codex_spend, CODEX_TOTAL_CAP)
    for name, w in workers.items():
        if w["family"] != "openai" and a.claude_windows is not None:
            budget["windows"][name] = a.claude_windows
    if a.claude_stop_at is not None:
        budget["claude_stop_at"] = min(a.claude_stop_at, 100.0)
    st = {"active": True, "id": a.id, "started": now_iso(), "control_thread": a.control_thread,
          "schedule_id": a.schedule_id or "", "budget": budget, "workers": workers,
          "codex_at_start": lim, "claude_at_start": usage.claude_limits()}
    save(st)
    log(st, f"started. budget={json.dumps(budget)} workers={[w['name'] + ':' + w['model'] for w in workers.values()]}")
    utf8_print(json.dumps(st, indent=1))
    return 0


def cmd_set_schedule(a) -> int:
    st = load()
    st["schedule_id"] = a.schedule_id
    save(st)
    utf8_print("ok")
    return 0


def out(action: str, reason: str, **kw) -> int:
    utf8_print(json.dumps({"action": action, "reason": reason, **kw}, indent=1))
    return 0


def cmd_decide(a) -> int:
    st = load()
    if not st.get("active"):
        return out("stop-campaign", "no active campaign")
    w = st["workers"].get(a.worker)
    if not w:
        raise SystemExit(f"unknown worker {a.worker}")
    if w["retired"]:
        return out("wait", f"worker retired: {w['retired']}")
    if a.state == "running":
        w["state"] = "running"
        save(st)
        return out("wait", "session running")
    subprocess.run(["git", "pull", "-q", "--rebase", "origin", "main"], cwd=ROOT, capture_output=True)
    # Unattended: a verified result is announced once, and the campaign keeps going.
    notify = ""
    fresh = [r for r in new_result_since(st["started"]) if r not in st.setdefault("announced", [])]
    if fresh:
        st["announced"] += fresh
        log(st, f"verified result(s): {', '.join(fresh)}")
        notify = f"Maths Factory: Lean-verified result {', '.join(fresh)} (campaign {st['id']} continues)."
    notify = " ".join(x for x in (notify, pace_notice(st)) if x)
    # The usage reading is more reliable than a worker's error text: a used-up weekly limit retires.
    lim = claude_now() if w["family"] == "claude" else None
    if lim and lim["weekly_used_percent"] >= 100 and a.state != "weekly-limit":
        a.state, a.note = "weekly-limit", f"Claude weekly usage {lim['weekly_used_percent']:.0f}% (usage reading)"
    # A run that failed while the 5-hour window is full failed on the limit, whatever the thread
    # shows (Codex reports limits as an error item that a message read can miss).
    full = five_hour_full(w)
    if full and a.state == "error":
        a.state, a.note = "limit", f"5-hour usage full per usage reading; resets {full.isoformat()}"

    def o(action: str, reason: str, **kw) -> int:  # out(), plus the result notice if there is one
        if notify:
            kw["notify"] = f"{notify} {kw['notify']}" if kw.get("notify") else notify
        if action == "retire" and not [x for x in st["workers"].values() if not x["retired"]]:
            action, reason = "stop-campaign", f"every worker is retired (last: {reason})"
        return out(action, reason, **kw)

    if a.state in ("needs-user", "stop-requested"):
        w["retired"] = f"{a.state}: {a.note or ''}"
        log(st, f"{w['name']} retired ({w['retired']})")
        save(st)
        return o("retire", w["retired"], notify=f"Maths Factory {w['name']} worker stopped: {a.note or a.state}")
    if a.state == "error":
        if w["state"] != "errored":  # count each failed session once, however many check-ins see it
            w["errors"] += 1
            w["state"] = "errored"
            w["retry_after"] = (now() + ERROR_BACKOFF).isoformat()
            log(st, f"{w['name']} error #{w['errors']}: {a.note or ''}")
            if w["errors"] >= MAX_ERRORS:
                w["retired"] = f"{w['errors']} errors in a row: {a.note or ''}"
                save(st)
                return o("retire", w["retired"],
                         notify=f"Maths Factory {w['name']} worker stopped after repeated errors: {a.note or ''}")
        if now() < parse_iso(w["retry_after"]):
            save(st)
            return o("wait", f"error backoff until {w['retry_after']}")
    if a.state == "limit":
        w["state"] = "limited"
        if not w["limit_hit_at"] or w.get("limit_logged_for") != w.get("window_start"):
            w["limit_hit_at"] = now_iso()
            w["limit_hit_in_window"] = True
            w["limit_logged_for"] = w.get("window_start")
            w["empty_limits"] = w.get("empty_limits", 0) + 1 if not w.get("done_in_window") else 0
            log(st, f"{w['name']} hit its 5-hour limit ({w.get('done_in_window', 0)} sessions finished this window)")
            if w["empty_limits"] >= MAX_EMPTY_LIMITS:
                a.state, a.note = "weekly-limit", f"limit hit {w['empty_limits']} windows in a row with no finished session"
    if a.state == "weekly-limit":
        w["retired"] = f"weekly limit: {a.note or ''}"
        log(st, f"{w['name']} retired ({w['retired']})")
        save(st)
        if not [x for x in st["workers"].values() if not x["retired"]]:
            return o("stop-campaign", "all workers finished (weekly limits)",
                       notify=f"Maths Factory campaign {st['id']} finished: weekly limits used up. Summary: ops/campaigns/{st['id']}.md")
        return o("retire", w["retired"], notify=f"Maths Factory {w['name']} worker used up its weekly limit and is retired.")
    if a.state == "idle":
        w["errors"] = 0
        if w["state"] in ("starting", "running"):  # a session we started has finished normally
            w["state"] = "idle"
            w["done_in_window"] = w.get("done_in_window", 0) + 1
            w["empty_limits"] = 0
    until = limited_until(w)
    if until and now() < until:
        save(st)
        return o("wait", f"usage limit; retry after {until.isoformat()}")
    ok, why = budget_left(w, st)
    if not ok:
        w["retired"] = why
        log(st, f"{w['name']} budget done: {why}")
        save(st)
        live = [x for x in st["workers"].values() if not x["retired"]]
        if not live:
            return o("stop-campaign", "all workers finished their budgets",
                       notify=f"Maths Factory campaign {st['id']} finished its budget. Summary: ops/campaigns/{st['id']}.md")
        return o("retire", why)
    # Owner pause: finish the current session, start no new one until the given time.
    paused = parse_iso(w.get("paused_until", ""))
    if paused and now() < paused:
        save(st)
        return o("wait", f"paused by the owner until {w['paused_until']}")
    # A reviewer waits (spending nothing) while no draft is queued for its family; it retires
    # once it is the only worker left, since nobody else will write new drafts.
    if w.get("only") == "review" and not review_queue(w["family"]):
        others = [x for x in st["workers"].values() if not x["retired"] and x is not w]
        if not others:
            w["retired"] = "review queue empty and no other worker is drafting"
            log(st, f"{w['name']} retired ({w['retired']})")
            save(st)
            return o("retire", w["retired"])
        save(st)
        return o("wait", "reviewer: no draft statements waiting")
    # Don't start a session that would fail at once on a full 5-hour window (e.g. the owner's
    # own use filled it).
    if full:
        save(st)
        return o("wait", f"5-hour usage full; resets {full.isoformat()}")
    # New 5-hour window if none is open (first session, after a limit, or 5 hours passed).
    if not window_open(w):
        if w["family"] != "openai":
            windows = st["budget"].get("windows", {}).get(w["name"])
            if windows is not None and w["windows_used"] >= windows:
                w["retired"] = f"{w['windows_used']} of {windows} windows used"
                save(st)
                return o("retire", w["retired"])
        w["windows_used"] += 1
        w["window_start"] = now_iso()
        w["limit_hit_in_window"] = False
        w["limit_hit_at"] = ""
        w["done_in_window"] = 0
        log(st, f"{w['name']} window {w['windows_used']} starts")
    w["sessions"] += 1
    w["state"] = "starting"
    save(st)
    log(st, f"{w['name']} session {w['sessions']} ({why})")
    extra = {"environment": w["environment"]} if w.get("environment") else {}
    return o("start-session", why, thread=w["thread"], fresh_context=True, message=worker_prompt(w, st), **extra)


def cmd_revive(a) -> int:
    """Put a retired worker back to work (the control thread's call, after fixing the cause)."""
    st = load()
    w = st["workers"][a.worker]
    log(st, f"{w['name']} revived (was retired: {w['retired']}): {a.note or ''}")
    w.update(retired="", errors=0, state="idle", retry_after="", empty_limits=0)
    if a.model:
        w["model"], w["family"] = a.model, family(a.model)
    if a.only:
        w["only"] = "" if a.only == "any" else a.only
    if a.codex_spend is not None:
        lim = usage.codex_limits()
        base = float(lim["weekly_used_percent"]) if lim and lim.get("weekly_used_percent") is not None else 0.0
        w["codex_stop_at"] = min(base + a.codex_spend, CODEX_TOTAL_CAP)
    log(st, f"{w['name']} now: model={w['model']} only={w.get('only') or 'any'} "
            f"codex_stop_at={w.get('codex_stop_at', '-')}")
    st["active"] = True
    save(st)
    utf8_print(f"revived {a.worker}")
    return 0


def cmd_add_worker(a) -> int:
    """Add a worker to the running campaign (control thread's call)."""
    st = load()
    name, rest = a.worker.split("=", 1)
    if name in st["workers"]:
        raise SystemExit(f"worker {name} already exists")
    thread, model, title = [x.strip() for x in rest.split(",", 2)]
    st["workers"][name] = {"name": name, "thread": thread, "model": model, "title": title, "family": family(model),
                           "state": "new", "sessions": 0, "errors": 0, "windows_used": 0, "window_start": "",
                           "limit_hit_at": "", "limit_hit_in_window": False, "retired": "",
                           "environment": a.environment or "", "only": a.only or ""}
    log(st, f"worker {name} added: {model}" + (f" on environment {a.environment}" if a.environment else ""))
    save(st)
    utf8_print(f"added {name}")
    return 0


def cmd_pause(a) -> int:
    """Owner pause (control thread's call): no new sessions until --until (ISO time; "" clears)."""
    st = load()
    w = st["workers"][a.worker]
    w["paused_until"] = a.until
    log(st, f"{w['name']} paused until {a.until}" if a.until else f"{w['name']} pause cleared")
    save(st)
    utf8_print(f"{a.worker} paused_until={a.until or '-'}")
    return 0


def cmd_retire(a) -> int:
    """Retire a worker on the owner's request (the control thread's call). Never revived automatically."""
    st = load()
    w = st["workers"][a.worker]
    w["retired"] = f"owner stopped: {a.reason}"
    log(st, f"{w['name']} retired ({w['retired']})")
    save(st)
    utf8_print(f"retired {a.worker}")
    return 0


def cmd_status(a) -> int:
    st = load()
    st["codex_now"] = usage.codex_limits()
    if st.get("active"):
        st["claude_pace"] = claude_pace(st)
        save({k: v for k, v in st.items() if k not in ("codex_now", "claude_pace")})
    st["claude_now"] = usage.claude_limits()
    st.pop("claude_readings", None)  # kept in the state file; too long to print
    utf8_print(json.dumps(st, indent=1))
    return 0


def cmd_check(a) -> int:
    """The supervisor's compact first step: only what a check-in needs, so each one stays cheap."""
    st = load()
    if st.get("active"):
        st["claude_pace"] = claude_pace(st)  # records the usage reading, as status does
        save({k: v for k, v in st.items() if k != "claude_pace"})
    live = [{"name": w["name"], "thread": w["thread"], **({"environment": w["environment"]} if w.get("environment") else {})}
            for w in st.get("workers", {}).values() if not w.get("retired")]
    utf8_print(json.dumps({"active": bool(st.get("active")), "schedule_id": st.get("schedule_id", ""),
                           "control_thread": st.get("control_thread", ""),
                           "project": st.get("project", T3_PROJECT), "workers": live}, indent=1))
    return 0


def cmd_stop(a) -> int:
    st = load()
    if not st.get("active"):
        utf8_print("no active campaign")
        return 0
    st["active"] = False
    st["stopped"] = now_iso()
    st["stop_reason"] = a.reason
    lines = [f"stopped: {a.reason}"] + [
        f"{w['name']} ({w['model']}): {w['sessions']} sessions, {w['windows_used']} windows, retired: {w['retired'] or '-'}"
        for w in st["workers"].values()]
    for line in lines:
        log(st, line)
    save(st)
    # Save the campaign log in the repo.
    for cmd in (["git", "add", "ops/campaigns"],
                ["git", "commit", "-q", "-m", f"[ops] campaign {st['id']} stopped: {a.reason}", "-m", "Model: supervisor"],
                ["git", "pull", "-q", "--rebase", "origin", "main"],
                ["git", "push", "-q", "origin", "HEAD:main"]):
        subprocess.run(cmd, cwd=ROOT, capture_output=True)
    utf8_print(json.dumps({"stopped": st["id"], "schedule_id": st.get("schedule_id", "")}))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("start")
    s.add_argument("--id", required=True)
    s.add_argument("--control-thread", required=True)
    s.add_argument("--worker", action="append", required=True, help="name=threadId,model,title")
    s.add_argument("--codex-spend", type=float)
    s.add_argument("--codex-stop-at", type=float)
    s.add_argument("--claude-windows", type=int)
    s.add_argument("--claude-stop-at", type=float, help="stop Claude workers at this weekly usage %%")
    s.add_argument("--schedule-id")
    s.set_defaults(fn=cmd_start)
    d = sub.add_parser("decide")
    d.add_argument("--worker", required=True)
    d.add_argument("--state", required=True, choices=["idle", "running", "limit", "weekly-limit", "error", "needs-user", "stop-requested"])
    d.add_argument("--note")
    d.set_defaults(fn=cmd_decide)
    sub.add_parser("status").set_defaults(fn=cmd_status)
    sub.add_parser("check").set_defaults(fn=cmd_check)
    rv = sub.add_parser("revive")
    rv.add_argument("--worker", required=True)
    rv.add_argument("--note")
    rv.add_argument("--model")
    rv.add_argument("--only", choices=["review", "any"])
    rv.add_argument("--codex-spend", type=float)
    rv.set_defaults(fn=cmd_revive)
    rt = sub.add_parser("retire")
    rt.add_argument("--worker", required=True)
    rt.add_argument("--reason", required=True)
    rt.set_defaults(fn=cmd_retire)
    aw = sub.add_parser("add-worker")
    aw.add_argument("--worker", required=True, help="name=threadId,model,title")
    aw.add_argument("--environment", help="T3 environmentId when the worker runs on another machine")
    aw.add_argument("--only", choices=["review"])
    aw.set_defaults(fn=cmd_add_worker)
    pz = sub.add_parser("pause")
    pz.add_argument("--worker", required=True)
    pz.add_argument("--until", required=True, help='ISO time, e.g. 2026-12-25T23:00:00Z; "" clears')
    pz.set_defaults(fn=cmd_pause)
    x = sub.add_parser("stop")
    x.add_argument("--reason", required=True)
    x.set_defaults(fn=cmd_stop)
    ss = sub.add_parser("set-schedule")
    ss.add_argument("--schedule-id", required=True)
    ss.set_defaults(fn=cmd_set_schedule)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
