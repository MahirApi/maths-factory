"""List little-known OEIS conjectures as scouting candidates.

Searches OEIS (newest entries first) for comments/formulas containing conjectures, drops
entries already in this repo, and ranks the rest by how little attention they have had.
OEIS shows only the first 100 results of a search without signing in, so several
different searches are combined.

Usage:
  python tools/oeis_scout.py                 default searches, print the top 30
  python tools/oeis_scout.py --top 60 --save write pool/oeis-scout-<date>.csv too
  python tools/oeis_scout.py --query 'comment:"Conjecture" keyword:sign'

Be polite to OEIS: the tool waits 1.5 s between requests. Don't run it in a loop.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROBLEMS, ROOT, today, utf8_print  # noqa: E402

DEFAULT_QUERIES = [
    'comment:"Conjecture" -keyword:nice -keyword:core',
    'formula:"Conjecture" -keyword:nice -keyword:core',
    'comment:"conjectured" -keyword:nice -keyword:core',
    'comment:"It appears that" -keyword:nice -keyword:core',
    'formula:"Empirical" -keyword:nice -keyword:core',
]
HARD_HINTS = re.compile(r"\b(primes?|prime number|twin|infinitely many|Goldbach|Riemann|Collatz|"
                        r"transcendental|irrational|normal number|asymptotic|density)\b", re.I)
EASY_HINTS = re.compile(r"\b(a\(n\) ?=|recurrence|g\.f\.|generating function|for all n|for n ?>=|"
                        r"never|always|only|divisible|mod|congruent|equals|satisfies)\b", re.I)


def fetch(query: str, start: int = 0) -> list[dict]:
    url = "https://oeis.org/search?" + urllib.parse.urlencode(
        {"q": query, "fmt": "json", "sort": "created", "start": start})
    req = urllib.request.Request(url, headers={"User-Agent": "maths-factory-scout/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.loads(r.read().decode("utf-8") or "null")
    if isinstance(data, dict):
        data = data.get("results")
    return data or []


def conjecture_lines(entry: dict) -> list[str]:
    lines = []
    for field in ("comment", "formula"):
        for line in entry.get(field) or []:
            if re.search(r"onjecture|It appears|Empirical|appears to", line) and not re.search(
                    r"\b(proved|proven|Proof|Theorem|disproved|confirmed)\b", line):
                lines.append(line.strip())
    return lines


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", action="append")
    ap.add_argument("--pages", type=int, default=10, help="pages of 10 per query (max 10)")
    ap.add_argument("--top", type=int, default=30)
    ap.add_argument("--save", action="store_true")
    args = ap.parse_args()
    have = {p.name for p in PROBLEMS.iterdir()} if PROBLEMS.exists() else set()
    pool = ROOT / "pool" / "open-problems.csv"
    if pool.exists():
        with pool.open(encoding="utf-8") as f:
            have |= {r["suggested_id"] for r in csv.DictReader(f)}

    seen: dict[str, dict] = {}
    for q in args.query or DEFAULT_QUERIES:
        for page in range(min(args.pages, 10)):
            try:
                res = fetch(q, page * 10)
            except Exception as e:  # network trouble: keep what we have
                utf8_print(f"warning: {q!r} page {page}: {e}")
                break
            time.sleep(1.5)
            if not res:
                break
            for e in res:
                aid = f"A{int(e['number']):06d}"
                if aid in seen or f"oeis-{aid}" in have:
                    continue
                lines = conjecture_lines(e)
                # Decimal expansions of constants ("cons") are mostly deep analytic identities.
                if not lines or "cons" in e.get("keyword", "").split(","):
                    continue
                text = " ".join(lines)
                refs = int(e.get("references") or 0)
                kw = e.get("keyword", "")
                obscurity = 3 if refs <= 1 else 2 if refs <= 4 else 1 if refs <= 15 else 0
                if any(k in kw for k in ("nice", "core", "hard")):
                    obscurity = max(0, obscurity - 1)
                everything = " ".join((e.get("comment") or []) + (e.get("formula") or []))
                resolved = re.search(r"(conjecture[^.]{0,40}\b(is true|is false|holds|proved|disproved)|"
                                     r"\bproved\b|\bTheorem\b|counterexample)", everything, re.I)
                seen[aid] = {
                    "id": f"oeis-{aid}",
                    "maybe_resolved": "yes" if resolved else "",
                    "name": e.get("name", "")[:120],
                    "created": (e.get("created") or "")[:10],
                    "references": refs,
                    "keywords": kw,
                    "obscurity": obscurity,
                    "hard_hint": "yes" if HARD_HINTS.search(text) else "",
                    "easy_hint": "yes" if EASY_HINTS.search(text) else "",
                    "conjecture": text[:600],
                    "url": f"https://oeis.org/{aid}",
                }
    rows = sorted(seen.values(), key=lambda r: (-(r["obscurity"] + (r["easy_hint"] == "yes") - (r["hard_hint"] == "yes")),
                                                r["references"], r["created"]), reverse=False)
    for r in rows[: args.top]:
        flag = (("MAYBE-RESOLVED " if r["maybe_resolved"] else "") + ("HARD? " if r["hard_hint"] else "")
                + ("formula-like " if r["easy_hint"] else ""))
        utf8_print(f"{r['id']} refs={r['references']} created={r['created']} {flag}| {r['name']}\n    {r['conjecture'][:300]}")
    utf8_print(f"\n{len(rows)} candidates not yet in the repo or pool.")
    if args.save and rows:
        out = ROOT / "pool" / f"oeis-scout-{today()}.csv"
        with out.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        utf8_print(f"Saved {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
