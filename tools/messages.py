"""The message board: notes from the owner to people's agents, in ops/MESSAGES.md.

When to use which kind of message, and the owner's other controls: ops/CONTROLS.md.

  python tools/messages.py list [--all]                     every message (owner's check-in), OVERDUE marked
  python tools/messages.py inbox --login <login>            a person's manager: what is open for them
  python tools/messages.py add --to <address> [--standing] [--until DATE] [--urgent] [--answer-by DATE] "<text>"
                                                            owner only; then commit and push to main

Addresses (`to:`):
  everyone              every agent of every person (always standing)
  everyone/<family>     every agent of that model family: claude, openai, google (always standing)
  <login>               all of that person's agents: their workers do it, their manager sees it
  <login>/manager       only that person's manager (the thread they check in with)
  <login>/person        the person themselves, through their manager, who asks them and records
                        their answer (`session.py reply --person ...`)
  <login>/<worker>      one of their workers, by worker name (or a family name: all their workers
                        of that family)

Options (an `options:` line under the header):
  standing              a rule for every session until the owner closes it; without it a message
                        is a one-off job: the first worker to see it takes it (`> taken by` line,
                        through a small pull request) and does it, and it closes it when done
  until YYYY-MM-DD      hidden after that day
  urgent                also shown at every `session.py sync`, so a running session sees it
  answer by YYYY-MM-DD  the owner's check-in flags it as OVERDUE if nobody has replied by then

Each session's briefing (`session.py start`) shows the open messages for that worker. Agents
answer with `session.py end --reply "M-001: ..."` or, any time, `session.py reply`. The merge gate
lets anyone but the owner only add signed replies under messages to them, take a one-off message
to them, and close a one-off message to them. Only the owner writes messages (decision 25).

Format of one message (the header line is parsed; keep its shape):

  ## M-001 · 2026-12-30 · to: MahirApi/manager · open
  options: answer by 2027-01-02
  The message text, any number of lines.
  > taken by MahirApi/claude, 2026-12-31
  > reply from MahirApi, 2026-12-31: what was done
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, utf8_print  # noqa: E402

PATH = "ops/MESSAGES.md"
FILE = ROOT / PATH
LOGIN = r"[A-Za-z0-9][A-Za-z0-9-]*"
HEADER = re.compile(rf"^## (?P<id>M-\d{{3,}}) · (?P<date>\d{{4}}-\d{{2}}-\d{{2}}) · to: (?P<to>{LOGIN}(?:/[A-Za-z0-9._-]+)?) · (?P<status>open|done)$")
REPLY = re.compile(rf"^> reply from (?P<who>{LOGIN}), (?P<date>\d{{4}}-\d{{2}}-\d{{2}}): \S.*$")
TAKE = re.compile(rf"^> taken by (?P<who>{LOGIN})/(?P<worker>[A-Za-z0-9._-]+), (?P<date>\d{{4}}-\d{{2}}-\d{{2}})$")
OPTIONS = re.compile(r"^options: (?P<opts>.+)$")
EVERYONE = "everyone"
FAMILIES = ("claude", "openai", "google")
ROLES = ("manager", "person")
TAKE_DAYS = 2  # a take older than this, with the message still open, may be taken again
PERSON_ANSWER = "Person's answer:"

# Replies are public: keep people's private details out of them (ops/CONTROLS.md, "Protecting
# contributors"). Deliberately narrow, so ordinary answers (versions, errors, repo paths) pass.
LEAKS = [
    (re.compile(r"[\w.+-]+@(?!users\.noreply\.github\.com\b)[\w-]+(\.[\w-]+)+"), "an email address"),
    (re.compile(r"(?i)\b[a-z]:[\\/]+users[\\/]+[^\\/\s]+|(?<![\w.])/(home|Users)/[^/\s]+"),
     "a home-folder path (write `~/...` or a path inside the repo)"),
    (re.compile(r"\b(ghp|gho|ghu|ghs|github_pat)_[A-Za-z0-9_]{16,}|\bsk-[A-Za-z0-9_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY"),
     "what looks like a token or key"),
]


def leak(text: str) -> str:
    """'' if a reply is safe to make public, otherwise what personal detail it seems to contain."""
    for pat, what in LEAKS:
        if pat.search(text):
            return what
    return ""


def today() -> dt.date:
    return dt.datetime.now(dt.timezone.utc).date()


def parse_options(text: str) -> dict:
    out = {"standing": False, "until": "", "urgent": False, "answer_by": ""}
    for part in (p.strip() for p in text.split(",")):
        if part == "standing":
            out["standing"] = True
        elif part == "urgent":
            out["urgent"] = True
        elif m := re.fullmatch(r"until (\d{4}-\d{2}-\d{2})", part):
            out["until"] = m.group(1)
        elif m := re.fullmatch(r"answer by (\d{4}-\d{2}-\d{2})", part):
            out["answer_by"] = m.group(1)
        elif part:
            out.setdefault("unknown", []).append(part)
    return out


def parse(text: str) -> tuple[list[str], list[dict]]:
    """(lines before the first message, messages)."""
    lines = text.replace("\r\n", "\n").split("\n")
    pre: list[str] = []
    msgs: list[dict] = []
    for line in lines:
        m = HEADER.match(line)
        if m:
            msgs.append({**m.groupdict(), "options_line": "", "body": [], "log": [], "bad": []})
            continue
        if not msgs:
            pre.append(line)
            continue
        cur = msgs[-1]
        if REPLY.match(line) or TAKE.match(line):
            cur["log"].append(line)
        elif cur["log"] and line.strip():
            cur["bad"].append(line)  # text after the replies that is not a reply
        elif not cur["body"] and not cur["options_line"] and OPTIONS.match(line):
            cur["options_line"] = line
        elif cur["log"]:
            continue  # blank line among replies
        else:
            cur["body"].append(line)
    for m in msgs:
        while m["body"] and not m["body"][-1].strip():
            m["body"].pop()
        o = OPTIONS.match(m["options_line"])
        m["options"] = parse_options(o.group("opts") if o else "")
        who, _, sub = m["to"].partition("/")
        m["who"], m["sub"] = who, sub
        if who.lower() == EVERYONE:
            m["options"]["standing"] = True
    return pre, msgs


def load(text: str | None = None) -> list[dict]:
    if text is None:
        text = FILE.read_text(encoding="utf-8") if FILE.exists() else ""
    return parse(text)[1]


def render(pre: list[str], msgs: list[dict]) -> str:
    out = list(pre)
    while out and not out[-1].strip():
        out.pop()
    for m in msgs:
        out += ["", f"## {m['id']} · {m['date']} · to: {m['to']} · {m['status']}"]
        if m["options_line"]:
            out.append(m["options_line"])
        out += [*m["body"], *m["log"]]
    return "\n".join(out).rstrip("\n") + "\n"


def expired(m: dict) -> bool:
    try:
        return bool(m["options"]["until"]) and dt.date.fromisoformat(m["options"]["until"]) < today()
    except ValueError:
        return False


def replies(m: dict) -> list[re.Match]:
    return [r for r in (REPLY.match(x) for x in m["log"]) if r]


def live_take(m: dict) -> re.Match | None:
    """The take that still holds this one-off message (None if untaken or the take went stale)."""
    takes = [t for t in (TAKE.match(x) for x in m["log"]) if t]
    if not takes:
        return None
    t = takes[-1]
    try:
        return t if dt.date.fromisoformat(t.group("date")) >= today() - dt.timedelta(days=TAKE_DAYS) else None
    except ValueError:
        return None


def overdue(m: dict) -> bool:
    try:
        return (m["status"] == "open" and bool(m["options"]["answer_by"]) and not replies(m)
                and dt.date.fromisoformat(m["options"]["answer_by"]) < today())
    except ValueError:
        return False


def addressed_to_person(m: dict, login: str) -> bool:
    return m["who"].lower() in (login.lower(), EVERYONE)


def for_worker(m: dict, login: str, worker: str, fam: str) -> bool:
    """Is this message for this worker's sessions (ignoring status)?"""
    who, sub = m["who"].lower(), m["sub"].lower()
    if who == EVERYONE:
        return not sub or sub == fam
    if who != login.lower():
        return False
    return not sub or (sub not in ROLES and sub in (worker.lower(), fam))


