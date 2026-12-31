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
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, family, lean_name  # noqa: E402
from claim import claim_is_live  # noqa: E402
import messages as board  # noqa: E402
import controls  # noqa: E402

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
    (r"^ops/MESSAGES\.md$", "messages"),  # only replies and closes by the addressee (check_messages)
]
MAX_BYTES = 1_000_000
MAX_LIVE_CLAIMS = controls.MAX_LIVE_CLAIMS  # per person (people/<login>.json max_claims can lower it)
# Every new result comes with its write-up, results/<id>.md, with these sections (AGENTS.md step 6).
FRESHNESS_MARK = "freshness check:"  # tools/freshness.py MARK: the line session.py end writes into problem.md
RESULT_SECTIONS = ("## The statement in plain English", "## The idea", "## What the AI did",
                   "## How it was checked")
FACTORY_URL = "github.com/yigitefeoktar/maths-factory"
PERSON_FIELDS = {"login", "name", "families", "public_repo", "added"}
FAMILIES = {"claude", "openai", "google"}
CLAIM_FIELDS = {"claimed_by", "claimed_at", "updated"}
SCORE_FIELDS = ("score_obscurity", "score_small", "score_speed", "score_penalty")
STATEMENT_FIELDS = {"statement", "statement_sha256", "statement_author", "statement_author_person",
                    "statement_reviewer", "statement_reviewer_person"}
FAMILY_PREFIX = {"Claude": "claude", "Openai": "openai", "Google": "google"}
# Lean can run code while compiling a file, so no Lean file (Statement.lean included) may contain
# a way to do that. Two independent layers, both applied to the code with comments removed
# (strings are kept, so a string can't hide code); a file is rejected if either layer finds
# anything. check.py adds the proof-only rules (sorry, axiom, ...).
# Layer 1: every command, term or attribute that runs code while compiling.
# `#` commands of Lean and Mathlib (token table of Mathlib v4.38.0-rc2; regenerate it when Mathlib
# is updated). `#[` and `#v[` (array literals) and `#s` (Finset.card) are fine.
HASH_COMMANDS = sorted([
    '#adaptation_note', '#aesop_rules', '#aesop_stats', '#allow_unused_tactic', '#check',
    "#check'", '#check_assertions', '#check_failure', '#check_simp', '#check_tactic',
    '#check_tactic_failure', '#clear_deprecations', '#clear_do', '#click_suggestions', '#conv',
    '#count_heartbeats', '#count_heartbeats!', '#defeq_abuse', '#deprecate', '#discr_tree_key',
    '#discr_tree_simp_key', '#dlmf_tags', '#do', '#do!', '#do_meta', '#do_meta!',
    '#dump_async_env_state', '#eval', '#eval!', '#exit', '#explode', '#find', '#find_home',
    '#find_syntax', '#grind_lint', '#guard', '#guard_expr', '#guard_msgs', '#guard_panic', '#help',
    '#html', '#import_bumps', '#import_diff', '#import_path', '#info_trees', '#instances',
    '#kerodon_tags', '#leansearch', '#lint', '#list_linters', '#lmfdb_tags', '#long_instances',
    '#long_names', '#loogle', '#min_imports', '#norm_imports', '#norm_num', '#oeis_tags', '#parse',
    '#pibase_tags', '#print', '#print_fun_prop_theorems', '#pull', '#push', '#push_discr_tree',
    '#reduce', '#redundant_imports', '#reset_min_imports', '#rw??', '#sample', '#search',
    '#show_deprecated_modules', '#show_imports', '#show_kind', '#show_unused', '#simp',
    '#stacks_tags', '#statesearch', '#string_diagram', '#synth', '#test', '#time',
    '#trans_imports', '#unfold?', '#version', '#whats_new', '#where', '#whnf', '#whnfR', '#widget',
    '#wikidata_tags', '#with_exporting',
], key=len, reverse=True)
RUNS_CODE = re.compile(
    r"(?<![\w'])(run_cmd|run_elab|run_meta|run_tac|by_elab|elab\w*|macro\w*|meta|syntax|declare_\w+|register_\w+|initialize\w*|"
    r"builtin_\w+|\w*simproc\w*|cbv_\w+|test_extern|tactic_extension|show_term_elab|def_eval_config_item|"
    r"set_library_suggestions|implemented_by|extern|export|native\w*|unsafe\w*|ofReduceBool|addDecl|"
    r"skipKernelTC|debug\.\w+)(?![\w'])")
