"""Search GitHub and Zenodo for work on a problem done elsewhere: the freshness check that tools run for you.

  python tools/freshness.py <problem id> [<problem id> ...]

For an OEIS problem (id `oeis-A123456`) it runs a signed-in GitHub code search for the A-number
together with the word "oeis", a search of Lean files, direct checks of the Left to Solve and
agentic-conjectures repositories, a search of local copies of the proof repos that GitHub's code
search does not index (UNINDEXED below; kept in ~/.cache/maths-factory/sources, refreshed every
6 hours), and a Zenodo search. It prints every hit outside this factory and its people's results
repos. A hit is not proof that the problem is settled: open each one and read it.

Exit status: 0 the search ran (with or without hits), 2 the search could not run (sign in with
`gh auth login`; code search needs a login; the copies need git and the network).

Why this exists: on 2026-12-29 oeis-A392203 was solved here although two Lean proofs were
already on GitHub (TrureTuring 2026-09-24, lean4human 2026-12-10). The written instructions
asked for this search, but the sessions skipped it. `session.py end` and `new_problem.py` now
run it, and the merge gate wants its record on every new result (docs/architecture.md, 23).
On 2026-12-30 a sweep of every published result found 21 more proved elsewhere first. Code search
had missed several because it does not index some repos at all (markprizmic1-source, joaquinkeonimenendez-ops),
and others were only on Zenodo: hence the local copies and the Zenodo search.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, utf8_print  # noqa: E402
from gate import FRESHNESS_MARK  # noqa: E402
from prflow import GH  # noqa: E402  (tests point it at a stand-in)

FACTORY = "yigitefeoktar/maths-factory"
# Repos that hold this factory's own results (copies of our proofs, not earlier work).
OWN_RESULTS = {"yigitefeoktar/lean-verified-conjectures"}
# Names its Lean files by topic, not A-number: its Lean hits are kept even without the number in the path.
PROOF_SOURCES = {"the-omega-institute/trureturing"}
# Programs that compute a sequence prove nothing about it.
PROGRAM_EXT = {".py", ".gp", ".asm", ".m", ".nb", ".sage", ".mpl", ".g", ".hs", ".c", ".cpp", ".java",
               ".js", ".ts", ".rb", ".jl", ".pl", ".mma", ".maple", ".magma", ".rs", ".go"}
# Proof repos that GitHub code search does not index (tested 2026-12-30 with `gh search code oeis
# --repo <repo>`, which returned nothing). Add a repo here when you find another one.
UNINDEXED = ["markprizmic1-source/oeis-conjecture-proofs", "joaquinkeonimenendez-ops/oeis-conjecture-proofs",
             "1khvled/oeis-conjectures-lean"]
# dvgyl/oeis-proofs was removed from GitHub by 2026-12-31 (issue #176). A repo that disappears is
# reported and skipped (its saved copy, if any, is still searched); it doesn't stop the search.
NOTES: list[str] = []  # printed after the hits
CACHE = Path(os.environ.get("MF_SOURCES_CACHE") or Path.home() / ".cache" / "maths-factory" / "sources")
REFRESH_SECONDS = 6 * 3600
ZENODO = "https://zenodo.org/api/records"
# With a stand-in for gh (the tests), the other network sources are skipped too.
OFFLINE = bool(os.environ.get("MF_GH"))
MARK = FRESHNESS_MARK  # session.py writes this into problem.md; the gate looks for it


class Unavailable(Exception):
    """The GitHub search could not run."""


def a_number(pid: str) -> str | None:
    m = re.fullmatch(r"oeis-(A\d{6})", pid)
    return m.group(1) if m else None


def own_repos() -> set[str]:
    out = {FACTORY} | OWN_RESULTS
    for f in (ROOT / "people").glob("*.json"):
        try:
            repo = json.loads(f.read_text(encoding="utf-8")).get("public_repo")
        except (OSError, ValueError):
            continue
        if repo:
            out.add(repo.lower())
    return {r.lower() for r in out}


def gh(*args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run([*GH, *args], capture_output=True, text=True, encoding="utf-8", timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise Unavailable(f"`gh` could not run: {e}") from e


def code_search(query: str) -> list[dict]:
    r = gh("search", "code", *query.split(), "--limit", "100", "--json", "repository,path,url")
    if r.returncode != 0:
        raise Unavailable(f"GitHub code search failed ({(r.stderr or r.stdout).strip()[:300]}). "
                          "Sign in with `gh auth login`: code search needs a login.")
    return [{"repo": h["repository"]["nameWithOwner"], "path": h["path"], "url": h["url"]}
            for h in json.loads(r.stdout or "[]")]


def exists(api_path: str) -> bool:
    return gh("api", api_path, "--silent").returncode == 0


def git(*args: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=600)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise Unavailable(f"`git` could not run: {e}") from e


def local_copy(repo: str) -> Path | None:
    """A shallow copy of `repo` in CACHE, fetched again when older than REFRESH_SECONDS."""
    d = CACHE / repo.replace("/", "__")
    stamp = d / ".git" / "mf-fetched"
    if (d / ".git").is_dir():
        if stamp.exists() and time.time() - stamp.stat().st_mtime < REFRESH_SECONDS:
            return d
        r = git("fetch", "-q", "--depth", "1", "origin", "HEAD", cwd=d)
        if r.returncode == 0:
            r = git("reset", "-q", "--hard", "FETCH_HEAD", cwd=d)
    else:
        d.parent.mkdir(parents=True, exist_ok=True)
        r = git("clone", "-q", "--depth", "1", "--filter=blob:limit=2m", f"https://github.com/{repo}", str(d))
    if r.returncode != 0:
        err = (r.stderr or r.stdout).strip()
        if "not found" not in err.lower():
            raise Unavailable(f"could not fetch a copy of {repo}: {err[:300]}")
        if (d / ".git").is_dir():
            NOTES.append(f"{repo} is no longer on GitHub; searched the saved copy from before.")
            return d
        NOTES.append(f"{repo} is no longer on GitHub and there is no saved copy; skipped.")
        return None
    stamp.write_text(time.strftime("%Y-%m-%dT%H:%M:%S"), encoding="utf-8")
    return d


def unindexed_hits(a: str) -> list[dict]:
    out = []
    for repo in UNINDEXED:
        d = local_copy(repo)
        if d is None:
            continue
        head = git("rev-parse", "HEAD", cwd=d).stdout.strip()
        r = git("grep", "-I", "-i", "-l", "-w", a, cwd=d)
        for path in r.stdout.splitlines():
            if Path(path).suffix.lower() in PROGRAM_EXT:
                continue
            out.append({"repo": repo, "path": path,
                        "url": f"https://github.com/{repo}/blob/{head}/{urllib.parse.quote(path)}"})
    return out


def zenodo_hits(a: str, mine: set[str]) -> list[dict]:
    url = f"{ZENODO}?q={urllib.parse.quote(chr(34) + a + chr(34))}&size=25"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "maths-factory-freshness"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.load(resp)
            break
        except Exception as e:  # noqa: BLE001  (429s and network errors)
            if attempt == 3:
                raise Unavailable(f"the Zenodo search failed ({e})") from e
            time.sleep(5 * (attempt + 1))
    out = []
    for rec in data.get("hits", {}).get("hits", []):
        text = json.dumps(rec).lower()
        if any(f"github.com/{r}" in text for r in mine):
            continue  # an archive of our own results
        title = rec.get("metadata", {}).get("title", "")
        out.append({"repo": "zenodo.org", "path": f"{rec.get('created', '')[:10]} {title}",
                    "url": rec.get("links", {}).get("self_html", "")})
    return out


def search(pid: str) -> list[dict]:
    """Hits outside the factory for an OEIS problem, newest checks first. [] for other sources."""
    a = a_number(pid)
    if not a:
        return []
    num = a[1:]
    mine = own_repos()
    hits: dict[str, dict] = {}
    for h in code_search(f"{a} oeis"):
        if Path(h["path"]).suffix.lower() not in PROGRAM_EXT:
            hits.setdefault(h["url"], h)
    for h in code_search(f"{a} extension:lean"):
        if num in (h["repo"] + "/" + h["path"]).lower() or h["repo"].lower() in PROOF_SOURCES:
            hits.setdefault(h["url"], h)
    low = f"oeis-a{num}"
    for repo, path in (("lefttosolve2/open-math-agents", f"proofs/{low}.lean"),
                       ("lefttosolve2/open-math-agents", f"statements/{low}.lean"),
                       ("umaia1234/agentic-conjectures", f"problems/{low}")):
        if exists(f"repos/{repo}/contents/{path}"):
            url = f"https://github.com/{repo}/blob/main/{path}"
            hits.setdefault(url, {"repo": repo, "path": path, "url": url})
    if not OFFLINE:
        for h in unindexed_hits(a) + zenodo_hits(a, mine):
            hits.setdefault(h["url"], h)
    return sorted((h for h in hits.values() if h["repo"].lower() not in mine and not h["repo"].lower().endswith("/maths-factory")),
                  key=lambda h: (h["repo"], h["path"]))


def summary(pid: str, hits: list[dict]) -> str:
    """One line for problem.md (starts with MARK, which the gate looks for)."""
    a = a_number(pid)
    if not a:
        return f"{MARK} no automated GitHub search for this source; checked by hand (docs/problem-selection.md)."
    if not hits:
        return f"{MARK} the search of GitHub, unindexed proof repos and Zenodo for {a} found nothing outside the factory."
    repos = sorted({h["repo"] for h in hits})
    return f"{MARK} the search of GitHub, unindexed proof repos and Zenodo for {a} found {len(hits)} hit(s) in {', '.join(repos)}; reviewed:"


def main() -> int:
    if len(sys.argv) < 2:
        utf8_print(__doc__)
        return 1
    status = 0
    for pid in sys.argv[1:]:
        try:
            hits = search(pid)
        except Unavailable as e:
            utf8_print(f"{pid}: {e}")
            return 2
        if not a_number(pid):
            utf8_print(f"{pid}: not an OEIS problem; no automated search. Do the checks in docs/problem-selection.md by hand.")
            continue
        utf8_print(f"{pid}: {len(hits)} hit(s) outside the factory" + (":" if hits else "."))
        for h in hits:
            utf8_print(f"  {h['repo']}  {h['path']}\n    {h['url']}")
        for n in dict.fromkeys(NOTES):
            utf8_print(f"  note: {n}")
        NOTES.clear()
    return status


if __name__ == "__main__":
    sys.exit(main())
