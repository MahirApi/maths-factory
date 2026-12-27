"""The merge gate: decide whether a pull request may be merged into main, by fixed rules only.

Run from a checkout of main (trusted code). The pull request's commits are only read as data
(`git show`), never executed, except that the workflow later builds Lean for new results.

  python tools/gate.py --main origin/main --head <PR head ref> --author <GitHub login> [--out verdict.json]

It computes the tree main would have after the merge (git merge-tree) and checks the change
from main to that tree against the rules in docs/collaboration.md. Prints JSON:
  {"verdict": "merge" | "reject", "reasons": [...], "build": [problem ids to check with check.py],
   "merged_tree": "<sha>", "summary": "..."}
Exit code 0 for merge, 1 for reject.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, family, lean_name  # noqa: E402
from claim import claim_is_live  # noqa: E402

PID = r"[A-Za-z0-9][A-Za-z0-9-]*"
ALLOWED = [  # (pattern, kind); every changed path must match one
    (rf"^problems/(?P<id>{PID})/problem\.md$", "problem"),
    (rf"^problems/(?P<id>{PID})/notes/(?P<fam>[a-z0-9-]+)\.md$", "notes"),
    (rf"^problems/(?P<id>{PID})/upstream\.lean$", "upstream"),
    (r"^MathsFactory/(?P<lean>[A-Za-z0-9]+)/(?P<file>[A-Za-z0-9_]+)\.lean$", "lean"),
    (rf"^experiments/(?P<id>{PID})/(?P<fam>[a-z0-9-]+)/[^\x00]+$", "experiment"),
    (r"^sessions/\d{4}-\d{2}-\d{2}-[A-Za-z0-9._-]+\.md$", "session"),
    (rf"^results/(?!index\.md$|README\.md$)(?P<id>{PID})\.md$", "result"),
    (r"^attempts/attempts\.csv$", "attempts"),
    (r"^pool/oeis-scout-[0-9-]+\.csv$", "pool"),
]
MAX_BYTES = 1_000_000
CLAIM_FIELDS = {"claimed_by", "claimed_at", "updated"}
STATEMENT_FIELDS = {"statement", "statement_sha256", "statement_author", "statement_author_person",
                    "statement_reviewer", "statement_reviewer_person"}
FAMILY_PREFIX = {"Claude": "claude", "Openai": "openai", "Google": "google"}
# Lean can run code while compiling a file. None of this may appear in any Lean file
# (Statement.lean included). check.py adds the proof-only rules (sorry, axiom, ...).
UNSAFE_LEAN = [
    (r"^\s*(run_cmd|run_elab|run_meta|#eval|#exit)\b", "run_cmd/#eval"),
    (r"^\s*(@\[[^\]]*\]\s*)*(elab|macro|syntax|macro_rules|elab_rules|initialize|builtin_initialize|declare_syntax_cat)\b",
     "metaprogramming"),
    (r"^\s*import\s+(Lean|Lake|Std\.Internal)\b", "import Lean/Lake"),
    (r"\b(implemented_by|extern|unsafe|addDecl|native_decide|ofReduceBool|IO\.Process|IO\.FS)\b", "unsafe code"),
    (r"\bdebug\.|skipKernelTC", "debug option"),
]


def git(*args: str, ok: tuple[int, ...] = (0,)) -> str:
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", stdin=subprocess.DEVNULL)
    if r.returncode not in ok:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def show(rev: str, path: str) -> str | None:
    r = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, capture_output=True, stdin=subprocess.DEVNULL)
    return r.stdout.decode("utf-8", "replace").replace("\r\n", "\n") if r.returncode == 0 else None


def front_matter(text: str | None) -> dict | None:
    if text is None:
        return None
    meta: dict[str, str] = {}
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        for line in text[4:end].split("\n"):
            if ":" in line and not line.lstrip().startswith("#"):
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    return meta


def claim_parts(value: str) -> tuple[str, str]:
    """claimed_by "<login> | <model> | <worker>" -> (login, model). Older two-part claims have no login."""
    parts = [x.strip() for x in (value or "").split("|")]
    return (parts[0], parts[1]) if len(parts) >= 3 else ("", parts[0] if parts else "")


def strip_comments(src: str) -> str:
    src = re.sub(r"/-.*?-/", "", src, flags=re.S)
    return re.sub(r"--[^\n]*", "", src)


def unsafe_lean(src: str) -> list[str]:
    code = strip_comments(src)
    return [label for pat, label in UNSAFE_LEAN if re.search(pat, code, flags=re.M)]


class Gate:
    def __init__(self, main: str, head: str, author: str):
        self.main, self.head, self.author = main, head, author
        self.reasons: list[str] = []
        self.build: list[str] = []

    def no(self, msg: str) -> None:
        self.reasons.append(msg)

    def run(self) -> dict:
        main_sha = git("rev-parse", self.main).strip()
        if show(main_sha, f"people/{self.author}.json") is None:
            self.no(f"`{self.author}` is not registered (people/{self.author}.json); the owner adds people")
            return self.verdict("", main_sha)
        out = subprocess.run(["git", "merge-tree", "--write-tree", main_sha, self.head], cwd=ROOT,
                             capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if out.returncode != 0:
            self.no("the pull request conflicts with main; rebase it onto main and push again")
            return self.verdict("", main_sha)
        tree = out.stdout.split()[0]
        self.M, self.R = main_sha, tree
        changes = [line.split("\t") for line in git("diff", "--name-status", "--no-renames", main_sha, tree).splitlines()]
        if not changes:
            self.no("the pull request changes nothing")
        lean_to_id = self.lean_map()
        touched: dict[str, list[tuple[str, str, dict]]] = {}
        for status, path in ((c[0], c[-1]) for c in changes):
            kind, m = self.classify(path)
            if not kind:
                self.no(f"`{path}` is not a worker file; rules, tools, docs and settings change only through the owner")
                continue
            g = m.groupdict()
            if status == "D":
                self.no(f"`{path}` is deleted; workers never delete files")
                continue
            if kind in ("session", "pool") and status != "A":
                self.no(f"`{path}` must be a new file")
            blob = show(tree, path)
            if blob is not None and len(blob.encode("utf-8")) > MAX_BYTES:
                self.no(f"`{path}` is over 1 MB")
            if path.endswith(".lean") and kind != "upstream" and blob is not None:
                bad = unsafe_lean(blob)
                if bad:
                    self.no(f"`{path}` contains compile-time code ({', '.join(bad)}), which no Lean file may use")
            if kind == "attempts":
                self.check_attempts()
                continue
            if kind in ("session", "pool"):
                continue
            pid = g.get("id") or lean_to_id.get(g.get("lean", ""))
            if not pid:
                self.no(f"`{path}` belongs to no known problem")
                continue
            touched.setdefault(pid, []).append((kind, path, g))
        for pid, items in touched.items():
            self.check_problem(pid, items)
        return self.verdict(tree, main_sha)

    def classify(self, path: str):
        for pat, kind in ALLOWED:
            m = re.match(pat, path)
            if m:
                return kind, m
        return None, None

    def lean_map(self) -> dict[str, str]:
        ids = set()
        for ref in (self.main, self.head):
            for line in git("ls-tree", "-d", "--name-only", f"{ref}:problems", ok=(0, 128)).splitlines():
                ids.add(line.strip())
        return {lean_name(i): i for i in ids}

    def check_attempts(self) -> None:
        old = show(self.M, "attempts/attempts.csv") or ""
        new = show(self.R, "attempts/attempts.csv") or ""
        if not new.startswith(old):
            self.no("attempts/attempts.csv may only get new rows at the end")
            return
        header = (old or new).split("\n", 1)[0]
        for row in csv.DictReader(io.StringIO(header + "\n" + new[len(old):])):
            if (row.get("person") or "") != self.author:
                self.no(f"a new attempts.csv row has person `{row.get('person')}`, not `{self.author}`")

    def check_problem(self, pid: str, items: list) -> None:
        pm = front_matter(show(self.M, f"problems/{pid}/problem.md"))
        pr = front_matter(show(self.R, f"problems/{pid}/problem.md"))
        if pr is None:
            self.no(f"{pid}: problems/{pid}/problem.md is missing")
            return
        kinds = {k for k, _, _ in items}
        changed = {k for k in set(pm or {}) | set(pr) if (pm or {}).get(k, "") != pr.get(k, "")}
        if pm is None:
            return self.check_new_problem(pid, pr)
        if "upstream" in kinds:
            self.no(f"{pid}: upstream.lean can only be added with a new problem")
        holder, holder_model = claim_parts(pm.get("claimed_by", ""))
        live = bool(pm.get("claimed_by")) and claim_is_live(pm.get("claimed_at", ""))
        # 1. A claim (or release) on its own.
        if kinds == {"problem"} and changed <= CLAIM_FIELDS:
            new_holder, _ = claim_parts(pr.get("claimed_by", ""))
            if pr.get("claimed_by"):
                if new_holder != self.author:
                    self.no(f"{pid}: the claim must name `{self.author}` first (`<login> | <model> | <worker>`)")
                if live and holder != self.author:
                    self.no(f"{pid}: already claimed by `{pm.get('claimed_by')}`")
            elif live and holder != self.author:
                self.no(f"{pid}: only `{holder}` can release this claim")
            return
        # 2. Work on the problem: only by the person holding the claim on main.
        if not (live and holder == self.author):
            self.no(f"{pid}: changes need a live claim by `{self.author}` on main first (claimed: `{pm.get('claimed_by') or 'nobody'}`)")
            return
        fam = family(holder_model)
        for kind, path, g in items:
            if kind in ("notes", "experiment") and g.get("fam") != fam:
                self.no(f"`{path}`: your claim is for family `{fam}`; never edit another family's files")
            if kind == "lean":
                prefix = next((f for p, f in FAMILY_PREFIX.items() if g["file"].startswith(p)), None)
                if prefix and prefix != fam:
                    self.no(f"`{path}` is another family's helper file")
        statement_changed = any(k == "lean" and g["file"] == "Statement" for k, _, g in items)
        if pm.get("status") in ("solved", "disproved"):
            if pr.get("status") != pm.get("status") or any(k == "lean" and g["file"] == "Proof" for k, _, g in items):
                self.no(f"{pid}: a verified result never changes (status and Proof.lean are final)")
        if pm.get("statement") == "locked":
            if statement_changed or changed & STATEMENT_FIELDS:
                self.no(f"{pid}: the statement is locked; Statement.lean and its lock fields never change")
        elif pr.get("statement") == "locked":
            self.check_lock(pid, pm, pr, statement_changed)
        elif "statement_author" in changed or (statement_changed and pr.get("statement") == "draft"):
            if pr.get("statement_author_person") != self.author:
                self.no(f"{pid}: statement_author_person must be `{self.author}`")
        if pr.get("status") in ("solved", "disproved") and pm.get("status") not in ("solved", "disproved"):
            if pr.get("solver_person") != self.author or not pr.get("solver"):
                self.no(f"{pid}: a new result must record solver (model) and solver_person `{self.author}`")
            if pr.get("statement") != "locked":
                self.no(f"{pid}: a result needs a locked statement")
            self.build.append(pid)
        if "result" in kinds and pr.get("status") not in ("solved", "disproved"):
            self.no(f"{pid}: results/{pid}.md is only for a verified result")

    def check_lock(self, pid: str, pm: dict, pr: dict, statement_changed: bool) -> None:
        author, reviewer = pr.get("statement_author", ""), pr.get("statement_reviewer", "")
        if statement_changed:
            self.no(f"{pid}: lock a statement exactly as it is on main; don't edit it in the same pull request")
        if pr.get("statement_reviewer_person") != self.author:
            self.no(f"{pid}: statement_reviewer_person must be `{self.author}`")
        if not author or not pr.get("statement_author_person"):
            self.no(f"{pid}: the statement's author (model and person) must be recorded before it is locked")
        if author and reviewer and family(author) == family(reviewer):
            self.no(f"{pid}: the checker `{reviewer}` is the same model family as the author `{author}`")
        if pm.get("statement") != "draft":
            self.no(f"{pid}: only a draft statement can be locked (it is `{pm.get('statement')}`)")
        import hashlib
        stmt = show(self.R, f"MathsFactory/{lean_name(pid)}/Statement.lean")
        if stmt is None or hashlib.sha256(stmt.encode("utf-8")).hexdigest() != pr.get("statement_sha256"):
            self.no(f"{pid}: statement_sha256 does not match Statement.lean")

    def check_new_problem(self, pid: str, pr: dict) -> None:
        if pr.get("status") != "untried":
            self.no(f"{pid}: a new problem starts as `untried`")
        if pr.get("statement") not in ("missing", "draft", ""):
            self.no(f"{pid}: a new problem's statement starts as missing or draft")
        if pr.get("statement") == "draft" and pr.get("statement_author_person") != self.author:
            self.no(f"{pid}: statement_author_person must be `{self.author}`")
        holder, _ = claim_parts(pr.get("claimed_by", ""))
        if pr.get("claimed_by") and holder != self.author:
            self.no(f"{pid}: a new problem may only be claimed by its author")

    def verdict(self, tree: str, main_sha: str) -> dict:
        ok = not self.reasons
        return {"verdict": "merge" if ok else "reject", "reasons": self.reasons,
                "build": sorted(set(self.build)) if ok else [], "merged_tree": tree, "main": main_sha,
                "summary": "all rules hold" if ok else f"{len(self.reasons)} rule(s) broken"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--main", default="origin/main")
    ap.add_argument("--head", required=True)
    ap.add_argument("--author", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()
    v = Gate(a.main, a.head, a.author).run()
    text = json.dumps(v, indent=1)
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
    sys.stdout.buffer.write((text + "\n").encode("utf-8"))
    return 0 if v["verdict"] == "merge" else 1


if __name__ == "__main__":
    sys.exit(main())
