"""Regression test for the merge gate (tools/gate.py). Spends no tokens and touches no remote.

  python tests/test_gate.py

Clones this repo into a temporary folder, copies in the working tools/ (so uncommitted changes
are tested too), and checks that each made-up pull request gets the verdict the rules in
docs/collaboration.md require. Exit code 0 when every case is as expected.
"""
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
TMP = Path(tempfile.mkdtemp(prefix="gate-test-"))
R = TMP / "repo"
subprocess.run(["git", "clone", "-q", "--local", "--no-hardlinks", str(SRC), str(R)], check=True)
for f in (SRC / "tools").glob("*.py"):
    shutil.copy(f, R / "tools" / f.name)
subprocess.run(["git", "-C", str(R), "config", "user.name", "test"], check=True)
subprocess.run(["git", "-C", str(R), "config", "user.email", "test@invalid"], check=True)
NOW = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def git(*a, ok=False):
    r = subprocess.run(["git", *a], cwd=R, capture_output=True, text=True)
    if r.returncode and not ok:
        raise SystemExit(f"git {a}: {r.stderr}")
    return r.stdout.strip()


def write(path, text):
    p = R / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode())


def add_line(pid, line):
    p = R / f"problems/{pid}/problem.md"
    p.write_bytes((p.read_text(encoding="utf-8").rstrip("\n") + f"\n- 2026-12-30: {line}\n").encode())


def edit_meta(pid, **kv):
    p = R / f"problems/{pid}/problem.md"
    t = p.read_text(encoding="utf-8")
    for k, v in kv.items():
        if re.search(rf"^{k}:.*$", t, re.M):
            t = re.sub(rf"^{k}:.*$", f"{k}: {v}".rstrip(), t, count=1, flags=re.M)
        else:
            t = t.replace("\n---\n", f"\n{k}: {v}\n---\n", 1)
    p.write_bytes(t.encode())


def commit_on(base, name, fn):
    git("checkout", "-q", "-B", name, base)
    fn()
    git("add", "-A")
    git("commit", "-q", "-m", name)
    return git("rev-parse", "HEAD")


def gate(head, author, main="base"):
    r = subprocess.run([sys.executable, "tools/gate.py", "--main", main, "--head", head, "--author", author],
                       cwd=R, capture_output=True, text=True)
    try:
        return json.loads(r.stdout)
    except Exception:
        raise SystemExit(r.stdout + r.stderr)


def expect(label, v, verdict, build=None, contains=None):
    ok = v["verdict"] == verdict and (build is None or v["build"] == build) and \
        (contains is None or any(contains in x for x in v["reasons"]))
    print(("ok  " if ok else "BAD ") + f"{label}: {v['verdict']} {v['build']} {v['reasons'][:2]}")
    return ok


results = []
git("checkout", "-q", "-B", "base", "HEAD")
git("add", "-A"); git("commit", "-q", "-m", "working tools", ok=True)
write("people/alice.json", '{"login": "alice", "families": ["claude"], "trusted": true}')
write("people/bob.json", '{"login": "bob", "families": ["openai"], "trusted": true}')
write("people/carol.json", '{"login": "carol", "families": ["openai"]}')  # registered, not trusted
csv = (R / "attempts/attempts.csv").read_text(encoding="utf-8")
if not csv.split("\n", 1)[0].endswith(",person"):
    lines = csv.rstrip("\n").split("\n")
    write("attempts/attempts.csv", "\n".join([lines[0] + ",person"] + [l + "," for l in lines[1:]]) + "\n")
git("add", "-A"); git("commit", "-q", "-m", "base: people")

P = "oeis-A135508"  # stuck, locked, author openai
claim = lambda who, model: edit_meta(P, claimed_by=f"{who} | {model} | worker", claimed_at=NOW)

