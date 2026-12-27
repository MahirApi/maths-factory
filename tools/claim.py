"""Claim or release a problem so parallel sessions don't collide.

Usage:
  python tools/claim.py <problem-id> --by "<model> | <thread title or id>"
  python tools/claim.py <problem-id> --release
  python tools/claim.py <problem-id> --by "..." --force    (take over a live claim; only if the user says so)

Workers don't use this: `tools/session.py start` claims through a pull request that the merge
gate decides (docs/collaboration.md). A claim only counts once it is merged into main.
Claims older than 24 hours are stale and may be taken over.
"""

from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CLAIM_TTL_HOURS, load_problem, now_iso, parse_iso, utf8_print  # noqa: E402


def claim_is_live(claimed_at: str) -> bool:
    t = parse_iso(claimed_at)
    if not t:
        return False
    return dt.datetime.now(dt.timezone.utc) - t < dt.timedelta(hours=CLAIM_TTL_HOURS)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("problem")
    ap.add_argument("--by")
    ap.add_argument("--release", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    p = load_problem(args.problem)
    if args.release:
        p.meta["claimed_by"] = ""
        p.meta["claimed_at"] = ""
        p.save()
        utf8_print(f"Released {p.id}")
        return 0
    if not args.by:
        ap.error("--by is required when claiming")
    holder = p.get("claimed_by")
    if holder and holder != args.by and claim_is_live(p.get("claimed_at")) and not args.force:
        utf8_print(f"{p.id} is claimed by `{holder}` since {p.get('claimed_at')}. Pick another problem.")
        return 2
    p.meta["claimed_by"] = args.by
    p.meta["claimed_at"] = now_iso()
    p.save()
    utf8_print(f"Claimed {p.id} for `{args.by}`. Now commit and push problem.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
