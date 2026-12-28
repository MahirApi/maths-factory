"""Join the factory: open the one pull request that adds your people/<login>.json.

  python tools/register.py --name "<credit name>" --families claude openai --repo <login>/<results repo> [--dry-run]

Run it in your main checkout once `.factory/me.json` exists and your public results repo is on
GitHub and links to the factory (docs/ONBOARDING.md, steps 4-5). It builds the file, commits it on
top of the shared repo's newest main without touching your working folder, pushes the branch
`w/<login>/register` to your fork and opens the pull request. The merge gate merges it within a
few minutes when the file is right and the results repo is public and links to the factory, then
waits; afterwards your workers' pull requests are accepted. Nothing here needs the owner.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gate import FAMILIES, repo_problem  # noqa: E402
from prflow import ROOT, fetch_main, me, open_pr, run, wait_pr  # noqa: E402


def git(*args: str, env: dict | None = None, stdin: str | None = None) -> str:
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                       input=stdin, env=env)
    if r.returncode:
        raise SystemExit(f"git {' '.join(args[:2])} failed:\n{r.stderr}")
    return r.stdout.strip()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True, help="the name you want to be credited as")
    ap.add_argument("--families", nargs="+", required=True, choices=sorted(FAMILIES))
    ap.add_argument("--repo", required=True, help="<login>/<name> of your public results repo")
    ap.add_argument("--dry-run", action="store_true", help="show the file and the checks, open nothing")
    a = ap.parse_args()
    cfg = me()
    login = cfg["login"]
    if not a.repo.startswith(f"{login}/"):
        raise SystemExit(f"--repo must be one of your repos: {login}/<name>")
    person = {"login": login, "name": a.name, "families": sorted(set(a.families)), "public_repo": a.repo,
              "added": dt.date.today().isoformat()}
    text = json.dumps(person, indent=2) + "\n"
    print(text)
    problem = repo_problem(a.repo)
    if problem:
        raise SystemExit(f"Not yet: {problem}.")
    base = fetch_main(cfg)
    if subprocess.run(["git", "cat-file", "-e", f"{base}:people/{login}.json"], cwd=ROOT).returncode == 0:
        print(f"Already registered: people/{login}.json is on main.")
        return 0
    if a.dry_run:
        print("Dry run: the file and your results repo look right; nothing was opened.")
        return 0
    blob = git("hash-object", "-w", "--stdin", stdin=text)
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))
        git("read-tree", base, env=env)
        git("update-index", "--add", "--cacheinfo", f"100644,{blob},people/{login}.json", env=env)
        tree = git("write-tree", env=env)
    commit = git("commit-tree", tree, "-p", base, "-m", f"Add {login}")
    branch = f"w/{login}/register"
    run(["git", "push", "-q", "--force", cfg["push_remote"], f"{commit}:refs/heads/{branch}"])
    number = open_pr(cfg, branch, f"Add {login}",
                     f"Registers {login} ({', '.join(person['families'])}); results repo "
                     f"https://github.com/{a.repo}.")
    print(f"Opened pull request #{number}; waiting for the merge gate...")
    state, comment = wait_pr(cfg, number, 15 * 60)
    print({"merged": "Registered.", "rejected": f"Not merged:\n{comment}",
           "open": "Still open after 15 minutes; check it on GitHub."}[state])
    return 0 if state == "merged" else 1


if __name__ == "__main__":
    sys.exit(main())