# Attributes that only register a theorem or change unfolding; any other attribute could run code.
SAFE_ATTRIBUTES = {"simp", "reducible", "irreducible", "semireducible", "inline", "noinline", "instance",
                   "ext", "norm_cast", "push_cast", "gcongr", "elab_as_elim", "nolint", "deprecated",
                   "inherit_doc", "simps", "to_additive", "default_instance", "mono", "fun_prop",
                   "continuity", "measurability", "bound", "symm", "refl", "trans", "specialize",
                   "match_pattern", "coe", "grind", "induction_eliminator", "cases_eliminator"}
# Layer 2: the names any harmful code needs (files, processes, the environment, metaprogramming).
SYSTEM_NAMES = re.compile(
    r"(?<![\w'])(IO|EIO|BaseIO|ST|Lean|Lake|System|Std\.Internal|MetaM|TacticM|TermElabM|CommandElabM|"
    r"CoreM|Elab|Meta|Syntax|evalConst|dbg_trace|dbgTrace\w*|Process|FS|getEnv)(?![\w'])")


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


def lean_code(src: str) -> str | None:
    """The source with comments removed, read the way Lean reads it: block comments nest, and
    comment markers inside strings and character literals don't count. Strings are kept.
    None when the file can't be read safely (an unterminated comment or string, or an
    interpolated string such as s!"...{e}...", whose braces hold code)."""
    out, i, n = [], 0, len(src)
    while i < n:
        if src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            out.append(" ")
        elif src.startswith("/-", i):
            depth, j = 1, i + 2
            while j < n and depth:
                if src.startswith("/-", j):
                    depth, j = depth + 1, j + 2
                elif src.startswith("-/", j):
                    depth, j = depth - 1, j + 2
                else:
                    j += 1
            if depth:
                return None
            out.append(" ")
            i = j
        elif src[i] == '"':
            if i and src[i - 1] == "!":
                return None
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            if j >= n:
                return None
            out.append(src[i:j + 1])
            i = j + 1
        elif src[i] == "'" and (i == 0 or not (src[i - 1].isalnum() or src[i - 1] in "_'!?")):
            m = re.match(r"'(\\(x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|.)|[^\\'\n])'", src[i:])
            k = len(m.group(0)) if m else 1
            out.append(src[i:i + k])
            i += k
        else:
            out.append(src[i])
            i += 1
    return "".join(out)


def strip_comments(src: str) -> str:
    return lean_code(src) or ""


def attributes(code: str) -> list[str]:
    """The attribute names in every @[...] and attribute [...] of the code."""
    names = []
    for m in re.finditer(r"(@\[|\battribute\s*\[)", code):
        depth, j = 1, m.end()
        while j < len(code) and depth:
            depth += {"[": 1, "]": -1}.get(code[j], 0)
            j += 1
        body, part, d = code[m.end():j - 1], "", 0
        for ch in body + ",":
            if ch == "," and d == 0:
                words = re.findall(r"[^\s()\[\]]+", part)
                while words and words[0] in ("local", "scoped", "-"):
                    words = words[1:]
                names.append(words[0].lstrip("-") if words else "")
                part = ""
                continue
            d += {"(": 1, "[": 1, ")": -1, "]": -1}.get(ch, 0)
            part += ch
    return names


def unsafe_lean(src: str) -> list[str]:
    """What in this Lean file could run code while it compiles; empty if nothing."""
    code = lean_code(src)
    if code is None:
        return ["an unterminated comment or string, or an interpolated string"]
    found = []
    for m in re.finditer("#", code):
        tok = next((h for h in HASH_COMMANDS if code.startswith(h, m.start())), None)
        if tok:
            found.append(tok)
    found += [m.group(1) for m in RUNS_CODE.finditer(code)]
    found += [f"@[{a}]" for a in attributes(code) if a not in SAFE_ATTRIBUTES]
    found += [m.group(1) for m in SYSTEM_NAMES.finditer(code)]
    return sorted(set(found))


