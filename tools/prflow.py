"""Who am I, and the pull-request steps every worker uses (docs/collaboration.md).

Nobody pushes to main. A worker commits on its own branch, pushes it to its person's remote (a
fork, or this repo for the owner) and opens a pull request; the merge gate merges or rejects it.

Local settings live in `.factory/me.json` in the main checkout (never committed); worktrees find
it through git's common directory. Written during onboarding (docs/ONBOARDING.md):
  {"login": "<GitHub login>", "upstream": "<owner>/<repo>", "upstream_remote": "origin",
   "push_remote": "origin", "public_repo_path": "...", "workers": [...]}
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

from common import ROOT

PR_WAIT_SECONDS = int(os.environ.get("MF_PR_WAIT", "15"))
# Tests point MF_GH at a stand-in for the GitHub CLI (tests/fake_gh.py); normally it is `gh`.
GH = [sys.executable, os.environ["MF_GH"]] if os.environ.get("MF_GH") else ["gh"]


def run(cmd: list[str], check: bool = True, cwd: Path = ROOT) -> subprocess.CompletedProcess:
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                         errors="replace", stdin=subprocess.DEVNULL)
    if check and res.returncode != 0:
        raise SystemExit(f"{' '.join(cmd[:3])} failed:\n{res.stdout}\n{res.stderr}")
    return res


def main_checkout() -> Path:
    common_dir = run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"]).stdout.strip()
    return Path(common_dir).parent


def me() -> dict:
    path = main_checkout() / ".factory" / "me.json"
    if not path.exists():
        raise SystemExit(f"No {path}. Set this machine up first: docs/ONBOARDING.md.")
    cfg = json.loads(path.read_text(encoding="utf-8"))
    cfg.setdefault("upstream_remote", "origin")
    cfg.setdefault("push_remote", cfg["upstream_remote"])
    for key in ("login", "upstream"):
        if not cfg.get(key):
            raise SystemExit(f"{path} has no `{key}`.")
    return cfg


def people() -> dict[str, dict]:
    out = {}
    for f in sorted((ROOT / "people").glob("*.json")):
        try:
            out[f.stem] = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            pass
    return out


def fetch_main(cfg: dict) -> str:
    run(["git", "fetch", "-q", cfg["upstream_remote"], "main"])
    return f"{cfg['upstream_remote']}/main"


def push_branch(cfg: dict, branch: str) -> None:
    # Only ever this person's own session branch, never main. A session branch is rebased before
    # its pull request, so it is pushed with --force; that is safe because nobody else uses it.
    if not branch.startswith(f"w/{cfg['login']}/"):
        raise SystemExit(f"refusing to push `{branch}`: workers push only their own w/{cfg['login']}/... branches")
    run(["git", "push", "-q", "--force", cfg["push_remote"], f"HEAD:refs/heads/{branch}"])


def open_pr(cfg: dict, branch: str, title: str, body: str) -> int:
    same_repo = cfg["push_remote"] == cfg["upstream_remote"]
    head = branch if same_repo else f"{cfg['login']}:{branch}"
    existing = run([*GH, "pr", "list", "--repo", cfg["upstream"], "--head", branch, "--state", "open",
                    "--json", "number", "--jq", ".[0].number"], check=False).stdout.strip()
    if existing:
        return int(existing)
    res = run([*GH, "pr", "create", "--repo", cfg["upstream"], "--base", "main", "--head", head,
               "--title", title, "--body", body])
    return int(res.stdout.strip().rstrip("/").split("/")[-1])


def wait_pr(cfg: dict, number: int, timeout_s: int) -> tuple[str, str]:
    """Wait for the gate. Returns ("merged", "") / ("rejected", <gate comment>) / ("open", "").

    Only a gate comment written after this call counts, so a rejection of an earlier push (and
    its label, until the gate removes it) is not mistaken for a verdict on this one."""
    since = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 5))
    deadline = time.time() + timeout_s
    while True:
        res = run([*GH, "pr", "view", str(number), "--repo", cfg["upstream"], "--json",
                   "state,labels,comments"], check=False)
        if res.returncode == 0:
            pr = json.loads(res.stdout)
            if pr["state"] == "MERGED":
                return "merged", ""
            if pr["state"] == "CLOSED":
                return "rejected", "the pull request was closed"
            fresh = [c["body"] for c in pr.get("comments", [])
                     if c.get("author", {}).get("login") in ("github-actions", "github-actions[bot]")
                     and c.get("createdAt", "") >= since]
            if fresh and any(lab["name"] == "gate-rejected" for lab in pr.get("labels", [])):
                return "rejected", fresh[-1]
        if time.time() > deadline:
            return "open", ""
        time.sleep(PR_WAIT_SECONDS)


def close_pr(cfg: dict, number: int, comment: str) -> None:
    run([*GH, "pr", "close", str(number), "--repo", cfg["upstream"], "--comment", comment], check=False)
