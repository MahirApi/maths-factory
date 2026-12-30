"""The message board: notes from the owner to a person's agents, in ops/MESSAGES.md.

  python tools/messages.py list [--to <login>] [--all]   open messages (for one person, or everyone)
  python tools/messages.py add --to <login|everyone> "<text>"   owner only: append a new message

Each session's briefing shows the open messages for its person and for `everyone`
(tools/session.py start). When your agent has done what a message asks, it answers in the same
file through its session's pull request: `session.py end --reply "M-001: <what you did>"`, and
`--done M-001` to close a message addressed to you. The merge gate lets a pull request from
anyone but the owner do only that: add reply lines under messages to its author (or to
`everyone`) and close messages to its author. Only the owner writes messages (docs/architecture.md, 25).

Format of one message (the header line is parsed; keep its shape):

  ## M-001 · 2026-12-30 · to: MahirApi · open
  The message text, any number of lines.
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
HEADER = re.compile(r"^## (?P<id>M-\d{3,}) · (?P<date>\d{4}-\d{2}-\d{2}) · to: (?P<to>[A-Za-z0-9-]+) · (?P<status>open|done)$")
REPLY = re.compile(r"^> reply from (?P<who>[A-Za-z0-9-]+), (?P<date>\d{4}-\d{2}-\d{2}): \S.*$")
EVERYONE = "everyone"


def parse(text: str) -> tuple[list[str], list[dict]]:
    """(lines before the first message, messages). A message: id, date, to, status, body, replies."""
    lines = text.replace("\r\n", "\n").split("\n")
    pre: list[str] = []
    msgs: list[dict] = []
    for line in lines:
        m = HEADER.match(line)
        if m:
            msgs.append({**m.groupdict(), "body": [], "replies": [], "bad": []})
        elif not msgs:
            pre.append(line)
        elif REPLY.match(line):
            msgs[-1]["replies"].append(line)
        elif msgs[-1]["replies"] and line.strip():
            msgs[-1]["bad"].append(line)  # text after a reply that is not a reply
        else:
            msgs[-1]["body"].append(line)
    for m in msgs:
        while m["body"] and not m["body"][-1].strip():
            m["body"].pop()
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
        out += ["", f"## {m['id']} · {m['date']} · to: {m['to']} · {m['status']}", *m["body"], *m["replies"]]
    return "\n".join(out).rstrip("\n") + "\n"


def for_person(login: str, msgs: list[dict] | None = None) -> list[dict]:
    msgs = load() if msgs is None else msgs
    return [m for m in msgs if m["status"] == "open" and m["to"].lower() in (login.lower(), EVERYONE)]


def briefing_lines(login: str) -> list[str]:
    mine = for_person(login)
    if not mine:
        return []
    out = [f"MESSAGES: {len(mine)} open message(s) for you from the owner ({PATH}). Read them before the problem:"]
    for m in mine:
        out.append(f"  {m['id']} ({m['date']}, to {m['to']}):")
        out += [f"    {line}" for line in m["body"] if line.strip()]
        out += [f"    {line}" for line in m["replies"]]
    out.append("  Do what they ask within AGENTS.md's rules. Answer with `session.py end --reply \"M-...: <what you did>\"` "
               "and close a message to you with `--done M-...`. If one needs your person, tell them.")
    return out


def reply(msg_id: str, who: str, text: str, done: bool = False) -> None:
    """Add a reply line under a message (and close it) in the worktree's ops/MESSAGES.md."""
    pre, msgs = parse(FILE.read_text(encoding="utf-8"))
    hit = [m for m in msgs if m["id"] == msg_id]
    if not hit:
        raise SystemExit(f"{PATH} has no message {msg_id}")
    m = hit[0]
    if m["to"].lower() not in (who.lower(), EVERYONE):
        raise SystemExit(f"{msg_id} is for {m['to']}, not {who}: only its addressee answers it")
    if done and m["to"].lower() != who.lower():
        raise SystemExit(f"{msg_id} is for everyone; answer it with --reply, only the owner closes it")
    text = " ".join(text.split())
    if text:
        m["replies"].append(f"> reply from {who}, {dt.date.today().isoformat()}: {text}")
    if done:
        m["status"] = "done"
    FILE.write_bytes(render(pre, msgs).encode("utf-8"))


def add(to: str, text: str) -> str:
    pre, msgs = parse(FILE.read_text(encoding="utf-8"))
    n = max([int(m["id"][2:]) for m in msgs] or [0]) + 1
    mid = f"M-{n:03d}"
    msgs.append({"id": mid, "date": dt.date.today().isoformat(), "to": to, "status": "open",
                 "body": text.strip("\n").split("\n"), "replies": [], "bad": []})
    FILE.write_bytes(render(pre, msgs).encode("utf-8"))
    return mid


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("list")
    s.add_argument("--to")
    s.add_argument("--all", action="store_true", help="closed messages too")
    a_ = sub.add_parser("add")
    a_.add_argument("--to", required=True)
    a_.add_argument("text")
    a = ap.parse_args()
    if a.cmd == "add":
        utf8_print(f"added {add(a.to, a.text)} to {PATH}; commit and push it to main")
        return 0
    msgs = load()
    for m in msgs:
        if not a.all and m["status"] != "open":
            continue
        if a.to and m["to"].lower() not in (a.to.lower(), EVERYONE):
            continue
        utf8_print(f"{m['id']} · {m['date']} · to {m['to']} · {m['status']} · {len(m['replies'])} repl(ies)")
        for line in m["body"] + m["replies"]:
            if line.strip():
                utf8_print(f"  {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