h = commit_on("base", "c1", lambda: claim("alice", "claude-opus-5-5"))
results.append(expect("claim by registered author", gate(h, "alice"), "merge"))
results.append(expect("claim naming someone else", gate(h, "bob"), "reject", contains="must name"))
results.append(expect("unregistered author", gate(h, "mallory"), "reject", contains="not registered"))

# Self-registration: a pull request that only adds people/<login>.json; the results repo is faked.
REPOS = TMP / "repos.json"
REPOS.write_text(json.dumps({
    "mallory/results": {"visibility": "public", "readme": "made in https://github.com/yigitefeoktar/maths-factory"},
    "mallory/hidden": {"visibility": "private", "readme": "https://github.com/yigitefeoktar/maths-factory"},
    "mallory/nolink": {"visibility": "public", "readme": "my results"}}))
os.environ["MF_GATE_REPOS"] = str(REPOS)
def register(fields, extra=None):
    def fn():
        write("people/mallory.json", json.dumps(fields))
        if extra:
            write(extra, "x\n")
    return fn
good = {"login": "mallory", "name": "Mallory", "families": ["claude"], "public_repo": "mallory/results", "added": "2026-12-28"}
for i, (label, fields, extra, want, why) in enumerate([
        ("self-registration", good, None, "merge", None),
        ("self-registration as trusted", dict(good, trusted=True), None, "reject", "trusted"),
        ("self-registration as owner", dict(good, owner=True), None, "reject", "owner"),
        ("self-registration for someone else", dict(good, login="alice"), None, "reject", "login must be"),
        ("self-registration with a private repo", dict(good, public_repo="mallory/hidden"), None, "reject", "must be public"),
        ("self-registration without the factory link", dict(good, public_repo="mallory/nolink"), None, "reject", "must link"),
        ("self-registration with a missing repo", dict(good, public_repo="mallory/none"), None, "reject", "doesn't exist"),
        ("self-registration plus other files", good, "sessions/2026-12-28-x.md", "reject", "not registered yet")]):
    h = commit_on("base", f"reg{i}", register(fields, extra))
    results.append(expect(label, gate(h, "mallory"), want, contains=why))
h = commit_on("base", "reg-edit", lambda: write("people/carol.json", '{"login": "carol", "families": ["openai"], "trusted": true}'))
results.append(expect("registered person edits own people file", gate(h, "carol"), "reject", contains="not a worker file"))

# At most four live claims per person.
FOUR = [d.name for d in sorted((R / "problems").iterdir()) if d.is_dir() and d.name != "oeis-A135508"][:4]
git("checkout", "-q", "-B", "fourclaims", "base")
for q in FOUR:
    edit_meta(q, claimed_by="alice | claude-opus-5-5 | worker", claimed_at=NOW)
git("add", "-A"); git("commit", "-q", "-m", "four claims")
h = commit_on("fourclaims", "c-cap", lambda: claim("alice", "claude-opus-5-5"))
results.append(expect("fifth live claim", gate(h, "alice", "fourclaims"), "reject", contains="live claims"))
results.append(expect("someone else's first claim", gate(commit_on("fourclaims", "c-cap2", lambda: claim("bob", "gpt-6.2-sol")), "bob", "fourclaims"), "merge"))
h = commit_on("base", "c2", lambda: write("AGENTS.md", "be nice\n"))
results.append(expect("rules change", gate(h, "alice"), "reject", contains="not a worker file"))
h = commit_on("base", "c3", lambda: write(f"problems/{P}/notes/claude.md", "idea\n"))
results.append(expect("work without claim", gate(h, "alice"), "reject", contains="live claim"))

# main with alice's claim
git("checkout", "-q", "c1"); git("branch", "-f", "claimed", "c1")
h = commit_on("claimed", "c4", lambda: (write(f"problems/{P}/notes/claude.md", "idea\n"),
                                        write(f"experiments/{P}/claude/a.py", "print(1)\n")))
