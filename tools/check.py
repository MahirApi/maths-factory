"""Verify a problem's Lean proof. This is the ONLY way a problem becomes solved/disproved.

Usage:
  python tools/check.py <problem-id>          check one problem
  python tools/check.py --all                 check every problem marked solved/disproved
  python tools/check.py <id> --statement-only just check that Statement.lean builds

What PASS means:
  1. Statement.lean is locked: its hash matches statement_sha256 in problem.md.
  2. No .lean file of the problem has a byte-order mark, and the proof files use
     no forbidden commands (sorry, axiom, native_decide, kernel-skipping options, ...).
  3. Proof files import only Mathlib and the problem's own modules.
  4. Lean builds <module>.Proof, and a freshly generated check file confirms that
     `<module>.proof` has exactly the type `Claim` (or `¬ Claim`, or `Claim <answer>`
     when problem.md records an answer), where Claim is the one from Statement.lean.
  5. `#print axioms` shows only the standard axioms: propext, Classical.choice, Quot.sound.
"""

from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    ALLOWED_AXIOMS, ROOT, Problem, all_problems, has_bom, lake_exe, load_problem,
    read_text, run, sha256_normalized, utf8_print,
)
from gate import lean_code, unsafe_lean  # noqa: E402

FORBIDDEN = [
    (r"\bsorry\b", "sorry"),
    (r"\badmit\b", "admit"),
    (r"^\s*(private\s+|protected\s+)?axiom\b", "axiom declaration"),
    (r"\bnative_decide\b", "native_decide"),
    (r"\bofReduceBool\b", "ofReduceBool"),
    (r"\bimplemented_by\b", "implemented_by"),
    (r"\bextern\b", "extern"),
    (r"skipKernelTC", "kernel check disabled"),
    (r"\bdebug\.", "debug option"),
    (r"\bunsafe\b", "unsafe"),
    (r"\baddDecl\b", "addDecl"),
    (r"^\s*(run_cmd|run_elab|run_meta|#eval)\b", "run_cmd/#eval"),
    (r"^\s*(elab|macro|syntax|macro_rules|elab_rules|initialize|builtin_initialize)\b", "metaprogramming"),
    (r"^\s*import\s+Lean\b", "import Lean"),
]


def fail(msg: str) -> bool:
    utf8_print(f"  FAIL: {msg}")
    return False


def strip_comments(src: str) -> str:
    # Same reading as the gate (nested comments, markers inside strings); unreadable files were
    # already reported by unsafe_lean.
    return lean_code(src) or src


def check_files(p: Problem) -> bool:
    ok = True
    if not p.lean_dir.exists():
        return fail(f"missing folder {p.lean_dir.relative_to(ROOT)}")
    for f in sorted(p.lean_dir.rglob("*.lean")):
        if has_bom(f):
            ok = fail(f"{f.relative_to(ROOT)} starts with a byte-order mark (save as UTF-8 without BOM)")
        for label in unsafe_lean(read_text(f)):  # every file, Statement.lean included (docs/collaboration.md)
            ok = fail(f"{f.relative_to(ROOT)} contains compile-time code (`{label}`)")
        if f.name == "Statement.lean":
            continue
        code = strip_comments(read_text(f))
        for pattern, label in FORBIDDEN:
            if re.search(pattern, code, flags=re.M):
                ok = fail(f"{f.relative_to(ROOT)} uses forbidden `{label}`")
        for m in re.finditer(r"^\s*import\s+(\S+)", code, flags=re.M):
            mod = m.group(1)
            if not (mod == "Mathlib" or mod.startswith("Mathlib.") or mod.startswith(p.module + ".")):
                ok = fail(f"{f.relative_to(ROOT)} imports `{mod}` (only Mathlib and {p.module}.* allowed)")
    return ok


def check_statement_lock(p: Problem) -> bool:
    if p.get("statement") != "locked":
        return fail(f"statement is `{p.get('statement') or 'missing'}`, must be `locked` (see tools/lock_statement.py)")
    if not p.statement_file.exists():
        return fail("Statement.lean is missing")
    actual = sha256_normalized(p.statement_file)
    if actual != p.get("statement_sha256"):
        return fail("Statement.lean changed after it was locked (hash mismatch). Locked statements must never be edited.")
    return True


