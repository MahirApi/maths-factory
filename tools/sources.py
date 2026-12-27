"""Download / update the upstream problem sources into .cache/ (not committed).

- formal-conjectures (Google DeepMind, Apache-2.0): Lean statements of open problems.
- erdosproblems (Terence Tao's community database): status of every Erdős problem.

Usage:
  python tools/sources.py           clone or update both
"""

from __future__ import annotations

import re
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CACHE, utf8_print  # noqa: E402

FC_URL = "https://github.com/google-deepmind/formal-conjectures.git"
FC_DIR = CACHE / "formal-conjectures"
ERDOS_URL = "https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml"
ERDOS_FILE = CACHE / "erdosproblems" / "problems.yaml"


def update() -> None:
    CACHE.mkdir(exist_ok=True)
    if (FC_DIR / ".git").exists():
        subprocess.run(["git", "-C", str(FC_DIR), "pull", "-q", "--depth", "1"], check=True)
    else:
        subprocess.run(["git", "clone", "-q", "--depth", "1", FC_URL, str(FC_DIR)], check=True)
    ERDOS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(ERDOS_URL, timeout=60) as r:
        ERDOS_FILE.write_bytes(r.read())
    utf8_print(f"formal-conjectures @ {fc_commit()}; erdos database updated")


def fc_commit() -> str:
    res = subprocess.run(["git", "-C", str(FC_DIR), "log", "-1", "--format=%h %cs"],
                         capture_output=True, text=True)
    return res.stdout.strip()


def ensure() -> None:
    if not (FC_DIR / ".git").exists() or not ERDOS_FILE.exists():
        update()


def erdos_records() -> dict[int, dict]:
    """Tiny parser for the fields we need from problems.yaml (avoids needing PyYAML)."""
    ensure()
    text = ERDOS_FILE.read_text(encoding="utf-8")
    out: dict[int, dict] = {}
    for block in re.split(r"\n(?=- number:)", text):
        m = re.search(r'- number:\s*"?(\d+)"?', block)
        if not m:
            continue
        rec: dict = {"number": int(m.group(1))}
        s = re.search(r'\n  status:\s*\n\s+state:\s*"([^"]*)"(?:\s*\n\s+last_update:\s*"([^"]*)")?', block)
        rec["status"] = s.group(1) if s else ""
        rec["status_updated"] = (s.group(2) or "") if s else ""
        pz = re.search(r'\n  prize:\s*"([^"]*)"', block)
        rec["prize"] = pz.group(1) if pz else "no"
        fp = re.search(r"\n  forum:\s*\n\s+posts:\s*(\d+)", block)
        rec["forum_posts"] = int(fp.group(1)) if fp else 0
        tg = re.search(r"\n  tags:\s*\[(.*?)\]", block, re.S)
        rec["tags"] = [t.strip().strip('"') for t in tg.group(1).split(",")] if tg else []
        out[rec["number"]] = rec
    return out


if __name__ == "__main__":
    update()
