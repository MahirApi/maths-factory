"""Owner's controls over what each person's agents may do (ops/CONTROLS.md says when to use which).

They live in files only the owner changes, and the merge gate enforces them, so they don't
depend on any agent following an instruction:

  people/<login>.json:
    "paused": "<reason>"            no new sessions or claims until the owner removes it
    "allowed_types": ["review"]     session types this person's agents may take
                                    (review, screen, deep, scout; missing = all)
    "allowed_sources": ["oeis"]     problem id prefixes they may claim or add (missing = all)
    "max_claims": 2                 live claims at once (at most the factory's limit, 4)
  problems/<id>/problem.md:
    assigned_to: <login>            only this person may claim it until assigned_until;
    assigned_until: <YYYY-MM-DD>    their agents take it before anything else

Owner commands (then commit and push to main):

  python tools/controls.py pause <login> "<reason>"     python tools/controls.py unpause <login>
  python tools/controls.py limit <login> [--types review,deep] [--sources oeis] [--max-claims 2] [--clear]
  python tools/controls.py assign <problem id> <login> [--days 3]     python tools/controls.py unassign <problem id>
  python tools/controls.py show [<login>]
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, family, load_problem, utf8_print  # noqa: E402

SESSION_TYPES = ("review", "screen", "deep", "scout")
MAX_LIVE_CLAIMS = 4  # the factory-wide cap; max_claims can only lower it
CONTROL_FIELDS = {"paused", "allowed_types", "allowed_sources", "max_claims"}
ASSIGN_FIELDS = {"assigned_to", "assigned_until"}


def today() -> dt.date:
    return dt.datetime.now(dt.timezone.utc).date()


def paused(p: dict | None) -> str:
    v = (p or {}).get("paused")
    return str(v) if v else ""


def type_allowed(p: dict | None, typ: str) -> bool:
    allowed = (p or {}).get("allowed_types")
    return not allowed or typ in allowed


def source_of(pid: str) -> str:
    return pid.split("-", 1)[0].lower()


def source_allowed(p: dict | None, pid: str) -> bool:
    allowed = (p or {}).get("allowed_sources")
    return not allowed or source_of(pid) in [s.lower() for s in allowed]


def claim_cap(p: dict | None) -> int:
    try:
        n = int((p or {}).get("max_claims", MAX_LIVE_CLAIMS))
    except (TypeError, ValueError):
        n = MAX_LIVE_CLAIMS
    return max(0, min(n, MAX_LIVE_CLAIMS))


def assignee(meta: dict) -> str:
    """The person a problem is assigned to now ('' if none or expired)."""
    who, until = (meta.get("assigned_to") or "").strip(), (meta.get("assigned_until") or "").strip()
    if not who:
        return ""
    try:
        if until and dt.date.fromisoformat(until) < today():
            return ""
    except ValueError:
        return ""
    return who


def claim_type(meta: dict, model: str) -> str:
    """The session type a claim on this problem amounts to (what session.py would run)."""
    author = meta.get("statement_author") or ""
    if meta.get("statement") == "draft" and author and family(author) != family(model):
        return "review"
    return "deep" if meta.get("status") == "promising" else "screen"


def why_not(person: dict | None, login: str, typ: str, pid: str = "", meta: dict | None = None) -> str:
    """'' if this person may take this work now, otherwise the reason (for start and the gate)."""
    if paused(person):
        return f"`{login}` is paused by the owner: {paused(person)}"
    if not type_allowed(person, typ):
        return f"`{login}` may take only {', '.join(person['allowed_types'])} sessions (set by the owner), not {typ}"
    if pid and not source_allowed(person, pid):
        return f"`{login}` may work only on {', '.join(person['allowed_sources'])} problems (set by the owner), not {pid}"
    if meta is not None:
        who = assignee(meta)
        if who and who.lower() != login.lower():
            return f"{pid} is assigned to `{who}` until {meta.get('assigned_until') or 'further notice'}"
    return ""


# ---- owner commands ----

def person_file(login: str) -> Path:
    f = ROOT / "people" / f"{login}.json"
    if not f.exists():
        raise SystemExit(f"no people/{login}.json")
    return f


def edit_person(login: str, fn) -> dict:
    f = person_file(login)
    d = json.loads(f.read_text(encoding="utf-8"))
    fn(d)
    f.write_bytes((json.dumps(d, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    return d


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("pause"); s.add_argument("login"); s.add_argument("reason")
    s = sub.add_parser("unpause"); s.add_argument("login")
    s = sub.add_parser("limit"); s.add_argument("login")
    s.add_argument("--types"); s.add_argument("--sources"); s.add_argument("--max-claims", type=int)
    s.add_argument("--clear", action="store_true", help="remove all limits")
    s = sub.add_parser("assign"); s.add_argument("problem"); s.add_argument("login"); s.add_argument("--days", type=int, default=3)
    s = sub.add_parser("unassign"); s.add_argument("problem")
    s = sub.add_parser("show"); s.add_argument("login", nargs="?")
    a = ap.parse_args()
    if a.cmd == "pause":
        edit_person(a.login, lambda d: d.__setitem__("paused", a.reason))
    elif a.cmd == "unpause":
        edit_person(a.login, lambda d: d.pop("paused", None))
    elif a.cmd == "limit":
        def fn(d):
            if a.clear:
                for k in ("allowed_types", "allowed_sources", "max_claims"):
                    d.pop(k, None)
            if a.types:
                types = [t.strip() for t in a.types.split(",") if t.strip()]
                bad = [t for t in types if t not in SESSION_TYPES]
                if bad:
                    raise SystemExit(f"unknown session type(s) {bad}; use {', '.join(SESSION_TYPES)}")
                d["allowed_types"] = types
            if a.sources:
                d["allowed_sources"] = [x.strip().lower() for x in a.sources.split(",") if x.strip()]
            if a.max_claims is not None:
                d["max_claims"] = max(0, min(a.max_claims, MAX_LIVE_CLAIMS))
        edit_person(a.login, fn)
    elif a.cmd in ("assign", "unassign"):
        p = load_problem(a.problem)
        if a.cmd == "assign":
            person_file(a.login)
            p.meta["assigned_to"] = a.login
            p.meta["assigned_until"] = (today() + dt.timedelta(days=a.days)).isoformat()
        else:
            p.meta["assigned_to"] = ""
            p.meta["assigned_until"] = ""
        p.save()
    if a.cmd != "show":
        utf8_print("Done. Commit and push it to main; the gate and session.py read it from there.")
    people = sorted((ROOT / "people").glob("*.json"))
    for f in people:
        d = json.loads(f.read_text(encoding="utf-8"))
        if getattr(a, "login", None) and d.get("login") != a.login and a.cmd in ("show",):
            continue
        set_ = {k: d[k] for k in CONTROL_FIELDS if k in d}
        if a.cmd == "show" or d.get("login") == getattr(a, "login", None):
            utf8_print(f"{d.get('login')}: {set_ or 'no limits'}")
    if a.cmd == "show":
        from common import all_problems
        for q in all_problems():
            if assignee(q.meta):
                utf8_print(f"{q.id}: assigned to {q.meta['assigned_to']} until {q.meta.get('assigned_until')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