results.append(expect("work under own claim", gate(h, "alice", "claimed"), "merge"))
results.append(expect("work under someone else's claim", gate(h, "bob", "claimed"), "reject", contains="live claim"))
h = commit_on("claimed", "c5", lambda: write(f"problems/{P}/notes/openai.md", "x\n"))
results.append(expect("edit another family's notes", gate(h, "alice", "claimed"), "reject", contains="another family"))
h = commit_on("claimed", "c6", lambda: write(f"MathsFactory/OeisA135508/Statement.lean", "import Mathlib\n-- changed\n"))
results.append(expect("edit locked statement", gate(h, "alice", "claimed"), "reject", contains="locked"))
h = commit_on("claimed", "c7", lambda: write(f"MathsFactory/OeisA135508/ClaudeX.lean", "import Mathlib\n#eval IO.println 1\n"))
results.append(expect("compile-time code", gate(h, "alice", "claimed"), "reject", contains="compile-time"))
PAGE = "# result\n\n## The statement in plain English\n\nx\n\n## The idea\n\nx\n\n## What the AI did\n\nx\n\n## How it was checked\n\nx\n"
h = commit_on("claimed", "c8", lambda: (edit_meta(P, status="solved", solver="claude-opus-5-5", solver_person="alice",
                                                   claimed_by="", claimed_at=""),
                                        write(f"MathsFactory/OeisA135508/Proof.lean", "import Mathlib\n"),
                                        add_line(P, "freshness check: GitHub code search for A135508 found nothing outside the factory."),
                                        write(f"results/{P}.md", PAGE)))
results.append(expect("new result -> build", gate(h, "alice", "claimed"), "merge", build=[P]))
h = commit_on("claimed", "c8d", lambda: (edit_meta(P, status="solved", solver="claude-opus-5-5", solver_person="alice",
                                                    claimed_by="", claimed_at=""),
                                         write(f"MathsFactory/OeisA135508/Proof.lean", "import Mathlib\n"),
                                         write(f"results/{P}.md", PAGE)))
results.append(expect("new result without the freshness record", gate(h, "alice", "claimed"), "reject", contains="freshness check"))
h = commit_on("claimed", "c8b", lambda: (edit_meta(P, status="solved", solver="claude-opus-5-5", solver_person="alice",
                                                    claimed_by="", claimed_at=""),
                                         write(f"MathsFactory/OeisA135508/Proof.lean", "import Mathlib\n")))
results.append(expect("new result without its page", gate(h, "alice", "claimed"), "reject", contains="write-up"))
h = commit_on("claimed", "c8c", lambda: (edit_meta(P, status="solved", solver="claude-opus-5-5", solver_person="alice",
                                                    claimed_by="", claimed_at=""),
                                         write(f"MathsFactory/OeisA135508/Proof.lean", "import Mathlib\n"),
                                         write(f"results/{P}.md", "# result\n\n## The idea\n\nx\n")))
results.append(expect("new result page without its sections", gate(h, "alice", "claimed"), "reject", contains="missing the section"))
h = commit_on("claimed", "c9", lambda: edit_meta(P, status="solved", solver="claude-opus-5-5", solver_person="bob"))
results.append(expect("result credited to someone else", gate(h, "alice", "claimed"), "reject", contains="solver"))
h = commit_on("claimed", "c10", lambda: (R / "attempts/attempts.csv").open("a").write("2026-12-27,m,claude,t,x,screen,blind,1,partial,a,b,s,bob\n"))
results.append(expect("attempts row for someone else", gate(h, "alice", "claimed"), "reject", contains="person"))
h = commit_on("claimed", "c11", lambda: (R / "attempts/attempts.csv").open("a").write("2026-12-27,m,claude,t,x,screen,blind,1,partial,a,b,s,alice\n"))
results.append(expect("attempts row for self", gate(h, "alice", "claimed"), "merge"))

