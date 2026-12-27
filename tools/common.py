"""Shared helpers for Maths Factory tools. Standard library only."""

from __future__ import annotations

import datetime as _dt
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / "problems"
LEAN_ROOT = ROOT / "MathsFactory"
CACHE = ROOT / ".cache"

# Field order used when writing problem.md front matter.
FIELDS = [
    "id",
    "title",
    "kind",
    "status",
    "priority",
    "score_obscurity",
    "score_small",
    "score_speed",
    "score_penalty",
    "source",
    "source_url",
    "upstream",
    "upstream_theorem",
    "lean_module",
    "answer",
    "statement",
    "statement_sha256",
    "statement_author",
    "statement_author_person",
    "statement_reviewer",
    "statement_reviewer_person",
    "solver",
    "solver_person",
    "claimed_by",
    "claimed_at",
    "verified_at",
    "updated",
]

KINDS = {"open", "example"}
STATUSES = {
    "untried",          # nobody has worked on it yet
    "promising",        # a session found real partial progress
    "stuck",            # serious attempts, no progress; may retry with a new model
    "too-hard",         # screening says this needs ideas far beyond current reach
    "already-solved",   # found solved in the literature / elsewhere
    "solved",           # Lean-verified proof of Claim (tools/check.py passes)
    "disproved",        # Lean-verified proof of the negation of Claim
    "statement-disputed",  # someone believes the locked statement is wrong
}
STATEMENT_STATES = {"missing", "draft", "rejected", "locked"}
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
CLAIM_TTL_HOURS = 24


FAMILIES = {
    "claude": ["claude", "opus", "sonnet", "haiku", "fable", "anthropic"],
    "openai": ["gpt", "codex", "openai", "astra", "sol", "terra", "luna", "o3", "o4", "o5"],
    "google": ["gemini", "google", "deepmind"],
    "human": ["human", "yigit", "user"],
}


def family(model: str) -> str:
    """Model family used for blind-first separation and cross-family review."""
    low = model.lower()
    for fam, keys in FAMILIES.items():
        if any(k in low for k in keys):
            return fam
    return re.sub(r"[^a-z0-9]+", "-", low).strip("-") or "other"


def utf8_print(*args: object) -> None:
    text = " ".join(str(a) for a in args)
    sys.stdout.buffer.write((text + "\n").encode("utf-8", "replace"))
    sys.stdout.flush()


def now_iso() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def today() -> str:
    return _dt.date.today().isoformat()


def parse_iso(s: str) -> _dt.datetime | None:
    if not s:
        return None
    try:
        return _dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def lean_name(problem_id: str) -> str:
    """erdos-969 -> Erdos969, oeis-A063880 -> OeisA063880."""
    return "".join(part[:1].upper() + part[1:] for part in re.split(r"[-_]", problem_id) if part)


def read_text(path: Path) -> str:
    data = path.read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    return data.decode("utf-8").replace("\r\n", "\n")


def write_text(path: Path, text: str) -> None:
    """Write UTF-8 without BOM and with LF line endings (Lean rejects a BOM)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.replace("\r\n", "\n").encode("utf-8"))


def has_bom(path: Path) -> bool:
    with path.open("rb") as f:
        return f.read(3) == b"\xef\xbb\xbf"


def sha256_normalized(path: Path) -> str:
    return hashlib.sha256(read_text(path).encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- problem.md

class Problem:
    def __init__(self, path: Path, meta: dict[str, str], body: str):
        self.path = path
        self.meta = meta
        self.body = body

    @property
    def id(self) -> str:
        return self.meta.get("id", self.path.parent.name)

    @property
    def dir(self) -> Path:
        return self.path.parent

    @property
    def lean_dir(self) -> Path:
        return LEAN_ROOT / lean_name(self.id)

    @property
    def module(self) -> str:
        return self.meta.get("lean_module") or f"MathsFactory.{lean_name(self.id)}"

    @property
    def statement_file(self) -> Path:
        return self.lean_dir / "Statement.lean"

    @property
    def proof_file(self) -> Path:
        return self.lean_dir / "Proof.lean"

    def get(self, key: str, default: str = "") -> str:
        return self.meta.get(key, default) or default

    def save(self) -> None:
        self.meta["updated"] = today()
        lines = ["---"]
        keys = FIELDS + [k for k in self.meta if k not in FIELDS]
        for k in keys:
            if k in self.meta:
                v = self.meta[k]
                lines.append(f"{k}: {v}" if v != "" else f"{k}:")
        lines.append("---")
        write_text(self.path, "\n".join(lines) + "\n" + self.body.lstrip("\n"))


def parse_problem(path: Path) -> Problem:
    text = read_text(path)
    meta: dict[str, str] = {}
    body = text
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            header = text[4:end]
            body = text[end + 4:]
            for line in header.split("\n"):
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                if ":" not in line:
                    continue
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    return Problem(path, meta, body)


def load_problem(problem_id: str) -> Problem:
    path = PROBLEMS / problem_id / "problem.md"
    if not path.exists():
        raise SystemExit(f"No such problem: {problem_id} (expected {path.relative_to(ROOT)})")
    return parse_problem(path)


def all_problems() -> list[Problem]:
    return [parse_problem(p) for p in sorted(PROBLEMS.glob("*/problem.md"))]


# ---------------------------------------------------------------- Lean

def lake_exe() -> str:
    found = shutil.which("lake")
    if found:
        return found
    candidate = Path.home() / ".elan" / "bin" / ("lake.exe" if os.name == "nt" else "lake")
    if candidate.exists():
        return str(candidate)
    raise SystemExit("Could not find `lake`. Install Lean with elan (see docs/setup.md).")


def run(cmd: list[str], timeout: int = 3600) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    elan_bin = str(Path.home() / ".elan" / "bin")
    env["PATH"] = elan_bin + os.pathsep + env.get("PATH", "")
    try:
        return subprocess.run(
            cmd, cwd=ROOT, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL,
            encoding="utf-8", errors="replace", timeout=timeout,
        )
    except subprocess.TimeoutExpired as e:
        out = e.stdout if isinstance(e.stdout, str) else (e.stdout or b"").decode("utf-8", "replace")
        return subprocess.CompletedProcess(cmd, 124, out, f"\nTIMEOUT after {timeout}s: {' '.join(cmd)}")
