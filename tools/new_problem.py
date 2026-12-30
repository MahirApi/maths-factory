"""Add a problem to problems/<id>/.

From formal-conjectures (Lean statement already exists upstream):
  python tools/new_problem.py OEIS/63880.lean --theorem mod_216_of_a \
      --obscurity 3 --small 2 --speed 2 --why "explicit sequence, never studied"

Anything else (OEIS comments, papers, MathOverflow, ...): no upstream Lean, the session
writes Statement.lean itself and another model family reviews it:
  python tools/new_problem.py --manual --id oeis-A403850 --title "..." \
      --source "OEIS A403850" --source-url https://oeis.org/A403850 \
      --text "plain-English statement, quoted exactly from the source" \
      --obscurity 3 --small 3 --speed 2 --why "..."

For an OEIS problem it first runs tools/freshness.py (a GitHub code search) and refuses while
the hits it lists are unreviewed: read them, then pass --freshness-ok "<why none settles it>".

Scores follow docs/problem-selection.md: obscurity, small, speed are 0-3 each, penalty 0-3.
priority = obscurity + small + speed - penalty.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROBLEMS, Problem, lean_name, read_text, today, utf8_print, write_text  # noqa: E402


def score_meta(a) -> dict[str, str]:
    for k in ("obscurity", "small", "speed", "penalty"):
        v = getattr(a, k)
        if not 0 <= v <= 3:
            raise SystemExit(f"--{k} must be 0..3")
    return {
        "priority": str(a.obscurity + a.small + a.speed - a.penalty),
        "score_obscurity": str(a.obscurity),
        "score_small": str(a.small),
        "score_speed": str(a.speed),
        "score_penalty": str(a.penalty),
    }


def base_meta(pid: str, title: str, source: str, url: str, upstream: str, theorem: str) -> dict[str, str]:
    return {
        "id": pid, "title": title.replace("\n", " ")[:100], "kind": "open", "status": "untried",
        "priority": "0", "source": source, "source_url": url, "upstream": upstream,
        "upstream_theorem": theorem, "lean_module": f"MathsFactory.{lean_name(pid)}", "answer": "",
        "statement": "missing", "statement_sha256": "", "statement_author": "", "statement_author_person": "", "statement_reviewer": "",
        "claimed_by": "", "claimed_at": "", "verified_at": "",
    }


def body(title: str, plain: str, context: str, provenance: str) -> str:
    return f"""
# {title}

## The problem in plain English

{plain or '(write a plain-English statement here)'}

## Context

{context or '(none)'}

## Provenance

{provenance}

## Status history