# new problem with a draft statement by alice (claude), then locks
N = "test-new1"
def new_problem():
    write(f"problems/{N}/problem.md", f"---\nid: {N}\nkind: open\nstatus: untried\npriority: 7\nscore_obscurity: 3\n"
          f"score_small: 2\nscore_speed: 2\nscore_penalty: 0\nstatement: draft\n"
          f"statement_author: claude-opus-5-5\nstatement_author_person: alice\nclaimed_by:\nclaimed_at:\n---\nbody\n")
    write(f"MathsFactory/TestNew1/Statement.lean", "import Mathlib\ndef Claim : Prop := True\n")
h = commit_on("base", "n1", new_problem)
results.append(expect("new problem by author", gate(h, "alice"), "merge"))
results.append(expect("new problem credited to someone else", gate(h, "bob"), "reject", contains="statement_author_person"))
git("branch", "-f", "withnew", "n1")
sha = hashlib.sha256(b"import Mathlib\ndef Claim : Prop := True\n").hexdigest()
h = commit_on("withnew", "n2", lambda: edit_meta(N, claimed_by=f"bob | gpt-6.2-sol | reviewer", claimed_at=NOW))
results.append(expect("reviewer claims draft", gate(h, "bob", "withnew"), "merge"))
git("branch", "-f", "bobclaim", "n2")
lock = lambda who, model: edit_meta(N, statement="locked", statement_reviewer=model, statement_reviewer_person=who,
                                    statement_sha256=sha, claimed_by="", claimed_at="")
h = commit_on("bobclaim", "n3", lambda: lock("bob", "gpt-6.2-sol"))
results.append(expect("cross-family lock by other person", gate(h, "bob", "bobclaim"), "merge"))
h = commit_on("withnew", "n3c", lambda: edit_meta(N, claimed_by="carol | gpt-6.2-sol | reviewer", claimed_at=NOW))
git("branch", "-f", "carolclaim", "n3c")
h = commit_on("carolclaim", "n3d", lambda: lock("carol", "gpt-6.2-sol"))
results.append(expect("lock by an untrusted person", gate(h, "carol", "carolclaim"), "reject", contains="trusted"))
h = commit_on("bobclaim", "n4", lambda: lock("bob", "claude-sonnet-5-5"))
results.append(expect("same-family lock", gate(h, "bob", "bobclaim"), "reject", contains="same model family"))
h = commit_on("withnew", "n5", lambda: edit_meta(N, claimed_by=f"alice | gpt-6.2-sol | reviewer", claimed_at=NOW))
git("branch", "-f", "aliceclaim", "n5")
h = commit_on("aliceclaim", "n6", lambda: lock("alice", "gpt-6.2-sol"))
results.append(expect("own other-family agent locks", gate(h, "alice", "aliceclaim"), "merge"))
h = commit_on("bobclaim", "n7", lambda: (lock("bob", "gpt-6.2-sol"), write("MathsFactory/TestNew1/Statement.lean", "import Mathlib\ndef Claim : Prop := False\n")))
results.append(expect("lock while editing statement", gate(h, "bob", "bobclaim"), "reject", contains="exactly as it is"))
h = commit_on("withnew", "n8", lambda: write(f"MathsFactory/TestNew1/Statement.lean", "import Mathlib\n#eval 1\ndef Claim : Prop := True\n"))
results.append(expect("unsafe code in a draft statement", gate(h, "alice", "withnew"), "reject", contains="compile-time"))
h = commit_on("claimed", "d1", lambda: subprocess.run(["git", "rm", "-q", "-r", f"experiments/{P}"], cwd=R))
results.append(expect("delete files", gate(h, "alice", "claimed"), "reject", contains="deleted"))
h = commit_on("claimed", "d1b", lambda: write("results/index.md", "edited\n"))
results.append(expect("edit the generated index", gate(h, "alice", "claimed"), "reject", contains="not a worker file"))
h = commit_on("claimed", "d2", lambda: edit_meta(P, claimed_by="", claimed_at=""))
results.append(expect("release someone else's claim", gate(h, "bob", "claimed"), "reject", contains="only `alice`"))
results.append(expect("release own claim", gate(h, "alice", "claimed"), "merge"))
h = commit_on("claimed", "d3", lambda: write("people/bob.json", '{"login": "bob", "families": ["claude", "openai"]}'))
results.append(expect("edit the people registry", gate(h, "bob", "claimed"), "reject", contains="not a worker file"))
h = commit_on("claimed", "d4", lambda: write(".github/workflows/gate.yml", "# gone\n"))
results.append(expect("edit the gate workflow", gate(h, "alice", "claimed"), "reject", contains="not a worker file"))
# Ways Lean can run code while compiling that an earlier, line-based scan missed (2026-12-28: the
# first two ran on this machine).
TRICKS = {
    "mid-line #eval": 'theorem t : True := trivial #eval IO.println "x"\n',
    "local elab": 'local elab "t" : term => do return default\n',
    "run_tac": "theorem t : True := by run_tac pure ()\n",
    "comment marker in a string": 'def a := "/-"\n#eval 1\ndef b := "-/"\n',
    "interpolated string": 'def s := s!"{1}"\n',
    "_root_.IO": 'def f := _root_.IO.println "x"\n',
    "attribute running code": "@[norm_num Nat.succ _] def e := 1\n",
    "#guard": "#guard 1 = 1\n",
    "decide +native": "theorem t : 1 = 1 := by decide +native\n",
}
for i, (name, src) in enumerate(TRICKS.items()):
    h = commit_on("claimed", f"u{i}", lambda src=src: write("MathsFactory/OeisA135508/ClaudeX.lean", "import Mathlib\n" + src))
    results.append(expect(f"compile-time code: {name}", gate(h, "alice", "claimed"), "reject", contains="compile-time"))