def build(target: str) -> bool:
    res = run([lake_exe(), "build", target])
    if res.returncode != 0:
        tail = "\n".join((res.stdout + res.stderr).strip().splitlines()[-40:])
        utf8_print(tail)
        return fail(f"`lake build {target}` failed")
    return True


def check_proof_term(p: Problem) -> tuple[bool, str]:
    m = p.module
    answer = p.get("answer")
    if answer and not re.fullmatch(r"-?\d+", answer):
        return fail(f"answer `{answer}` must be a plain integer literal"), ""
    claim_targets = [f"{m}.Claim ({answer})"] if answer else [f"{m}.Claim", f"¬ {m}.Claim"]
    verdicts = ["solved", "disproved"]
    # One Lean run checks every candidate type: line 3 + i holds candidate i.
    # Importing Statement as well as Proof means a Proof that defines its own
    # fake `Claim` (instead of using the locked one) clashes and fails.
    lines = [f"import {m}.Statement", f"import {m}.Proof"]
    lines += [f"theorem maths_factory_check_{i} : {t} := {m}.proof" for i, t in enumerate(claim_targets)]
    lines += [f"#print axioms maths_factory_check_{i}" for i in range(len(claim_targets))]
    with tempfile.TemporaryDirectory() as td:
        check_file = Path(td) / "Check.lean"
        check_file.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
        res = run_lean(check_file)
    out = (res.stdout + res.stderr).strip()
    if "TIMEOUT" in out:
        return fail(out), ""
    error_lines = {int(x) for x in re.findall(r"Check\.lean:(\d+):\d+: error", out)}
    if error_lines & {1, 2}:
        return fail(f"importing the statement and proof together failed (a proof file may redefine `Claim`):\n{out}"), ""
    good = [i for i in range(len(claim_targets)) if (3 + i) not in error_lines]
    if len(good) != 1:
        return fail(f"`{m}.proof` does not have type {' or '.join(claim_targets)}\n{out}"), ""
    i = good[0]
    am = re.search(rf"'maths_factory_check_{i}' depends on axioms: \[(.*?)\]", out, flags=re.S)
    if am:
        axioms = {a.strip() for a in am.group(1).split(",")}
    elif f"'maths_factory_check_{i}' does not depend on any axioms" in out:
        axioms = set()
    else:
        return fail(f"could not read axioms from Lean output:\n{out}"), ""
    bad = axioms - ALLOWED_AXIOMS
    if bad:
        return fail(f"proof depends on non-standard axioms: {sorted(bad)}"), ""
    return True, verdicts[i]


def run_lean(file: Path):
    """Run `lean` directly with the project's LEAN_PATH (much faster than `lake env lean`)."""
    import os
    lib_dirs = [ROOT / ".lake" / "build" / "lib" / "lean"]
    lib_dirs += sorted((ROOT / ".lake" / "packages").glob("*/.lake/build/lib/lean"))
    os.environ["LEAN_PATH"] = os.pathsep.join(str(d) for d in lib_dirs)
    lean = Path(lake_exe()).with_name("lean.exe" if os.name == "nt" else "lean")
    return run([str(lean), str(file)])


def check_problem(p: Problem, statement_only: bool = False) -> bool:
    utf8_print(f"== {p.id} ({p.module})")
    if statement_only:
        ok = build(f"{p.module}.Statement")
        utf8_print("  PASS: Statement.lean builds" if ok else "")
        return ok
    ok = check_statement_lock(p)
    ok = check_files(p) and ok
    if not p.proof_file.exists():
        return fail("Proof.lean is missing")
    if not ok:
        return False
    if not build(f"{p.module}.Proof"):
        return False
    ok, verdict = check_proof_term(p)
    if ok:
        utf8_print(f"  PASS: Lean verified -> {verdict}" + (f" (answer = {p.get('answer')})" if p.get("answer") else ""))
    return ok


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("problem", nargs="?")
    ap.add_argument("--all", action="store_true", help="check all solved/disproved problems")
    ap.add_argument("--statement-only", action="store_true")
    args = ap.parse_args()
    if args.all:
        targets = [p for p in all_problems() if p.get("status") in ("solved", "disproved")]
        results = [check_problem(p) for p in targets]
        utf8_print(f"\n{sum(results)}/{len(results)} verified")
        return 0 if all(results) else 1
    if not args.problem:
        ap.error("give a problem id or --all")
    return 0 if check_problem(load_problem(args.problem), args.statement_only) else 1


if __name__ == "__main__":
    sys.exit(main())