def person(rev: str, login: str) -> dict | None:
    """people/<login>.json on `rev`, or None when that person isn't registered."""
    text = show(rev, f"people/{login}.json")
    if text is None:
        return None
    try:
        d = json.loads(text)
    except ValueError:
        return {}
    return d if isinstance(d, dict) else {}


def trusted(p: dict | None) -> bool:
    return bool(p) and (p.get("owner") is True or p.get("trusted") is True)


def repo_problem(repo: str) -> str:
    """'' if `repo` is a public GitHub repo whose README links to the factory, else what's wrong.
    Tests set MF_GATE_REPOS to a JSON file {repo: {"visibility": ..., "readme": ...}}."""
    fake = os.environ.get("MF_GATE_REPOS")
    if fake:
        info = json.loads(Path(fake).read_text(encoding="utf-8")).get(repo)
        vis, readme = (info or {}).get("visibility"), (info or {}).get("readme", "")
    else:
        r = subprocess.run(["gh", "api", f"repos/{repo}", "--jq", ".visibility"], capture_output=True, text=True,
                           stdin=subprocess.DEVNULL)
        vis = r.stdout.strip() if r.returncode == 0 else None
        r = subprocess.run(["gh", "api", f"repos/{repo}/readme", "-H", "Accept: application/vnd.github.raw"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
        readme = r.stdout if r.returncode == 0 else ""
    if vis is None:
        return f"the results repo `{repo}` doesn't exist (create it first: docs/ONBOARDING.md, step 5)"
    if vis != "public":
        return f"the results repo `{repo}` must be public"
    if FACTORY_URL not in readme:
        return f"the README of `{repo}` must link to https://{FACTORY_URL}"
    return ""


class Gate:
    def __init__(self, main: str, head: str, author: str):
        self.main, self.head, self.author = main, head, author
        self.reasons: list[str] = []
        self.build: list[str] = []

    def no(self, msg: str) -> None:
        self.reasons.append(msg)

    def run(self) -> dict:
        main_sha = git("rev-parse", self.main).strip()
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
        self.me = person(main_sha, self.author)
        if self.me is None:
            self.check_registration(changes)
            return self.verdict(tree, main_sha)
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
            if kind == "messages":
                self.check_messages()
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

    def check_registration(self, changes: list) -> None:
        """Someone not yet registered may open one pull request that adds only their own
        people/<login>.json; it is merged when their public results repo links to the factory."""
        own = f"people/{self.author}.json"
        if [(c[0], c[-1]) for c in changes] != [("A", own)]:
            self.no(f"`{self.author}` is not registered yet. First open a pull request that only adds `{own}` "
                    "(tools/register.py, docs/ONBOARDING.md step 6); after it merges, your workers' pull requests are accepted")
            return
        try:
            d = json.loads(show(self.R, own) or "")
        except ValueError:
            self.no(f"`{own}` is not valid JSON")
            return
        if not isinstance(d, dict):
            self.no(f"`{own}` must be a JSON object")
            return
        extra = set(d) - PERSON_FIELDS
        if extra:
            self.no(f"`{own}` may only have the fields {', '.join(sorted(PERSON_FIELDS))} "
                    f"(not {', '.join(sorted(extra))}; `trusted` and `owner` are set by the owner)")
        if d.get("login") != self.author:
            self.no(f"`{own}`: login must be `{self.author}`")
        if not isinstance(d.get("name"), str) or not d["name"].strip() or len(d["name"]) > 100:
            self.no(f"`{own}`: name must be the name you want to be credited as")
        fams = d.get("families")
        if not isinstance(fams, list) or not fams or not set(fams) <= FAMILIES:
            self.no(f"`{own}`: families must list one or more of {', '.join(sorted(FAMILIES))}")
        repo = d.get("public_repo")
        if not isinstance(repo, str) or not re.fullmatch(rf"{re.escape(self.author)}/[A-Za-z0-9._-]+", repo):
            self.no(f"`{own}`: public_repo must be `{self.author}/<name>`, your public results repo")
            return
        problem = repo_problem(repo)
        if problem:
            self.no(f"`{own}`: {problem}")

    def live_claims(self, skip: str) -> int:
        """How many problems the author holds a live claim on, on main (other than `skip`)."""
        out = git("grep", "-l", "-E", f"^claimed_by: {re.escape(self.author)} \\|", self.M, "--", "problems/*/problem.md",
                  ok=(0, 1))
        n = 0
        for line in out.splitlines():
            path = line.split(":", 1)[1]
            if path != f"problems/{skip}/problem.md" and claim_is_live((front_matter(show(self.M, path)) or {}).get("claimed_at", "")):
                n += 1
        return n

    def check_claim_cap(self, pid: str) -> None:
        cap = controls.claim_cap(self.me)
        n = self.live_claims(pid)
        if n >= cap:
            self.no(f"{pid}: `{self.author}` already holds {n} live claims (at most {cap}); "
                    "finish or release one first")

    def owner(self) -> bool:
        return (self.me or {}).get("owner") is True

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

    def check_messages(self) -> None:
        """ops/MESSAGES.md: the owner writes messages; anyone else may only answer, take and close their own."""
        before, after = show(self.M, board.PATH) or "", show(self.R, board.PATH) or ""
        if self.owner():
            return
        pre0, old = board.parse(before)
        pre1, new = board.parse(after)
        P = f"`{board.PATH}`"
        if pre0 != pre1:
            self.no(f"{P}: only the owner changes the text above the messages")
        if [m["id"] for m in old] != [m["id"] for m in new]:
            self.no(f"{P}: only the owner adds, removes or reorders messages")
            return
        me = self.author.lower()
        for o, n in zip(old, new):
            mid = o["id"]
            if (o["date"], o["to"], o["options_line"], o["body"]) != (n["date"], n["to"], n["options_line"], n["body"]):
                self.no(f"{P} {mid}: only the owner edits a message")
            if n["bad"]:
                self.no(f"{P} {mid}: lines after a reply must be replies "
                        "(`> reply from <login>, <date>: <text>`; use `session.py end --reply`)")
            if n["log"][:len(o["log"])] != o["log"]:
                self.no(f"{P} {mid}: earlier replies must stay as they are")
                continue
            added = n["log"][len(o["log"]):]
            mine = o["who"].lower() == me
            takes = [x for x in (board.TAKE.match(line) for line in added) if x]
            for line in added:
                r = board.REPLY.match(line)
                if r:
                    if not board.addressed_to_person(o, self.author):
                        self.no(f"{P} {mid}: it is for {o['to']}; only they answer it")
                    if r.group("who").lower() != me:
                        self.no(f"{P} {mid}: a reply must be signed `{self.author}`")
                    if board.leak(line):
                        self.no(f"{P} {mid}: the reply contains {board.leak(line)}. Replies are public: leave it out")
            if takes:
                if len(takes) > 1 or takes[0].group("who").lower() != me:
                    self.no(f"{P} {mid}: take it once, signed `{self.author}/<worker>`")
                if not mine or o["options"]["standing"]:
                    self.no(f"{P} {mid}: only a one-off message to you can be taken")
                elif board.live_take(o):
                    held = board.live_take(o)
                    self.no(f"{P} {mid}: already taken by {held.group('who')}/{held.group('worker')}")
            if o["status"] != n["status"]:
                why = "" if (o["status"], n["status"]) == ("open", "done") else "only the owner opens a message again"
                why = why or board.close_refused(n, self.author)
                if why:
                    self.no(f"{P} {mid}: {why}")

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
        if changed & controls.ASSIGN_FIELDS and not self.owner():
            self.no(f"{pid}: only the owner assigns problems (assigned_to, assigned_until)")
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
                if not (live and holder == self.author):
                    self.check_claim_cap(pid)
                    _, new_model = claim_parts(pr.get("claimed_by", ""))
                    why = controls.why_not(self.me, self.author, controls.claim_type(pm, new_model), pid, pm)
                    if why:
                        self.no(f"{pid}: {why}")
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
        if changed & (set(SCORE_FIELDS) | {"priority"}):
            self.check_scores(pid, pr)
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
            page = show(self.R, f"results/{pid}.md") or ""
            lines = {line.rstrip() for line in page.splitlines()}
            missing = [s for s in RESULT_SECTIONS if s not in lines]
            if not page.strip():
                self.no(f"{pid}: a new result needs its write-up `results/{pid}.md` in the same pull request "
                        f"(AGENTS.md step 6), with the sections: " + "; ".join(f"`{s}`" for s in RESULT_SECTIONS))
            elif missing:
                self.no(f"{pid}: `results/{pid}.md` is missing the section(s) " + "; ".join(f"`{s}`" for s in missing))
            marks = [(show(ref, f"problems/{pid}/problem.md") or "").count(FRESHNESS_MARK) for ref in (self.M, self.R)]
            if marks[1] <= marks[0]:
                self.no(f"{pid}: a new result needs the freshness check's record (a `{FRESHNESS_MARK}` line in "
                        f"problems/{pid}/problem.md). Update your copy of the tools (`git pull` on main), then run "
                        "`python tools/session.py end` again: it runs tools/freshness.py, a GitHub search for earlier "
                        "proofs, and writes that line")
            self.build.append(pid)
        if "result" in kinds and pr.get("status") not in ("solved", "disproved"):
            self.no(f"{pid}: results/{pid}.md is only for a verified result")

    def check_lock(self, pid: str, pm: dict, pr: dict, statement_changed: bool) -> None:
        author, reviewer = pr.get("statement_author", ""), pr.get("statement_reviewer", "")
        if statement_changed:
            self.no(f"{pid}: lock a statement exactly as it is on main; don't edit it in the same pull request")
        if pr.get("statement_reviewer_person") != self.author:
            self.no(f"{pid}: statement_reviewer_person must be `{self.author}`")
        if not trusted(self.me):
            self.no(f"{pid}: only trusted people's agents lock statements (`trusted` in people/<login>.json, "
                    "set by the owner); a trusted reviewer will check this draft")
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

    def check_scores(self, pid: str, pr: dict) -> None:
        """Scores are 0-3 and priority is exactly obscurity + small + speed - penalty
        (docs/problem-selection.md), so nobody can push a problem to the front of everyone's queue."""
        try:
            s = [int(str(pr.get(k, "")).strip()) for k in SCORE_FIELDS]
            prio = int(str(pr.get("priority", "")).strip())
        except ValueError:
            self.no(f"{pid}: {', '.join(SCORE_FIELDS)} and priority must be whole numbers")
            return
        if any(not 0 <= v <= 3 for v in s):
            self.no(f"{pid}: each score must be 0-3 (docs/problem-selection.md)")
        elif prio != s[0] + s[1] + s[2] - s[3]:
            self.no(f"{pid}: priority must be obscurity + small + speed - penalty = {s[0] + s[1] + s[2] - s[3]}, not {prio}")

    def check_new_problem(self, pid: str, pr: dict) -> None:
        self.check_scores(pid, pr)
        why = controls.why_not(self.me, self.author, "scout", pid)
        if why:
            self.no(f"{pid}: {why}")
        if any(pr.get(k) for k in controls.ASSIGN_FIELDS) and not self.owner():
            self.no(f"{pid}: only the owner assigns problems (assigned_to, assigned_until)")
        if pr.get("status") != "untried":
            self.no(f"{pid}: a new problem starts as `untried`")
        if pr.get("statement") not in ("missing", "draft", ""):
            self.no(f"{pid}: a new problem's statement starts as missing or draft")
        if pr.get("statement") == "draft" and pr.get("statement_author_person") != self.author:
            self.no(f"{pid}: statement_author_person must be `{self.author}`")
        holder, _ = claim_parts(pr.get("claimed_by", ""))
        if pr.get("claimed_by") and holder != self.author:
            self.no(f"{pid}: a new problem may only be claimed by its author")
        if pr.get("claimed_by") and holder == self.author:
            self.check_claim_cap(pid)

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