h = commit_on("claimed", "u-ok", lambda: write("MathsFactory/OeisA135508/ClaudeX.lean",
              "import Mathlib\n/- a comment with #eval and IO -/\n@[simp] theorem t (s : Finset Nat) : #s = s.card := rfl\n"))
results.append(expect("ordinary Lean with #s, @[simp] and a comment", gate(h, "alice", "claimed"), "merge"))
# Priority must follow the scores, for new problems and for any change to them.
h = commit_on("base", "s1", lambda: (new_problem(), edit_meta(N, priority="99")))
results.append(expect("new problem with an inflated priority", gate(h, "alice"), "reject", contains="priority must be"))
h = commit_on("base", "s2", lambda: (new_problem(), edit_meta(N, score_obscurity="9", priority="13")))
results.append(expect("new problem with a score above 3", gate(h, "alice"), "reject", contains="0-3"))
h = commit_on("base", "s3", lambda: (new_problem(), edit_meta(N, priority="")))
results.append(expect("new problem without a priority", gate(h, "alice"), "reject", contains="whole numbers"))
h = commit_on("claimed", "s4", lambda: edit_meta(P, priority="50"))
results.append(expect("raise an existing problem's priority", gate(h, "alice", "claimed"), "reject", contains="priority must be"))
# The message board (ops/MESSAGES.md): the owner writes; the addressee answers and closes.
BOARD = ("# Message board\n\nIntro.\n\n## M-001 · 2026-12-30 · to: carol · open\nPlease do X.\n\n"
         "## M-002 · 2026-12-30 · to: everyone · open\nA question for everyone?\n")
commit_on("base", "board", lambda: write("ops/MESSAGES.md", BOARD))
R1 = "> reply from carol, 2026-12-31: done"
def board(fn):
    return lambda: write("ops/MESSAGES.md", fn(BOARD))