def for_manager(m: dict, login: str) -> bool:
    return m["who"].lower() == login.lower() and m["sub"].lower() in ROLES or \
        (m["who"].lower() == EVERYONE and not m["sub"])


def open_for_worker(login: str, worker: str, fam: str, msgs: list[dict] | None = None) -> list[dict]:
    msgs = load() if msgs is None else msgs
    out = []
    for m in msgs:
        if m["status"] != "open" or expired(m) or not for_worker(m, login, worker, fam):
            continue
        if not m["options"]["standing"]:
            t = live_take(m)
            if t and not (t.group("who").lower() == login.lower() and t.group("worker").lower() == worker.lower()):
                continue  # another worker is on it
        out.append(m)
    return out


def to_take(login: str, worker: str, fam: str, msgs: list[dict] | None = None) -> list[str]:
    """One-off messages for this worker that nobody holds: session.py start takes them."""
    return [m["id"] for m in open_for_worker(login, worker, fam, msgs)
            if not m["options"]["standing"] and not live_take(m)]


def describe(m: dict) -> str:
    o = m["options"]
    bits = ["standing rule" if o["standing"] else "one-off job"]
    if o["urgent"]:
        bits.append("URGENT")
    if o["answer_by"]:
        bits.append(f"answer by {o['answer_by']}")
    if o["until"]:
        bits.append(f"until {o['until']}")
    return f"{m['id']} ({m['date']}, to {m['to']}; {', '.join(bits)})"