- {today()}: added, status `untried`.
"""


def from_upstream(a) -> tuple[str, Problem, str]:
    import pool
    import sources
    sources.ensure()
    rel = a.upstream_file.replace("\\", "/").split("FormalConjectures/", 1)[-1]
    src_path = sources.FC_DIR / "FormalConjectures" / rel
    if not src_path.exists():
        raise SystemExit(f"Not found upstream: {src_path}")
    src = read_text(src_path)
    pid = a.id or pool.suggested_id(rel)
    if not a.theorem:
        raise SystemExit("--theorem is required for an upstream import")
    if not re.search(r"@\[category research open[^\]]*\]\s*(?:theorem|lemma)\s+" + re.escape(a.theorem) + r"\b", src):
        opens = ", ".join(n for n, _ in pool.open_theorems(src)) or "none"
        raise SystemExit(f"`{a.theorem}` is not an open (`research open`) theorem in {rel}. Open ones: {opens}")
    doc = dict(pool.open_theorems(src)).get(a.theorem, "")
    moddoc = re.search(r"/-!(.*?)-/", src, re.S)
    stem = Path(rel).stem
    source, url = rel, ""
    if rel.startswith("OEIS/") and stem.isdigit():
        source, url = f"OEIS A{int(stem):06d}", f"https://oeis.org/A{int(stem):06d}"
    elif rel.startswith("ErdosProblems/") and stem.isdigit():
        source, url = f"Erdős problem #{stem}", f"https://www.erdosproblems.com/{stem}"
    erdos_line = ""
    if rel.startswith("ErdosProblems/") and stem.isdigit():
        e = sources.erdos_records().get(int(stem))
        if e:
            erdos_line = (f"- Erdős database status: `{e['status']}` (updated {e['status_updated']}), "
                          f"prize: {e['prize']}, forum posts: {e['forum_posts']}, tags: {', '.join(e['tags'])}\n")
    title = pool.file_title(src) or source
    meta = base_meta(pid, title, source, url,
                     f"formal-conjectures FormalConjectures/{rel} @ {sources.fc_commit().split()[0]}", a.theorem)
    prov = (f"- Upstream statement: `{rel}`, theorem `{a.theorem}`. Reference copy: [upstream.lean](upstream.lean) "
            f"(Apache-2.0, The Formal Conjectures Authors).\n{erdos_line}- Why picked: {a.why}")
    p = Problem(PROBLEMS / pid / "problem.md", meta, body(title, doc, moddoc.group(1).strip() if moddoc else "", prov))
    return pid, p, src


def manual(a) -> tuple[str, Problem, str]:
    for k in ("id", "title", "source", "text"):
        if not getattr(a, k):
            raise SystemExit(f"--{k} is required with --manual")
    if not re.fullmatch(r"[a-z0-9]+(-[A-Za-z0-9]+)+", a.id):
        raise SystemExit("--id must look like oeis-A403850, mo-123456, arxiv-2601-01234-q2, ...")
    meta = base_meta(a.id, a.title, a.source, a.source_url or "", "", "")
    prov = (f"- Source: {a.source} {a.source_url or ''}\n- No upstream Lean statement: the first session writes "
            f"Statement.lean and a different model family reviews it.\n- Why picked: {a.why}")
    return a.id, Problem(PROBLEMS / a.id / "problem.md", meta, body(a.title, a.text, a.context or "", prov)), ""


def freshness(pid: str, reviewed: str | None) -> str:
    """The GitHub search of tools/freshness.py, before a problem enters the queue."""
    from freshness import Unavailable, a_number, search, summary
    if not a_number(pid):
        return ""
    try:
        hits = search(pid)
    except Unavailable as e:
        raise SystemExit(f"The freshness check (tools/freshness.py) could not run, so {pid} was not added: {e}")
    if hits and not (reviewed or "").strip():
        listing = "\n".join(f"  {h['url']}" for h in hits)
        raise SystemExit(f"GitHub has {len(hits)} file(s) that mention {pid}:\n{listing}\nRead each one. If any proves "
                         "or refutes the claim, don't add the problem. If none does, run this again with "
                         "--freshness-ok \"<for each repo, one short reason it doesn't settle the claim>\".")
    return summary(pid, hits) + (f" {reviewed.strip()}" if hits else "")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("upstream_file", nargs="?", help="path inside formal-conjectures/FormalConjectures")
    ap.add_argument("--theorem")
    ap.add_argument("--manual", action="store_true")
    ap.add_argument("--id")
    ap.add_argument("--title")
    ap.add_argument("--source")
    ap.add_argument("--source-url")
    ap.add_argument("--text", help="plain-English statement (manual mode)")
    ap.add_argument("--context", help="extra context (manual mode)")
    ap.add_argument("--obscurity", type=int, required=True)
    ap.add_argument("--small", type=int, required=True)
    ap.add_argument("--speed", type=int, required=True)
    ap.add_argument("--penalty", type=int, default=0)
    ap.add_argument("--why", required=True, help="one line: why this problem was picked")
    ap.add_argument("--freshness-ok", help="why none of the GitHub hits tools/freshness.py lists settles the "
                    "claim (one short reason per repo); needed only when it lists some")
    a = ap.parse_args()
    if a.manual == bool(a.upstream_file):
        ap.error("give either an upstream file or --manual")
    pid, p, src = manual(a) if a.manual else from_upstream(a)
    folder = PROBLEMS / pid
    if folder.exists():
        raise SystemExit(f"{pid} already exists")
    fresh = freshness(pid, a.freshness_ok)
    if fresh:
        p.body = p.body.rstrip("\n") + f"\n- {today()}: {fresh}\n"
    p.meta.update(score_meta(a))
    folder.mkdir(parents=True)
    p.save()
    if src:
        write_text(folder / "upstream.lean", src)
    utf8_print(f"Added {pid} (priority {p.meta['priority']}) -> problems/{pid}/  (Lean module {p.module})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