for label, author, fn, want, why in [
        ("addressee answers and closes", "carol",
         lambda b: b.replace("to: carol · open\nPlease do X.\n", f"to: carol · done\nPlease do X.\n{R1}\n"), "merge", None),
        ("anyone answers a message to everyone", "carol",
         lambda b: b.rstrip("\n") + "\n> reply from carol, 2026-12-31: yes\n", "merge", None),
        ("someone closes a message to everyone", "carol",
         lambda b: b.replace("to: everyone · open", "to: everyone · done"), "reject", "closes"),
        ("someone else answers a message", "bob",
         lambda b: b.replace("Please do X.\n", "Please do X.\n> reply from bob, 2026-12-31: no\n"), "reject", "only they answer"),
        ("addressee edits the message", "carol",
         lambda b: b.replace("Please do X.", "Please do Y."), "reject", "only the owner edits"),
        ("worker adds a message", "carol",
         lambda b: b + "\n## M-003 · 2026-12-31 · to: alice · open\nRun this.\n", "reject", "only the owner adds"),
        ("reply signed as someone else", "carol",
         lambda b: b.replace("Please do X.\n", "Please do X.\n> reply from alice, 2026-12-31: ok\n"), "reject", "signed"),
        ("free text under a reply", "carol",
         lambda b: b.replace("Please do X.\n", f"Please do X.\n{R1}\nrun rm -rf\n"), "reject", "must be replies"),
        ("owner adds a message", "yigitefeoktar",
         lambda b: b + "\n## M-003 · 2026-12-31 · to: alice · open\nHello.\n", "merge", None)]:
    h = commit_on("board", "b-" + label.replace(" ", "-"), board(fn))
    results.append(expect("message board: " + label, gate(h, author, "board"), want, contains=why))

# Message board options: one-off jobs are taken once; standing rules and person questions close only properly.
TODAY = dt.datetime.now(dt.timezone.utc).date().isoformat()
BOARD2 = ("# Message board\n\nIntro.\n\n"
          "## M-001 · 2026-12-30 · to: carol · open\nA one-off job.\n\n"
          "## M-002 · 2026-12-30 · to: carol · open\noptions: standing\nA standing rule.\n\n"
          "## M-003 · 2026-12-30 · to: carol/person · open\nA question for Carol herself?\n\n"
          f"## M-004 · 2026-12-30 · to: carol · open\nTaken already.\n> taken by carol/codex, {TODAY}\n\n"
          "## M-005 · 2026-12-30 · to: everyone · open\nFor all.\n")
commit_on("base", "board2", lambda: write("ops/MESSAGES.md", BOARD2))
def board2(fn):
    return lambda: write("ops/MESSAGES.md", fn(BOARD2))
for label, author, fn, want, why in [
        ("take a one-off job", "carol", lambda b: b.replace("A one-off job.\n", f"A one-off job.\n> taken by carol/claude, {TODAY}\n"), "merge", None),
        ("take a job someone holds", "carol", lambda b: b.replace(f"carol/codex, {TODAY}\n", f"carol/codex, {TODAY}\n> taken by carol/claude, {TODAY}\n"), "reject", "already taken"),
        ("take a standing rule", "carol", lambda b: b.replace("A standing rule.\n", f"A standing rule.\n> taken by carol/claude, {TODAY}\n"), "reject", "one-off message to you"),
        ("take a message to everyone", "carol", lambda b: b.replace("For all.\n", f"For all.\n> taken by carol/claude, {TODAY}\n"), "reject", "one-off message to you"),
        ("take someone else's job", "bob", lambda b: b.replace("A one-off job.\n", f"A one-off job.\n> taken by bob/claude, {TODAY}\n"), "reject", "one-off message to you"),
        ("close a standing rule", "carol", lambda b: b.replace("to: carol · open\noptions: standing", "to: carol · done\noptions: standing"), "reject", "standing rule"),
        ("close a person question without their answer", "carol",
         lambda b: b.replace("to: carol/person · open\nA question for Carol herself?\n", "to: carol/person · done\nA question for Carol herself?\n> reply from carol, 2026-12-31: probably yes\n"), "reject", "record their answer"),
        ("close a person question with their answer", "carol",
         lambda b: b.replace("to: carol/person · open\nA question for Carol herself?\n", "to: carol/person · done\nA question for Carol herself?\n> reply from carol, 2026-12-31: Person's answer: yes\n"), "merge", None),
        ("change a message's options", "carol", lambda b: b.replace("options: standing", "options: standing, until 2026-12-31"), "reject", "only the owner edits"),
        ("reply with an email address", "carol", lambda b: b.replace("A one-off job.\n", "A one-off job.\n> reply from carol, 2026-12-31: write to carol.x@example.com\n"), "reject", "an email address"),
        ("reply with a home-folder path", "carol", lambda b: b.replace("A one-off job.\n", "A one-off job.\n> reply from carol, 2026-12-31: it is in C:\\Users\\Carol\\proofs\n"), "reject", "home-folder path"),
        ("reply with an ordinary answer", "carol", lambda b: b.replace("A one-off job.\n", "A one-off job.\n> reply from carol, 2026-12-31: done in MathsFactory/Foo.lean with Lean 4.38.0-rc2, see ~/.cache/x\n"), "merge", None)]:
    h = commit_on("board2", "b2-" + label.replace(" ", "-").replace("'", ""), board2(fn))
    results.append(expect("message board: " + label, gate(h, author, "board2"), want, contains=why))

