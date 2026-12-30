"""A stand-in for the GitHub CLI used by tests/test_flow.py (via MF_GH). Spends nothing.

Keeps pull requests in a JSON file (MF_FAKE_GH_STATE) and plays the merge gate against a local
bare repo (MF_FAKE_REMOTE): when a pull request is viewed and its branch has new commits, it runs
tools/gate.py from that repo's main, as the real workflow does, then squash-merges or comments.
"""
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

STATE = Path(os.environ["MF_FAKE_GH_STATE"])
REMOTE = os.environ["MF_FAKE_REMOTE"]
JUDGE = STATE.parent / "judge"


def git(*a, cwd=JUDGE):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {"next": 1, "prs": {}}


def save(s):
    STATE.write_text(json.dumps(s, indent=1))


def arg(args, name):
    return args[args.index(name) + 1] if name in args else None


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def judge(pr):
    if not JUDGE.exists():
        subprocess.run(["git", "clone", "-q", REMOTE, str(JUDGE)], check=True)
    git("fetch", "-q", "origin", "main", f"+refs/heads/{pr['branch']}:pr-head")
    head = git("rev-parse", "pr-head")
    if head == pr.get("judged"):
        return
    pr["judged"] = head
    git("checkout", "-q", "--detach", "origin/main")
    author = pr["branch"].split("/")[1]
    r = subprocess.run([sys.executable, "tools/gate.py", "--main", "origin/main", "--head", "pr-head",
                        "--author", author], cwd=JUDGE, capture_output=True, text=True)
    v = json.loads(r.stdout)
    pr["labels"] = []
    if v["verdict"] == "merge":
        sha = git("-c", "user.name=gate", "-c", "user.email=gate@invalid", "commit-tree", v["merged_tree"],
                  "-p", "origin/main", "-m", f"{pr['title']} (#{pr['number']})")
        git("push", "-q", "origin", f"{sha}:refs/heads/main")
        pr["state"] = "MERGED"
    else:
        pr["labels"] = [{"name": "gate-rejected"}]
        pr["comments"].append({"author": {"login": "github-actions"}, "createdAt": now(),
                               "body": "Not merged. Rules broken:\n" + "\n".join("- " + x for x in v["reasons"])})


def main():
    a = sys.argv[1:]
    s = load()
    if a[:2] == ["pr", "list"]:
        for pr in s["prs"].values():
            if pr["branch"] == arg(a, "--head") and pr["state"] == "OPEN":
                print(pr["number"])
                break
    elif a[:2] == ["pr", "create"]:
        n = s["next"]
        s["next"] += 1
        head = arg(a, "--head").split(":")[-1]
        s["prs"][str(n)] = {"number": n, "branch": head, "title": arg(a, "--title"), "state": "OPEN",
                            "labels": [], "comments": []}
        print(f"https://github.com/{arg(a, '--repo')}/pull/{n}")
    elif a[:2] == ["pr", "view"]:
        pr = s["prs"][a[2]]
        if pr["state"] == "OPEN":
            judge(pr)
        print(json.dumps({k: pr[k] for k in ("state", "labels", "comments")}))
    elif a[:2] == ["pr", "close"]:
        s["prs"][a[2]]["state"] = "CLOSED"
    elif a[:2] == ["search", "code"]:  # tools/freshness.py: nothing found elsewhere
        print("[]")
    elif a[:1] == ["api"]:  # tools/freshness.py looks for files elsewhere: not found
        save(s)
        sys.exit(1)
    save(s)


main()
