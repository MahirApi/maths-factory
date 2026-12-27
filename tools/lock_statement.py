"""Lock a reviewed Statement.lean so it can never silently change.

Usage:
  python tools/lock_statement.py <problem-id> --reviewer "<model name>"

Rules (enforced):
  - Statement.lean must build.
  - statement_author and statement_author_person must be recorded, and the reviewer must be
    a different model family from the author (e.g. a Claude-written statement is reviewed by
    GPT/Codex). The reviewer's person (your GitHub login, from .factory/me.json) is recorded as
    statement_reviewer_person; the merge gate checks it matches who opens the pull request.
  - The reviewer must have actually compared Statement.lean with problems/<id>/upstream.lean
    (or the original source) and with the plain-English statement in problem.md.
After locking, commit problem.md together with Statement.lean.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import family, load_problem, sha256_normalized, utf8_print  # noqa: E402
from check import build  # noqa: E402
from prflow import me  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("problem")
    ap.add_argument("--reviewer", required=True, help="model (or person) who reviewed the statement")
    args = ap.parse_args()
    p = load_problem(args.problem)
    author = p.get("statement_author")
    if not author:
        raise SystemExit("statement_author is empty in problem.md; record who wrote Statement.lean first.")
    if not p.get("statement_author_person"):
        raise SystemExit("statement_author_person is empty in problem.md; the owner must record whose agent wrote it.")
    if family(author) == family(args.reviewer) and family(args.reviewer) != "human":
        raise SystemExit(f"Reviewer `{args.reviewer}` is the same model family as author `{author}`. "
                         "Ask the user to run the review in a thread with a different model.")
    if p.get("statement") == "locked":
        raise SystemExit("Already locked. Locked statements never change.")
    if not p.statement_file.exists():
        raise SystemExit(f"Missing {p.statement_file}")
    if not build(f"{p.module}.Statement"):
        return 1
    p.meta["statement"] = "locked"
    p.meta["statement_reviewer"] = args.reviewer
    p.meta["statement_reviewer_person"] = me()["login"]
    p.meta["statement_sha256"] = sha256_normalized(p.statement_file)
    p.save()
    utf8_print(f"Locked {p.id}: sha256 {p.meta['statement_sha256'][:16]}... reviewed by {me()['login']} / {args.reviewer}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
