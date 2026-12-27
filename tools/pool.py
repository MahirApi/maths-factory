"""Build pool/open-problems.csv: every open problem in formal-conjectures, with Erdős metadata.

The pool is the reservoir that screening sessions import new problems from.

Usage:
  python tools/pool.py              rebuild the CSV from .cache (downloads sources if needed)
  python tools/pool.py --update     update sources first
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROBLEMS, ROOT, read_text, utf8_print, write_text  # noqa: E402
import sources  # noqa: E402

OPEN_THEOREM = re.compile(
    r"(?:/--((?:(?!-/).)*?)-/\s*)?@\[category research open[^\]]*\]\s*(?:theorem|lemma)\s+([^\s:({\[]+)", re.S)


def suggested_id(rel: str) -> str:
    folder, stem = rel.split("/")[0], Path(rel).stem
    if folder == "ErdosProblems" and stem.isdigit():
        return f"erdos-{stem}"
    if folder == "OEIS" and stem.isdigit():
        return f"oeis-A{int(stem):06d}"
    slug = re.sub(r"[^a-z0-9]+", "-", f"{folder}-{stem}".lower()).strip("-")
    return f"fc-{slug}"


def file_title(src: str) -> str:
    m = re.search(r"^# (.+)$", src, re.M)
    return m.group(1).strip() if m else ""


def open_theorems(src: str) -> list[tuple[str, str]]:
    return [(m.group(2), " ".join((m.group(1) or "").split())) for m in OPEN_THEOREM.finditer(src)]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--update", action="store_true")
    args = ap.parse_args()
    if args.update:
        sources.update()
    sources.ensure()
    erdos = sources.erdos_records()
    imported = {p.name for p in PROBLEMS.iterdir()} if PROBLEMS.exists() else set()
    rows = []
    base = sources.FC_DIR / "FormalConjectures"
    for f in sorted(base.rglob("*.lean")):
        src = read_text(f)
        if "research open" not in src:
            continue
        rel = f.relative_to(base).as_posix()
        pid = suggested_id(rel)
        e = erdos.get(int(Path(rel).stem)) if rel.startswith("ErdosProblems/") and Path(rel).stem.isdigit() else None
        for name, doc in open_theorems(src):
            rows.append({
                "suggested_id": pid,
                "upstream_file": rel,
                "theorem": name,
                "title": file_title(src)[:120],
                "doc": doc[:300],
                "erdos_status": e["status"] if e else "",
                "prize": e["prize"] if e else "",
                "forum_posts": e["forum_posts"] if e else "",
                "tags": ";".join(e["tags"]) if e else "",
                "imported": "yes" if pid in imported else "",
            })
    out = ROOT / "pool" / "open-problems.csv"
    out.parent.mkdir(exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    write_text(ROOT / "pool" / "upstream.txt",
               f"formal-conjectures commit: {sources.fc_commit()}\nopen statements: {len(rows)}\n")
    utf8_print(f"Wrote {len(rows)} open statements from {len({r['upstream_file'] for r in rows})} files to pool/open-problems.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
