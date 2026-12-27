"""Publish one verified result to YOUR public repo (see ops/PUBLISHING.md). Control thread only.

Each person publishes the results their own agents solved (`solver_person` = your login in
.factory/me.json) to their own public repo (`public_repo_path` in me.json).

Do the judgement steps first (source still open, statement matches the source) and write the
proof document `proofs/<name>.md` in the public checkout. Then this script does the mechanical
part: provenance checks, check.py, copying the Lean files byte for byte, registering the result
in MathsFactory.lean / Verify.lean / README.md / results.json, building, checking every axiom list, and
committing + pushing. If anything fails, the public checkout is restored and nothing is pushed.

  python tools/publish_result.py <problem id> --quote "<observation, quoted from the source>" [--skip-check]
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, family, lean_name, load_problem, utf8_print  # noqa: E402
from prflow import me  # noqa: E402

CFG = me()
PUBLIC = Path(os.environ.get("MF_PUBLIC_REPO") or CFG.get("public_repo_path") or "")
STANDARD = "[propext, Classical.choice, Quot.sound]"
TRAILER = CFG.get("commit_trailer", "")  # e.g. a Co-Authored-By line for the agent doing the publishing


def run(cmd: list[str], cwd: Path, check: bool = True) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    env["PATH"] = str(Path.home() / ".elan" / "bin") + os.pathsep + env.get("PATH", "")
    # Windows looks programs up on the parent's PATH, not env's: resolve the executable here.
    exe = shutil.which(cmd[0], path=env["PATH"])
    if exe:
        cmd = [exe, *cmd[1:]]
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                         errors="replace", env=env, stdin=subprocess.DEVNULL)
    if check and res.returncode != 0:
        raise RuntimeError(f"{' '.join(cmd)} failed:\n{res.stdout[-3000:]}\n{res.stderr[-3000:]}")
    return res


def lean_deps(ln: str) -> list[str]:
    """Statement.lean, Proof.lean and every file of the same folder that Proof.lean imports."""
    src = ROOT / "MathsFactory" / ln
    todo, seen = ["Proof"], []
    while todo:
        mod = todo.pop()
        if mod in seen:
            continue
        seen.append(mod)
        text = (src / f"{mod}.lean").read_text(encoding="utf-8")
        todo += re.findall(rf"^import MathsFactory\.{ln}\.(\w+)", text, re.M)
    return seen


def display_name(pid: str) -> str:
    return pid.split("-", 1)[1] if pid.startswith("oeis-") else lean_name(pid)


def insert_after_last(text: str, pattern: str, new: str) -> str:
    """Insert `new` after the last line matching `pattern`, or at the end if none does."""
    lines = text.splitlines()
    hits = [i for i, line in enumerate(lines) if re.match(pattern, line)]
    lines.insert(hits[-1] + 1 if hits else len(lines), new)
    return "\n".join(lines) + "\n"


def add_table_row(text: str, row: str) -> str:
    """Append a row to the README results table (the first table under `## Results`)."""
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("## Results"))
    sep = next(i for i in range(start, len(lines)) if lines[i].startswith("| :---") or lines[i].startswith("|---"))
    end = sep
    while end + 1 < len(lines) and lines[end + 1].startswith("|"):
        end += 1
    lines.insert(end + 1, row)
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("problem")
    ap.add_argument("--quote", required=True, help="the observation, quoted exactly from the source")
    ap.add_argument("--skip-check", action="store_true", help="check.py was just run and passed")
    a = ap.parse_args()

    p = load_problem(a.problem)
    status = p.get("status")
    author, reviewer = p.get("statement_author") or "", p.get("statement_reviewer") or ""
    problems = []
    if status not in ("solved", "disproved"):
        problems.append(f"status is {status}, not solved/disproved")
    if p.get("statement") != "locked":
        problems.append("statement is not locked")
    if not author or not reviewer or family(author) == family(reviewer):
        problems.append(f"statement author {author!r} and reviewer {reviewer!r} are not from different families")
    if p.get("solver_person") != CFG["login"]:
        problems.append(f"this result was solved by {p.get('solver_person') or 'nobody recorded'}'s agent: "
                        f"only they publish it (in their own public repo)")
    if not PUBLIC.is_dir():
        problems.append("set public_repo_path in .factory/me.json to your public repo's local checkout")
    name = display_name(a.problem)
    doc = PUBLIC / "proofs" / f"{name}.md"
    if not doc.exists():
        problems.append(f"write the proof document first: {doc}")
    if problems:
        utf8_print("NOT PUBLISHED:\n- " + "\n- ".join(problems))
        return 1
    if not a.skip_check:
        res = run([sys.executable, "tools/check.py", a.problem], ROOT, check=False)
        if "PASS" not in res.stdout:
            utf8_print(f"NOT PUBLISHED: check.py did not pass:\n{res.stdout[-2000:]}")
            return 1

    ln = lean_name(a.problem)
    if run(["git", "status", "--porcelain"], PUBLIC).stdout.strip() not in ("", f"?? proofs/{name}.md"):
        utf8_print("NOT PUBLISHED: the public checkout has other uncommitted changes; commit or clean them first.")
        return 1
    try:
        dest = PUBLIC / "MathsFactory" / ln
        dest.mkdir(parents=True, exist_ok=True)
        for mod in ["Statement", *lean_deps(ln)]:
            shutil.copyfile(ROOT / "MathsFactory" / ln / f"{mod}.lean", dest / f"{mod}.lean")

        top = PUBLIC / "MathsFactory.lean"
        imp = f"import MathsFactory.{ln}.Proof"
        t = top.read_text(encoding="utf-8")
        if imp not in t:
            top.write_text(t.rstrip("\n") + f"\n{imp}\n", encoding="utf-8")

        disproof = status == "disproved"
        thm = f"{name.replace('-', '_')}_{'disproved' if disproof else 'proved'}"
        ns = f"MathsFactory.{ln}"
        claim = f"¬ {ns}.Claim" if disproof else f"{ns}.Claim"
        ver = PUBLIC / "Verify.lean"
        v = ver.read_text(encoding="utf-8")
        if thm not in v:
            v = insert_after_last(v, r"^(theorem |  MathsFactory\.)", f"theorem {thm} : {claim} := {ns}.proof")
            v = v.rstrip("\n") + f"\n#print axioms {thm}\n"
            ver.write_text(v, encoding="utf-8")

        readme = PUBLIC / "README.md"
        r = readme.read_text(encoding="utf-8")
        link = (f"[{name}](https://oeis.org/{name})" if a.problem.startswith("oeis-")
                else f"{name} ({p.get('source_url') or a.problem})")
        if f"proofs/{name}.md" not in r:
            quote = a.quote.replace("|", "\\|")
            row = f"| {link} | \"{quote}\" | {'Disproved' if disproof else 'Proved'} | [proofs/{name}.md](proofs/{name}.md) |"
            readme.write_text(add_table_row(r, row), encoding="utf-8")

        run(["lake", "build"], PUBLIC)
        out = run(["lake", "env", "lean", "Verify.lean"], PUBLIC).stdout
        lines = [x for x in out.splitlines() if "depends on axioms" in x]
        n_thm = len(re.findall(r"^#print axioms ", ver.read_text(encoding="utf-8"), re.M))
        bad = [x for x in lines if STANDARD not in x]
        if len(lines) != n_thm or bad:
            raise RuntimeError(f"axiom check failed ({len(lines)} of {n_thm} lines):\n{out[-3000:]}")

        run([sys.executable, "tools/build_index.py"], PUBLIC)  # refresh results.json
        run(["git", "add", "-A"], PUBLIC)
        msg = (f"[{a.problem}] add result{' (disproof)' if disproof else ''}\n\n"
               f"Lean files copied unchanged from the research repo; proof document added;\n"
               f"Verify.lean shows only the standard axioms.\n" + (f"\n{TRAILER}\n" if TRAILER else ""))
        msgfile = PUBLIC / ".git" / "PUBLISH_MSG"
        msgfile.write_text(msg, encoding="utf-8")
        run(["git", "commit", "-q", "-F", str(msgfile)], PUBLIC)
        run(["git", "push", "-q"], PUBLIC)
        sha = run(["git", "log", "--format=%h", "-1"], PUBLIC).stdout.strip()
        utf8_print(f"PUBLISHED {a.problem} as {thm} in commit {sha}")
        return 0
    except Exception as e:  # restore the public checkout, keep the proof document
        run(["git", "checkout", "--", "."], PUBLIC, check=False)
        run(["git", "reset", "-q"], PUBLIC, check=False)
        if not run(["git", "ls-files", f"MathsFactory/{ln}"], PUBLIC).stdout.strip():
            shutil.rmtree(PUBLIC / "MathsFactory" / ln, ignore_errors=True)
        utf8_print(f"NOT PUBLISHED: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