def show_lines(m: dict, indent: str = "    ") -> list[str]:
    return [f"{indent}{x}" for x in m["body"] if x.strip()] + [f"{indent}{x}" for x in m["log"]]


def briefing_lines(login: str, worker: str, fam: str, took: list[str] | None = None) -> list[str]:
    mine = open_for_worker(login, worker, fam)
    if not mine:
        return []
    took = took or []
    out = [f"MESSAGES: {len(mine)} open message(s) from the owner ({PATH}). Read them before the problem:"]
    for m in mine:
        if m["options"]["standing"]:
            how = "A standing rule: follow it in this session."
        elif m["id"] in took:
            how = "You took this one-off job: do it in this session, then close it (`--done`)."
        else:
            how = "A one-off job your worker already took: finish it in this session."
        out.append(f"  {describe(m)}: {how}")
        out += show_lines(m)
    out.append("  Do what they ask within AGENTS.md's rules. Answer every question: `session.py end --reply \"M-...: <answer>\"` "
               "(or `session.py reply` any time); `--done M-...` closes a one-off job to you. If one needs your person, tell them.")
    return out


def urgent_lines(text: str, login: str, worker: str, fam: str, seen: list[str]) -> tuple[list[str], list[str]]:
    """Urgent messages on main this session has not shown yet (for session.py sync)."""
    new = [m for m in open_for_worker(login, worker, fam, load(text)) if m["options"]["urgent"] and m["id"] not in seen]
    out = []
    for m in new:
        out.append(f"URGENT MESSAGE from the owner: {describe(m)}. Act on it now, before your next round:")
        out += show_lines(m)
    return out, [m["id"] for m in new]


# ---- writing (agents through their pull requests; the owner directly) ----

def _edit(fn) -> None:
    pre, msgs = parse(FILE.read_text(encoding="utf-8"))
    fn(msgs)
    FILE.write_bytes(render(pre, msgs).encode("utf-8"))


def _find(msgs: list[dict], msg_id: str) -> dict:
    hit = [m for m in msgs if m["id"] == msg_id]
    if not hit:
        raise SystemExit(f"{PATH} has no message {msg_id}")
    return hit[0]


def take(msg_id: str, login: str, worker: str) -> None:
    def fn(msgs):
        m = _find(msgs, msg_id)
        m["log"].append(f"> taken by {login}/{worker}, {today().isoformat()}")
    _edit(fn)


def reply(msg_id: str, who: str, text: str, done: bool = False, person: bool = False) -> None:
    """Add a reply under a message (and close it) in the worktree's ops/MESSAGES.md."""
    def fn(msgs):
        m = _find(msgs, msg_id)
        if not addressed_to_person(m, who):
            raise SystemExit(f"{msg_id} is for {m['to']}, not {who}: only its addressee answers it")
        body = " ".join(text.split())
        if person and body:
            body = f"{PERSON_ANSWER} {body}"
        if body and leak(body):
            raise SystemExit(f"{msg_id}: the reply contains {leak(body)}. Replies are public: leave it out.")
        if body:
            m["log"].append(f"> reply from {who}, {today().isoformat()}: {body}")
        if done:
            why = close_refused(m, who)
            if why:
                raise SystemExit(f"{msg_id}: {why}")
            m["status"] = "done"
    _edit(fn)


