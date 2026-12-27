"""Prepare a Git worktree of this repo for Lean work without a second 5 GB Mathlib copy.

Links this worktree's `.lake/packages` (Mathlib and friends) and `.cache` to the main
checkout's copies, using a directory junction on Windows (no admin needed) or a symlink
elsewhere. Our own modules still build into this worktree's `.lake/build`.

Usage (run inside the worktree; T3 runs it automatically when it creates a worktree):
  python tools/setup_worktree.py            link and print what was done
  python tools/setup_worktree.py --check    also build and verify the example problem
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, utf8_print  # noqa: E402


def main_checkout() -> Path:
    out = subprocess.run(["git", "worktree", "list", "--porcelain"], cwd=ROOT, capture_output=True,
                         text=True, check=True).stdout
    first = next(line for line in out.splitlines() if line.startswith("worktree "))
    return Path(first[len("worktree "):]).resolve()


def link(target: Path, link_path: Path) -> str:
    if link_path.exists() or link_path.is_symlink():
        return f"exists: {link_path}"
    link_path.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "mklink", "/J", str(link_path), str(target)], check=True,
                       capture_output=True)
    else:
        link_path.symlink_to(target, target_is_directory=True)
    return f"linked: {link_path} -> {target}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    main_root = main_checkout()
    if main_root == ROOT.resolve():
        utf8_print("This is the main checkout; nothing to link.")
    else:
        pkgs = main_root / ".lake" / "packages"
        if not pkgs.exists():
            raise SystemExit(f"Main checkout has no {pkgs}. Run `lake exe cache get` there first.")
        utf8_print(link(pkgs, ROOT / ".lake" / "packages"))
        if (main_root / ".cache").exists():
            utf8_print(link(main_root / ".cache", ROOT / ".cache"))
    if args.check:
        res = subprocess.run([sys.executable, str(ROOT / "tools" / "check.py"), "example-even-product"], cwd=ROOT)
        return res.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
