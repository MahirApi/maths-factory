"""Run the bookkeeping of a research session with one command per step.

Nobody pushes to main: claims and work go in as pull requests that the merge gate decides
(docs/collaboration.md). Settings (your GitHub login, remotes) come from .factory/me.json.

  python tools/session.py start --model "<model id>" --worker "<worker name>" [--problem <id>] [--type <type>] [--only review]
      Picks the next piece of work (unless --problem/--type given), claims it through a claim pull
      request (waits until the gate merges it), and prints the briefing: what to do, blind or
      informed, which files you may read.
  python tools/session.py peek --model "<model id>" [--only review]
      Print what `start` would pick, without claiming (exit 3 if there is no work you may take or
      it isn't the --only type; exit 6 if the owner has paused you).
  python tools/session.py sync -m "<what happened>"
      Commit everything and push your session branch (a backup; nothing is merged).
  python tools/session.py end --outcome <outcome> --status <new status> --rounds <n> --summary "<one line>" [--freshness-ok "<why>"]
          [--reply "M-001: <answer>"] [--done M-001]
      Log the attempt, update problem.md, release the claim, and open the session's pull request;
      waits for the gate. If the gate rejects it, the reasons are printed: fix them and run
      `session.py resubmit`. --reply answers a message from the owner (ops/MESSAGES.md), --done
      closes one addressed to you; both may be repeated.
  python tools/session.py reply --model "<model id>" "M-001: <answer>" [--done M-001] [--person]
      Answer (or close) a message from the owner outside a session, through its own small pull
      request. Use it when a message asks a question. --person records your person's own answer
      (needed to close a message to <login>/person).
  python tools/session.py resubmit
      Commit, rebase onto main, push again and wait for the gate (after a rejection or a timeout).
  python tools/session.py abort
      Close the session's pull request, release the claim (through a claim pull request) and
      forget the session.

Session types: review (check another family's draft statement), screen (untried problem,
3 rounds), deep (promising problem, 10 rounds), scout (find and add new problems).
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import claim_is_live  # noqa: E402
from common import (  # noqa: E402
    ROOT, STATUSES, all_problems, family, lean_name, load_problem, now_iso, parse_iso, today, utf8_print,
)
import controls  # noqa: E402
import messages as board  # noqa: E402
from prflow import close_pr, fetch_main, me, open_pr, people, push_branch, wait_pr  # noqa: E402

STATE = ROOT / ".session.json"
ATTEMPTS = ROOT / "attempts" / "attempts.csv"
ATTEMPT_FIELDS = ["date", "model", "family", "thread", "problem", "session_type", "mode", "rounds",
                  "outcome", "status_before", "status_after", "summary", "person"]
OUTCOMES = {"solved", "disproved", "partial", "no-progress", "already-solved", "statement-drafted",
            "statement-locked", "statement-rejected", "scouted", "tooling-problem"}
BUDGET = {"review": 1, "screen": 3, "deep": 10, "scout": 6}
MIN_OPEN_QUEUE = 8  # scout when fewer unclaimed open problems than this are waiting
CLAIM_WAIT_S = 600  # a claim pull request merges in about a minute
END_WAIT_S = 2700  # a new result is Lean-checked by the gate first (downloads Mathlib)
REVIEW_FALLBACK = dt.timedelta(days=2)  # after this, anyone of another family may check a draft


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    res = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                         encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    if check and res.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed:\n{res.stdout}\n{res.stderr}")
    return res


def attempts() -> list[dict]:
    if not ATTEMPTS.exists():
        return []
    with ATTEMPTS.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def tried_by_family(problem_id: str, fam: str) -> bool:
    return any(r.get("problem") == problem_id and r.get("family") == fam
               and r.get("session_type") in ("screen", "deep") for r in attempts())


def review_queue(fam: str, free_ps: list | None = None, login: str = "") -> list:
    """Unclaimed draft statements by another family that this family may check.

    With `login`: the author's own other-family agent checks by default. Someone else's draft
    is offered only when its author runs no agent of this family, or after REVIEW_FALLBACK.
    """
    if free_ps is None:
        free_ps = [p for p in all_problems() if p.get("kind") == "open"
                   and (not p.get("claimed_by") or not claim_is_live(p.get("claimed_at")))]
    drafts = [p for p in free_ps if p.get("statement") == "draft" and p.get("statement_author")
              and family(p.get("statement_author")) != fam
              and p.get("status") not in ("already-solved", "solved", "disproved", "too-hard")]
    if not login:
        return drafts
    registry = people()
    me = registry.get(login, {})
    if not (me.get("owner") is True or me.get("trusted") is True):
        return []  # only trusted people's agents lock statements (docs/collaboration.md)

    def mine_to_check(p) -> bool:
        author = p.get("statement_author_person")
        if not author or author == login:
            return True
        if fam not in registry.get(author, {}).get("families", []):
            return True
        updated = parse_iso(p.get("updated") + "T00:00:00Z") if p.get("updated") else None
        return bool(updated) and dt.datetime.now(dt.timezone.utc) - updated > REVIEW_FALLBACK

    own = [p for p in drafts if p.get("statement_author_person") == login]
    return own + [p for p in drafts if p not in own and mine_to_check(p)]


def pick(model: str, login: str) -> tuple[str, str]:
    """Return (problem_id or '', session type) following AGENTS.md *Choosing work*.

    The owner's controls (tools/controls.py) apply: a problem assigned to this person comes
    first, problems assigned to others and sources not allowed are skipped, and only allowed
    session types are picked. ('', '') means no work this person may take.
    """
    fam = family(model)
    person = people().get(login, {})
    if controls.paused(person):
        return "", ""
    ps = [p for p in all_problems() if p.get("kind") == "open" and controls.source_allowed(person, p.id)
          and controls.assignee(p.meta).lower() in ("", login.lower())]
    ok = lambda typ: controls.type_allowed(person, typ)  # noqa: E731

    def free(p) -> bool:
        return not p.get("claimed_by") or not claim_is_live(p.get("claimed_at"))

    def prio(p) -> int:
        try:
            return int(p.get("priority") or 0)
        except ValueError:
            return 0

    free_ps = [p for p in ps if free(p)]
    for p in sorted((p for p in free_ps if controls.assignee(p.meta)), key=prio, reverse=True):
        typ = controls.claim_type(p.meta, model)
        if typ == "review" and not review_queue(fam, [p], login):
            continue  # not this person's to review (untrusted, or their own family's draft)
        if p.get("status") in ("untried", "promising", "stuck") and ok(typ):
            return p.id, typ
    reviews = review_queue(fam, free_ps, login) if ok("review") else []
    if reviews:
        own = [p for p in reviews if p.get("statement_author_person") == login]
        return max(own or reviews, key=prio).id, "review"
    # A draft written by this family waits for another family's check: this family can't move it.
    promising = [p for p in free_ps if p.get("status") == "promising"
                 and not (p.get("statement") == "draft" and p.get("statement_author")
                          and family(p.get("statement_author")) == fam)]
    if promising and ok("deep"):
        return max(promising, key=prio).id, "deep"
    untried = [p for p in free_ps if p.get("status") == "untried"]
    if len(untried) < MIN_OPEN_QUEUE and ok("scout"):
        return "", "scout"
    fresh = [p for p in untried if not tried_by_family(p.id, fam)]
    if fresh and ok("screen"):
        return max(fresh, key=prio).id, "screen"
    stuck = [p for p in free_ps if p.get("status") == "stuck" and not tried_by_family(p.id, fam)]
    if stuck and ok("screen"):
        return max(stuck, key=prio).id, "screen"
    return ("", "scout") if ok("scout") else ("", "")


def commit(message: str, st: dict) -> None:
    git("add", "-A")
    if git("diff", "--cached", "--quiet", check=False).returncode != 0:
        git("commit", "-q", "-m", message, "-m", f"Model: {st['model']}\nPerson: {st['person']}")


def to_main(cfg: dict, branch: str) -> None:
    """Point the worktree at a fresh copy of main on the given local branch."""
    base = fetch_main(cfg)
    git("checkout", "-q", "-B", branch, base)


def load_state() -> dict:
    if not STATE.exists():
        raise SystemExit("No active session. Run `python tools/session.py start ...` first.")
    return json.loads(STATE.read_text(encoding="utf-8"))


def save_state(st: dict) -> None:
    STATE.write_text(json.dumps(st, indent=1), encoding="utf-8")


def briefing(st: dict) -> str:
    pid, fam, mode, typ = st["problem"], st["family"], st["mode"], st["type"]
    out = [f"SESSION: {typ} | {st['person']} / model {st['model']} (family {fam}) | budget {BUDGET[typ]} rounds"]
    out += board.briefing_lines(st["person"], st["worker"], st["family"], st.get("took"))
    if typ == "scout":
        out += ["Find new least-known problems: follow docs/problem-selection.md (scoring, sources, quick probe).",
                "Add each good one with tools/new_problem.py, with scores. Probe each candidate before adding it.",
                "Finish with: python tools/session.py end --outcome scouted --status untried --rounds <n> --summary \"...\""]
        return "\n".join(out)
    p = load_problem(pid)
    ln = lean_name(pid)
    out += [f"PROBLEM: {pid} | status {p.get('status')} | statement {p.get('statement')} | priority {p.get('priority')}",
            f"MODE: {mode}"]
    if typ == "review":
        author = f"{p.get('statement_author')} ({p.get('statement_author_person') or 'unknown person'})"
        out += [f"Check the draft statement by {author} (AGENTS.md, *Reviewing a draft*). Do not research the problem.",
                f"Read: problems/{pid}/problem.md, problems/{pid}/upstream.lean (if present), MathsFactory/{ln}/Statement.lean, the source page.",
                f"If it is right: python tools/lock_statement.py {pid} --reviewer \"{st['model']}\""]
        return "\n".join(out)
    if mode == "blind":
        out += ["BLIND attempt: your family has not tried this problem yet. You may read ONLY:",
                f"  problems/{pid}/problem.md, problems/{pid}/upstream.lean, problems/{pid}/notes/{fam}.md,",
                f"  MathsFactory/{ln}/Statement.lean, files you create, the web (but not this repo on GitHub).",
                "  Do NOT open other families' notes, experiments, Lean helper files or session reports for this problem."]
    else:
        out += ["INFORMED attempt: you may read everything, including other families' notes and work.",
                "  Read another person's experiment scripts before running them (AGENTS.md)."]
    out += fresh_briefing(pid)
    out += [f"Write notes to: problems/{pid}/notes/{fam}.md (create it if missing)",
            f"Experiments in: experiments/{pid}/{fam}/",
            f"Lean helper files: MathsFactory/{ln}/{fam.capitalize()}*.lean. The final proof goes in MathsFactory/{ln}/Proof.lean",
            "After each round: python tools/session.py sync -m \"[<id>] round <n>: <what happened>\""]
    return "\n".join(out)


def fresh_briefing(pid: str) -> list[str]:
    """What GitHub has on this problem, shown before any work starts (research loop step 1)."""
    from freshness import Unavailable, a_number, search
    if not a_number(pid):
        return ["FRESHNESS: no automated search for this source; do the checks in docs/problem-selection.md first."]
    try:
        hits = search(pid)
    except Unavailable as e:
        return [f"FRESHNESS: the GitHub search could not run ({e}). Run `python tools/freshness.py {pid}` "
                "before any work; `end` needs it for a result."]
    if not hits:
        return ["FRESHNESS: GitHub code search found nothing outside the factory. Still check the source page "
                "and its history (research loop step 1)."]
    return ([f"FRESHNESS: GitHub has {len(hits)} file(s) on this problem outside the factory. Read them FIRST: "
             "if one settles the claim, end as already-solved and stop."]
            + [f"  {h['url']}" for h in hits])


def stamp() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S")


def submit(cfg: dict, branch: str, title: str, body: str, wait_s: int) -> tuple[int, str, str]:
    push_branch(cfg, branch)
    number = open_pr(cfg, branch, title, body)
    verdict, why = wait_pr(cfg, number, wait_s)
    return number, verdict, why


def cmd_start(a) -> int:
    if STATE.exists():
        st = json.loads(STATE.read_text(encoding="utf-8"))
        utf8_print(f"A session is already active ({st['problem'] or 'scout'}). Continue it, run `session.py resubmit` "
                   f"if its pull request is waiting, or run `session.py abort`.")
        utf8_print(briefing(st))
        return 1
    if git("status", "--porcelain").stdout.strip():
        raise SystemExit("This worktree has uncommitted changes. Commit them to a session or remove them first.")
    cfg = me()
    worker = a.worker or a.thread or "worker"
    base_branch = f"w/{cfg['login']}/{worker}/{stamp()}"
    to_main(cfg, base_branch + "/work")
    fam = family(a.model)
    person = people().get(cfg["login"], {})
    if controls.paused(person):
        utf8_print(f"PAUSED by the owner: {controls.paused(person)}\nNothing was claimed. Don't start work; "
                   "end now and report `FACTORY: continue` (the runner waits and tries again later).")
        utf8_print("\n".join(board.briefing_lines(cfg["login"], worker, fam)))
        return 6
    pid, typ = (a.problem, a.type or "screen") if a.problem else pick(a.model, cfg["login"])
    if a.type and not a.problem:
        typ = a.type
    if not typ:
        utf8_print("NO WORK you may take now (the owner's limits on your sessions: tools/controls.py show). "
                   "Nothing was claimed. End now and report `FACTORY: continue`.")
        return 3
    why = controls.why_not(person, cfg["login"], typ, pid, load_problem(pid).meta if pid else None)
    if why:
        raise SystemExit(f"Not allowed: {why}. Nothing was claimed.")
    if a.only and not a.problem and typ != a.only:
        utf8_print(f"NO {a.only.upper()} WORK: nothing of this type is waiting for your model family. "
                   f"Nothing was claimed. End now and report `FACTORY: continue`.")
        return 3
    if a.type:
        typ = a.type
    mode = ""
    st = {"problem": pid, "type": typ, "mode": "", "model": a.model, "family": fam, "thread": worker,
          "worker": worker, "person": cfg["login"], "branch": base_branch + "/work", "started": now_iso(),
          "status_before": "", "claim_pr": 0, "end_pr": 0, "took": [], "urgent_seen": []}
    st["took"] = take_messages(cfg, base_branch, st)
    st["urgent_seen"] = [m["id"] for m in board.open_for_worker(cfg["login"], worker, fam) if m["options"]["urgent"]]
    if pid:
        p = load_problem(pid)
        holder = p.get("claimed_by")
        if holder and claim_is_live(p.get("claimed_at")) and not holder.startswith(f"{cfg['login']} | {a.model}"):
            raise SystemExit(f"{pid} is claimed by {holder}. Choose another problem.")
        mode = "review" if typ == "review" else ("informed" if tried_by_family(pid, fam) else "blind")
        st.update(mode=mode, status_before=p.get("status"))
        p.meta["claimed_by"] = f"{cfg['login']} | {a.model} | {worker}"
        p.meta["claimed_at"] = now_iso()
        p.save()
        claim_branch = base_branch + "/claim"
        git("checkout", "-q", "-B", claim_branch)
        commit(f"[{pid}] claim ({typ}, {mode})", st)
        number, verdict, why = submit(cfg, claim_branch, f"[{pid}] claim ({typ})",
                                      f"Claim by {cfg['login']} / {a.model} ({worker}).", CLAIM_WAIT_S)
        if verdict != "merged":
            if verdict == "open":
                close_pr(cfg, number, "Claim timed out; withdrawn.")
            to_main(cfg, st["branch"])
            utf8_print(f"CLAIM FAILED for {pid} (pull request #{number}: {verdict}). {why}\n"
                       f"Nothing was claimed. Run `session.py start` again to pick other work.")
            return 4
        st["claim_pr"] = number
        to_main(cfg, st["branch"])
        utf8_print(f"Claimed {pid} (pull request #{number} merged).")
    save_state(st)
    utf8_print(briefing(st))
    return 0


def take_messages(cfg: dict, base_branch: str, st: dict) -> list[str]:
    """Take the one-off messages for this worker that nobody holds, through one small pull request."""
    ids = board.to_take(cfg["login"], st["worker"], st["family"])
    if not ids:
        return []
    branch = base_branch + "/take"
    git("checkout", "-q", "-B", branch)
    for mid in ids:
        board.take(mid, cfg["login"], st["worker"])
    commit(f"[messages] {', '.join(ids)}: taken by {cfg['login']}/{st['worker']}", st)
    number, verdict, why = submit(cfg, branch, f"[messages] take {', '.join(ids)} ({cfg['login']}/{st['worker']})",
                                  "Taking one-off messages from the owner's board (ops/MESSAGES.md).", CLAIM_WAIT_S)
    if verdict == "open":
        close_pr(cfg, number, "Take timed out; withdrawn.")
    to_main(cfg, st["branch"])
    if verdict != "merged":
        utf8_print(f"Could not take {', '.join(ids)} (pull request #{number}: {verdict}); another worker may have. {why}")
        return []
    utf8_print(f"Took {', '.join(ids)} (pull request #{number} merged).")
    return ids


def cmd_peek(a) -> int:
    """What `start` would pick now, without claiming anything (the runner uses it to save tokens)."""
    login = me()["login"]
    reason = controls.paused(people().get(login, {}))
    if reason:
        utf8_print(json.dumps({"problem": "", "type": "", "paused": reason}))
        return 6
    pid, typ = pick(a.model, login)
    utf8_print(json.dumps({"problem": pid, "type": typ}))
    return 3 if not typ or (a.only and typ != a.only) else 0


def cmd_sync(a) -> int:
    st = load_state()
    cfg = me()
    commit(a.m, st)
    push_branch(cfg, st["branch"])
    utf8_print(f"Saved to your branch {st['branch']} (not merged until the session ends).")
    try:  # urgent messages posted since the session started
        base = fetch_main(cfg)
        text = git("show", f"{base}:{board.PATH}", check=False).stdout
    except (SystemExit, Exception):  # noqa: BLE001  (offline: the next sync tries again)
        text = ""
    if text:
        lines, ids = board.urgent_lines(text, st["person"], st["worker"], st["family"], st.get("urgent_seen", []))
        if ids:
            utf8_print("\n".join(lines))
            st["urgent_seen"] = st.get("urgent_seen", []) + ids
            save_state(st)
    return 0


def cmd_end(a) -> int:
    st = load_state()
    if st.get("end_pr"):
        raise SystemExit(f"This session already ended (pull request #{st['end_pr']}). Use `session.py resubmit`.")
    if a.outcome not in OUTCOMES:
        raise SystemExit(f"--outcome must be one of {sorted(OUTCOMES)}")
    if a.status not in STATUSES:
        raise SystemExit(f"--status must be one of {sorted(STATUSES)}")
    pid = st["problem"]
    fresh_line = ""
    if a.status in ("solved", "disproved"):
        from check import check_problem
        if not check_problem(load_problem(pid)):
            raise SystemExit("tools/check.py does not pass: the status cannot be solved/disproved.")
        if st["status_before"] not in ("solved", "disproved"):
            from gate import RESULT_SECTIONS
            page = ROOT / "results" / f"{pid}.md"
            lines = {line.rstrip() for line in page.read_text(encoding="utf-8").splitlines()} if page.exists() else set()
            missing = [s for s in RESULT_SECTIONS if s not in lines]
            if missing:
                raise SystemExit(f"Write the result's page results/{pid}.md first (AGENTS.md step 6); the merge gate "
                                 f"rejects a new result without it. Missing: {'; '.join(missing)}. Then run `end` again.")
            fresh_line = freshness_line(pid, a.freshness_ok)
    if pid:
        p = load_problem(pid)
        p.meta["status"] = a.status
        p.meta["claimed_by"] = ""
        p.meta["claimed_at"] = ""
        if a.status in ("solved", "disproved") and st["status_before"] not in ("solved", "disproved"):
            p.meta["verified_at"] = now_iso()
            p.meta["solver"] = st["model"]
            p.meta["solver_person"] = st["person"]
        if a.outcome == "statement-rejected" and p.get("statement") == "draft":
            # Out of the review queue until the author's family fixes the draft (AGENTS.md).
            p.meta["statement"] = "rejected"
            p.meta["statement_rejected_by"] = f"{st['person']} | {st['model']}"
        p.body = p.body.rstrip("\n") + (f"\n- {today()}: {st['type']} ({st['mode']}) by {st['person']} / {st['model']}: "
                                        f"{a.outcome}, status `{st['status_before']}` -> `{a.status}`. {a.summary}\n")
        if fresh_line:
            p.body = p.body.rstrip("\n") + f"\n- {today()}: {fresh_line}\n"
        p.save()
    # Drafts this model wrote in the session (the session's problem, or new problems a scout added).
    for q in all_problems():
        if q.get("statement") == "draft" and q.get("statement_author") == st["model"] and not q.get("statement_author_person"):
            q.meta["statement_author_person"] = st["person"]
            q.save()
    new_file = not ATTEMPTS.exists()
    ATTEMPTS.parent.mkdir(exist_ok=True)
    with ATTEMPTS.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ATTEMPT_FIELDS, lineterminator="\n")
        if new_file:
            w.writeheader()
        w.writerow({"date": today(), "model": st["model"], "family": st["family"], "thread": st["worker"],
                    "problem": pid or "(scout)", "session_type": st["type"], "mode": st["mode"],
                    "rounds": a.rounds, "outcome": a.outcome, "status_before": st["status_before"],
                    "status_after": a.status if pid else "", "summary": a.summary.replace("\n", " "),
                    "person": st["person"]})
    apply_replies(st["person"], a.reply or [], a.done or [])
    commit(f"[{pid or 'scout'}] end {st['type']}: {a.outcome}", st)
    st["end_title"] = f"[{pid or 'scout'}] {st['type']}: {a.outcome} ({st['person']} / {st['model']})"
    st["end_body"] = a.summary
    save_state(st)
    return finish(st)


def apply_replies(person: str, replies: list[str], done: list[str], person_answer: bool = False) -> None:
    """Write --reply answers and --done closes into ops/MESSAGES.md (the gate checks they are yours)."""
    closed = set(done)
    for r in replies:
        msg_id, sep, text = r.partition(":")
        if not sep or not text.strip():
            raise SystemExit(f'--reply needs the form "M-001: <answer>", not {r!r}')
        msg_id = msg_id.strip()
        board.reply(msg_id, person, text.strip(), done=msg_id in closed, person=person_answer)
        closed.discard(msg_id)
    for msg_id in closed:
        board.reply(msg_id.strip(), person, "", done=True)


def cmd_reply(a) -> int:
    if STATE.exists():
        raise SystemExit("A session is active: answer with `session.py end --reply ...` when it ends.")
    if git("status", "--porcelain").stdout.strip():
        raise SystemExit("This worktree has uncommitted changes. Commit them to a session or remove them first.")
    if not a.text and not a.done:
        raise SystemExit('Give an answer, "M-001: <answer>", or --done M-001.')
    cfg = me()
    st = {"model": a.model, "person": cfg["login"]}
    branch = f"w/{cfg['login']}/reply/{stamp()}"
    back = git("symbolic-ref", "-q", "--short", "HEAD", check=False).stdout.strip()  # e.g. main
    to_main(cfg, branch)
    apply_replies(cfg["login"], a.text, a.done or [], person_answer=a.person)
    ids = sorted({r.partition(":")[0].strip() for r in a.text} | set(a.done or []))
    commit(f"[messages] {', '.join(ids)}: reply from {cfg['login']}", st)
    number, verdict, why = submit(cfg, branch, f"[messages] reply to {', '.join(ids)} ({cfg['login']} / {a.model})",
                                  "Answer to the owner's message board (ops/MESSAGES.md).", CLAIM_WAIT_S)
    if back and not back.startswith("w/"):
        git("checkout", "-q", back)
    else:
        git("checkout", "-q", "--detach")
    utf8_print(f"Reply pull request #{number}: {verdict}." + (f"\n{why}" if verdict == "rejected" else ""))
    return 0 if verdict == "merged" else 2


def freshness_line(pid: str, reviewed: str | None) -> str:
    """Run the GitHub freshness search for a new result; refuse while its hits are unreviewed."""
    from freshness import Unavailable, search, summary
    try:
        hits = search(pid)
    except Unavailable as e:
        raise SystemExit(f"The freshness check (tools/freshness.py) could not run: {e}")
    if hits and not (reviewed or "").strip():
        listing = "\n".join(f"  {h['url']}" for h in hits)
        raise SystemExit(
            f"GitHub has {len(hits)} file(s) that mention {pid} outside the factory:\n{listing}\n"
            "Open and read each one (AGENTS.md, research loop step 1). If any of them proves or refutes this claim, "
            "this is not a new result: end with `--outcome already-solved --status already-solved`, and cite it in "
            "your notes and the summary. If none does, run `end` again with "
            "--freshness-ok \"<for each repo, one short reason it doesn't settle the claim>\".")
    return summary(pid, hits) + (f" {reviewed.strip()}" if hits else "")


def finish(st: dict) -> int:
    cfg = me()
    commit(f"[{st['problem'] or 'scout'}] fixes after review", st)
    base = fetch_main(cfg)
    if git("rebase", base, check=False).returncode != 0:
        git("rebase", "--abort", check=False)
        raise SystemExit("Your session conflicts with main. Resolve it on your branch (never discard others' work), "
                         "then run `session.py resubmit`. If unsure, stop and report.")
    number, verdict, why = submit(cfg, st["branch"], st["end_title"], st["end_body"], END_WAIT_S)
    st["end_pr"] = number
    if verdict == "merged":
        STATE.unlink()
        subprocess.run([sys.executable, str(ROOT / "tools" / "status.py"), "--quiet"], cwd=ROOT, check=False)
        utf8_print(f"Session recorded: pull request #{number} merged.")
        return 0
    save_state(st)
    if verdict == "rejected":
        utf8_print(f"The gate REJECTED pull request #{number}:\n{why}\nFix exactly these points with new commits, "
                   f"then run `python tools/session.py resubmit`. Never work around a rule.")
        return 2
    utf8_print(f"Pull request #{number} is still being checked. Run `python tools/session.py resubmit` later to wait again.")
    return 5


def cmd_resubmit(a) -> int:
    st = load_state()
    if not st.get("end_title"):
        raise SystemExit("This session has not ended yet: run `session.py end ...` first.")
    return finish(st)


def cmd_abort(a) -> int:
    if not STATE.exists():
        utf8_print("No active session.")
        return 0
    st = json.loads(STATE.read_text(encoding="utf-8"))
    cfg = me()
    if st.get("end_pr"):
        close_pr(cfg, st["end_pr"], "Session aborted.")
    pid = st["problem"]
    if pid and st.get("claim_pr"):
        branch = f"w/{cfg['login']}/{st['worker']}/{stamp()}/release"
        to_main(cfg, branch)
        p = load_problem(pid)
        if p.get("claimed_by", "").startswith(f"{cfg['login']} |"):
            p.meta["claimed_by"] = ""
            p.meta["claimed_at"] = ""
            p.save()
            commit(f"[{pid}] release claim (session aborted)", st)
            number, verdict, _ = submit(cfg, branch, f"[{pid}] release claim", "Session aborted.", CLAIM_WAIT_S)
            utf8_print(f"Claim release #{number}: {verdict}.")
    git("checkout", "-q", "--detach")
    STATE.unlink()
    utf8_print("Session aborted.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("start")
    s.add_argument("--model", required=True)
    s.add_argument("--worker", help="this worker's name, e.g. claude or codex")
    s.add_argument("--thread", help=argparse.SUPPRESS)  # older name for --worker
    s.add_argument("--problem")
    s.add_argument("--type", choices=list(BUDGET))
    s.add_argument("--only", choices=["review"], help="claim only this type of work; exit 3 if none waits")
    s.set_defaults(fn=cmd_start)
    k = sub.add_parser("peek")
    k.add_argument("--model", required=True)
    k.add_argument("--only", choices=["review"])
    k.set_defaults(fn=cmd_peek)
    y = sub.add_parser("sync")
    y.add_argument("-m", required=True)
    y.set_defaults(fn=cmd_sync)
    e = sub.add_parser("end")
    e.add_argument("--outcome", required=True)
    e.add_argument("--status", required=True)
    e.add_argument("--rounds", required=True)
    e.add_argument("--summary", required=True)
    e.add_argument("--freshness-ok", help="for a new result: why none of the GitHub hits tools/freshness.py "
                   "lists settles the claim (one short reason per repo)")
    e.add_argument("--reply", action="append", help='answer a message from the owner: "M-001: <answer>"')
    e.add_argument("--done", action="append", help="close a message addressed to you, e.g. M-001")
    e.set_defaults(fn=cmd_end)
    q = sub.add_parser("reply")
    q.add_argument("--model", required=True)
    q.add_argument("text", nargs="*", help='"M-001: <answer>" (one or more)')
    q.add_argument("--done", action="append", help="close a message addressed to you, e.g. M-001")
    q.add_argument("--person", action="store_true",
                   help="the answer is your person's own words (for messages to <login>/person)")
    q.set_defaults(fn=cmd_reply)
    r = sub.add_parser("resubmit")
    r.set_defaults(fn=cmd_resubmit)
    b = sub.add_parser("abort")
    b.set_defaults(fn=cmd_abort)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