def close_refused(m: dict, who: str) -> str:
    """'' if `who` (not the owner) may close this message now, otherwise why not."""
    if m["who"].lower() != who.lower():
        return "only the owner closes a message to everyone"
    if m["options"]["standing"]:
        return "it is a standing rule; only the owner closes it"
    if m["sub"].lower() == "person" and not any(PERSON_ANSWER in r.group(0) for r in replies(m)):
        return f"it asks your person: record their answer first (`session.py reply --person ...`, which starts it with \"{PERSON_ANSWER}\")"
    return ""


def add(to: str, text: str, standing: bool = False, until: str = "", urgent: bool = False, answer_by: str = "") -> str:
    if not re.fullmatch(rf"{LOGIN}(?:/[A-Za-z0-9._-]+)?", to):
        raise SystemExit(f"bad address {to!r}: see the list in tools/messages.py")
    who, _, sub = to.partition("/")
    if who.lower() == EVERYONE:
        standing = True
        if sub and sub not in FAMILIES:
            raise SystemExit(f"everyone/<family> needs one of {', '.join(FAMILIES)}")
    elif not (ROOT / "people" / f"{who}.json").exists():
        raise SystemExit(f"no people/{who}.json: is {who!r} the right login?")
    for d in (until, answer_by):
        if d:
            dt.date.fromisoformat(d)
    opts = [x for x in ("standing" if standing else "", f"until {until}" if until else "",
                        "urgent" if urgent else "", f"answer by {answer_by}" if answer_by else "") if x]
    mid = ""

    def fn(msgs):
        nonlocal mid
        n = max([int(m["id"][2:]) for m in msgs] or [0]) + 1
        mid = f"M-{n:03d}"
        msgs.append({"id": mid, "date": today().isoformat(), "to": to, "status": "open",
                     "options_line": f"options: {', '.join(opts)}" if opts else "",
                     "body": text.strip("\n").split("\n"), "log": [], "bad": []})
    _edit(fn)
    return mid


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("list")
    s.add_argument("--all", action="store_true", help="closed and expired messages too")
    s = sub.add_parser("inbox")
    s.add_argument("--login", required=True)
    a_ = sub.add_parser("add")
    a_.add_argument("--to", required=True)
    a_.add_argument("--standing", action="store_true")
    a_.add_argument("--until", default="")
    a_.add_argument("--urgent", action="store_true")
    a_.add_argument("--answer-by", default="")
    a_.add_argument("text")
    a = ap.parse_args()
    if a.cmd == "add":
        mid = add(a.to, a.text, a.standing, a.until, a.urgent, a.answer_by)
        utf8_print(f"added {mid} to {PATH}; commit and push it to main")
        return 0
    msgs = load()
    if a.cmd == "inbox":
        mine = [m for m in msgs if m["status"] == "open" and not expired(m) and addressed_to_person(m, a.login)]
        if not mine:
            utf8_print(f"No open messages for {a.login}.")
        for m in mine:
            role = "FOR YOU (manager)" if for_manager(m, a.login) else "for their workers"
            if m["sub"].lower() == "person":
                role = "FOR THE PERSON: ask them, then `session.py reply --person`"
            t = live_take(m)
            state = f"taken by {t.group('who')}/{t.group('worker')}" if t else ""
            flag = " OVERDUE" if overdue(m) else ""
            utf8_print(f"{describe(m)} · {role}{' · ' + state if state else ''}{flag}")
            for line in show_lines(m, "  "):
                utf8_print(line)
        return 0
    for m in msgs:
        if not a.all and (m["status"] != "open" or expired(m)):
            continue
        t = live_take(m)
        extra = [f"taken by {t.group('who')}/{t.group('worker')}" if t else "", f"{len(replies(m))} repl(ies)",
                 "expired" if expired(m) else "", "OVERDUE" if overdue(m) else "", m["status"]]
        utf8_print(f"{describe(m)} · " + " · ".join(x for x in extra if x))
        for line in show_lines(m, "  "):
            utf8_print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
