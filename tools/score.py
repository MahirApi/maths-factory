"""Set or update a problem's scores (see docs/problem-selection.md).

  python tools/score.py <id> --obscurity 3 --small 2 --speed 1 [--penalty 1] --why "screening found ..."

priority = obscurity + small + speed - penalty. The reason is added to the status history.
Screening sessions should re-score what they learned (e.g. speed drops if the first
computer search finds nothing quickly; penalty rises if it reduces to a famous problem).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_problem, today, utf8_print  # noqa: E402
from new_problem import score_meta  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("problem")
    ap.add_argument("--obscurity", type=int, required=True)
    ap.add_argument("--small", type=int, required=True)
    ap.add_argument("--speed", type=int, required=True)
    ap.add_argument("--penalty", type=int, default=0)
    ap.add_argument("--why", required=True)
    a = ap.parse_args()
    p = load_problem(a.problem)
    old = p.get("priority")
    p.meta.update(score_meta(a))
    p.body = p.body.rstrip("\n") + f"\n- {today()}: re-scored, priority {old} -> {p.meta['priority']}: {a.why}\n"
    p.save()
    utf8_print(f"{p.id}: priority {old} -> {p.meta['priority']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