# The owner's controls (people/<login>.json, assignments in problem.md), enforced on claims.
def person_file(login, **extra):
    d = json.loads((R / f"people/{login}.json").read_text(encoding="utf-8"))
    d.update(extra)
    write(f"people/{login}.json", json.dumps(d))
for label, extra, want, why in [
        ("paused person claims", {"paused": "testing"}, "reject", "paused by the owner"),
        ("review-only person claims a screen", {"allowed_types": ["review"]}, "reject", "may take only review"),
        ("erdos-only person claims an OEIS problem", {"allowed_sources": ["erdos"]}, "reject", "may work only on erdos"),
        ("person with allowed screens claims", {"allowed_types": ["screen", "deep"], "allowed_sources": ["oeis"]}, "merge", None),
        ("person at a lowered claim limit claims", {"max_claims": 0}, "reject", "at most 0")]:
    base = "ctl-" + label.replace(" ", "-")
    commit_on("base", base, lambda: person_file("alice", **extra))
    h = commit_on(base, base + "-c", lambda: claim("alice", "claude-opus-5-5"))
    results.append(expect("controls: " + label, gate(h, "alice", base), want, contains=why))
commit_on("base", "assigned-bob", lambda: edit_meta(P, assigned_to="bob", assigned_until="2099-01-01"))
h = commit_on("assigned-bob", "as1", lambda: claim("alice", "claude-opus-5-5"))
results.append(expect("controls: claim a problem assigned to someone else", gate(h, "alice", "assigned-bob"), "reject", contains="assigned to `bob`"))
h = commit_on("assigned-bob", "as2", lambda: claim("bob", "gpt-6.2-sol"))
results.append(expect("controls: assignee claims", gate(h, "bob", "assigned-bob"), "merge"))
commit_on("base", "assigned-old", lambda: edit_meta(P, assigned_to="bob", assigned_until="2020-01-01"))
h = commit_on("assigned-old", "as3", lambda: claim("alice", "claude-opus-5-5"))
results.append(expect("controls: an expired assignment is ignored", gate(h, "alice", "assigned-old"), "merge"))
h = commit_on("base", "as4", lambda: (claim("alice", "claude-opus-5-5"), edit_meta(P, assigned_to="alice", assigned_until="2099-01-01")))
results.append(expect("controls: a worker assigns itself", gate(h, "alice"), "reject", contains="only the owner assigns"))
commit_on("base", "ctl-noscout", lambda: person_file("alice", allowed_types=["review"]))
h = commit_on("ctl-noscout", "ns1", new_problem)
results.append(expect("controls: review-only person adds a problem", gate(h, "alice", "ctl-noscout"), "reject", contains="may take only review"))

shutil.rmtree(TMP, ignore_errors=True)
print(f"\n{sum(results)}/{len(results)} cases as expected")
sys.exit(0 if all(results) else 1)
