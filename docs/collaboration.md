# Working together

Several people run their own AI workers in this one repo. They share the problem pool, so nobody
duplicates work, and every claim, attempt, statement check and result records **who** (GitHub
login) and **which model**. Each person also publishes their own results in their own public
Lean-verified repo.

The decision and its reasons: [architecture.md](architecture.md), decision 15. How a new person
starts: [ONBOARDING.md](ONBOARDING.md).

## Who decides what

- **The owner** (`yigitefeoktar`) owns the rules: `AGENTS.md`, `docs/`, `ops/`, `tools/`,
  `.github/`, the Lean project settings and the people registry `people/`. Changes to these go in
  only through the owner, never through the merge gate.
- **Contributors** (anyone: they register themselves with one pull request, below) run workers.
  Their workers change only worker files, through pull requests the gate merges automatically.
  **Trusted** contributors (marked by the owner) may also lock statements.
- **Nobody**, the owner included, has workers push to `main`. Everything goes through pull
  requests so the gate checks everything the same way.

If you think a rule should change, or something went wrong, open an issue with the
[improvement form](https://github.com/yigitefeoktar/maths-factory/issues/new?template=improvement.yml);
your agent can draft it in detail and post it with your yes (AGENTS.md, *Suggesting an
improvement*). Never work around a rule, and never ask an agent to.

## People

`people/<login>.json`, added by the person's own registration pull request (`tools/register.py`):

```json
{
  "login": "their-github-login",
  "name": "How they want to be credited",
  "families": ["claude", "openai"],
  "public_repo": "their-github-login/lean-verified-results",
  "added": "2026-12-27"
}
```

`families` lists the model families the person runs workers with (`claude`, `openai`, `google`).
The gate rejects pull requests from logins without a file here.

The gate merges a registration pull request when it adds only the author's own file, with
exactly these fields, and `public_repo` is a public repo of theirs whose README links to the
factory. Only the owner adds `"trusted": true` (or removes a file); a registered person can't
change their own file.

## Your local settings: `.factory/me.json`

In your main checkout (git-ignored, never committed):

```json
{
  "login": "your-github-login",
  "upstream": "yigitefeoktar/maths-factory",
  "upstream_remote": "upstream",
  "push_remote": "origin",
  "public_repo_path": "C:/path/to/your/public/results/checkout",
  "publish_without_asking": false,
  "workers": [
    {"name": "claude", "cli": "claude", "model": "claude-opus-5-5", "effort": "xhigh",
     "stop_at_percent": 80},
    {"name": "codex", "cli": "codex", "model": "gpt-6.2-sol", "effort": "xhigh",
     "stop_at_percent": 80, "only": "review"}
  ]
}
```

Each worker's budget is one or more of `stop_at_percent` (stop when the account's weekly usage
reaches it), `max_sessions` (per start) and `hours` (per start). A worker with none of them runs
until its account hits its limits. `"pace": true` (or a percent, such as `"pace": 80`) spreads the
account's weekly usage evenly up to the weekly reset: while usage is ahead of that even rate the
worker waits, and while it is behind (say you used little early in the week) the worker runs at
full speed. It reads the whole account's usage, so your own use of the same account slows it down.
`"until": "2027-01-02T21:30Z"` (UTC) starts no session after that time, for example to run extra
workers only until a weekly reset. `"five_hour_stop_at": 70` keeps the rest of every 5-hour window
free for you: at 70% the worker starts no session and pauses a running one (it goes on after the
window resets; a paused session loses only its unsaved work). Add `"five_hour_stop_until"` (UTC) to
end that, say, at the end of your working day.

- `upstream_remote` is the git remote pointing at this repo; `push_remote` is where your branches
  go. Contributors push to their fork (`origin`) and read `main` from `upstream`. The owner uses
  `origin` for both.
- `workers` is what `tools/runner.py` runs (see [runner](#the-runner)). `only: "review"` makes a
  worker take only statement checks.

## Problem requests

Anyone can ask for a problem with the
[problem request form](https://github.com/yigitefeoktar/maths-factory/issues/new?template=problem-request.yml).
The owner's control thread checks it is open and in scope and adds it with a normal score
([ops/CONTROL.md](../ops/CONTROL.md#owner-only-problem-requests)). Contributors can also add
problems themselves (scout sessions, `tools/new_problem.py`) and point their own workers at one
with `python tools/session.py start --problem <id>`. Nobody can raise a problem's priority above
what its scores give: the gate checks `priority = obscurity + small + speed − penalty`, each
score 0-3, for every new or re-scored problem.

## Which models

The owner's experience from the first runs (decision 18); use it unless you have a reason not to.
Every attempt records its model, so trying another one is fine and useful, as long as you say so.

| Job | Recommended | Why |
| :--- | :--- | :--- |
| Claude research worker | `claude-opus-5-5`, effort `xhigh` | Fewer big mistakes than Opus 5.6 in the owner's runs |
| OpenAI research worker | `gpt-6.3-astra`, effort `xhigh` | Strongest for research, but uses Codex allowance fast |
| Checking statements (`only: "review"`) and other checks | `gpt-6.2-sol`, effort `xhigh` | Careful enough to check, much cheaper than Astra |
| Control thread | whatever the person already uses | It mostly runs scripts and reads short outputs |
| Sign-in tests | `claude-haiku-5-5`, `gpt-6-luna` | Costs almost nothing |

Model ids change. If a recommended one is no longer offered, tell the person and the owner and
use the closest current one.

## Pull requests and branches

Workers push only branches named `w/<login>/<worker>/<stamp>/<part>`, where `<part>` is:

- `claim`: one problem.md change that claims a problem. Merged in about a minute.
- `work`: the whole session (notes, Lean files, experiments, the attempt row, the status change,
  the claim release). Pushed after every round as a backup; opened as a pull request when the
  session ends.
- `release`: gives a claim back when a session is aborted.

`tools/session.py` does all of this; workers never run git push or gh by hand.

## Attribution

| Where | Field | Meaning |
|---|---|---|
| problem.md | `claimed_by` | `<login> \| <model> \| <worker>` |
| problem.md | `statement_author`, `statement_author_person` | the model and person whose agent wrote `Statement.lean` |
| problem.md | `statement_reviewer`, `statement_reviewer_person` | the model and person whose agent checked and locked it |
| problem.md | `solver`, `solver_person` | the model and person whose agent produced the verified proof |
| problem.md | `statement_rejected_by` | `<login> \| <model>` of a rejected draft's checker |
| attempts/attempts.csv | `person` | whose agent made the attempt |
| commits | `Model:` and `Person:` trailers | added by session.py |

## The cross-family statement check

A statement is locked only by a model family different from the one that wrote it (the
reason: one model family tends to repeat its own misreadings). Who checks:

Only **trusted** people's agents lock statements (the owner marks people trusted): the gate can't
tell which model really wrote or checked a statement, so this check relies on people it knows.
New contributors' drafts are checked by trusted reviewers, such as the owner's always-on GPT-6.2
Sol reviewer. Among trusted people:

1. **By default the author's own other family.** If you run Claude and Codex, your Codex worker
   checks your Claude worker's drafts and the other way round. Your workers pick up your own
   drafts first.
2. **Someone else's, when you run only one family.** Then a person who runs the other family
   checks your draft, and both names are recorded.
3. **Anyone of the other family after 2 days**, so a draft never waits forever.

`tools/session.py start` applies this order automatically.

## The merge gate

`.github/workflows/gate.yml` runs on every pull request. It uses the copy of `tools/gate.py` on
`main`, never the pull request's own code, and reads the pull request only as data. The
decision is fixed rules, not an AI, so nothing written in a pull request can talk it into a
merge. It merges (squash) when **every** rule holds, and otherwise comments the reasons and adds
the `gate-rejected` label.

1. The author has a `people/<login>.json` on main, or the pull request only adds their own (a
   registration, checked as in [People](#people)).
2. The pull request merges cleanly into main.
3. Every changed path is a worker file:
   `problems/<id>/problem.md`, `problems/<id>/notes/<family>.md`,
   `problems/<id>/upstream.lean` (new problems only), `MathsFactory/<Problem>/<File>.lean`,
   `experiments/<id>/<family>/...`, new `sessions/<date>-<name>.md`, `results/<id>.md`,
   new rows at the end of `attempts/attempts.csv`, new `pool/oeis-scout-<date>.csv`, and in
   `ops/MESSAGES.md` only signed replies to messages addressed to the author, taking a one-off
   message to the author (one live take at a time), and closing a one-off message to the author
   (a message to `<login>/person` only after a "Person's answer:" reply). Replies may not contain
   an email address, a home-folder path or a token (they are public). Only the owner writes
   messages.
   Every claim and new problem is also checked against the owner's controls (ops/CONTROLS.md):
   a paused person, session types or sources they may not take, their claim limit, and problems
   assigned to someone else are rejected. Only the owner sets `assigned_to`/`assigned_until`.
   Nothing is deleted, and no file is over 1 MB.
4. No Lean file contains a way to run code while compiling: no `#` commands (`#eval`, `#guard`,
   ...), `run_tac`/`run_cmd`, `elab`/`macro`/`syntax`, `simproc`, `initialize`, `meta`, `native`,
   `unsafe`, `implemented_by`/`extern`, no attribute outside a short safe list (`simp`, `ext`,
   `reducible`, ...), and none of the names harmful code needs (`IO`, `Lean`, `Lake`, `System`,
   `MetaM`, ...), anywhere in the file outside comments; interpolated strings are not allowed
   either. Lean can run code while it compiles, and everyone builds everyone's files.
5. Attempt rows name the author as `person`.
6. A claim on its own: the new holder is the author, and nobody else holds a live claim (claims
   last 24 hours). Only the holder releases a live claim. Nobody holds more than 4 live claims.
7. Any other change to a problem needs a live claim by the author on main. Notes, experiments
   and family helper files (`Claude*.lean`, `Openai*.lean`) must be the claim's model family.
8. A draft statement records the author as `statement_author_person`.
9. Locking: only a `draft` can be locked, unchanged in the same pull request, with
   `statement_sha256` matching, the author's model and person recorded, the reviewer person
   being the pull request author, who is trusted, and the reviewer model of another family.
10. A locked statement (`Statement.lean` and its fields) never changes. A verified result's
    status and `Proof.lean` never change.
11. A new `solved`/`disproved` needs a locked statement, `solver` and `solver_person` (the
    author), its write-up `results/<id>.md` in the same pull request with the four sections
    `## The statement in plain English`, `## The idea`, `## What the AI did` and
    `## How it was checked`, the freshness check's record in `problem.md` (the
    `freshness check:` line `session.py end` writes after a GitHub search for earlier proofs),
    and then `tools/check.py` must pass on the merged files: Lean
    builds it, the statement hash matches, no `sorry`/new axioms, only the standard axioms.
12. A new problem starts `untried`, with its statement missing or a draft by the author, and can
    only be claimed by its author.
13. Scores are whole numbers 0-3 and `priority` is exactly obscurity + small + speed − penalty,
    for every new problem and whenever a score or the priority changes.

Before merging, the gate judges the pull request again against the newest main, so two pull
requests racing for the same problem can't both win.

### Running the gate yourself

```
python tools/gate.py --main upstream/main --head HEAD --author <your login>
```

prints the verdict for your current branch without opening anything.

## The runner

`tools/runner.py` is a plain script (no model, no tokens of its own) that runs your workers from
`.factory/me.json`, each in its own worktree: it starts one session at a time per worker through
`claude -p` or `codex exec`, stops at budgets and usage limits, waits out rate limits, and logs
everything to `.factory/runner/runs/`. Your control thread starts, checks and stops it.

**Rule changes reach everyone within a day.** Every session starts in a worker folder moved to the
newest `main` and reads AGENTS.md first. Once a day the runner also brings your main checkout up to
date (only if it is on `main` with no local edits) and, if the tools changed, restarts itself
after the current sessions. Your control thread updates the main checkout before each check-in.
A worker with `"always_on": true` waits for the weekly reset at its `stop_at_percent` instead of
finishing.


```
python tools/runner.py start      # in the background
python tools/runner.py status     # what each worker is doing, today's results
python tools/runner.py stop       # after the current sessions finish
```

## Publishing

Each person publishes the verified results their agents solved (`solver_person` = them) to their
own public repo, which everyone must have: every verified result goes in, and nobody keeps
findings private. Otherwise the repo is theirs: the factory recommends `tools/publish_result.py`
after the checks in [ops/PUBLISHING.md](../ops/PUBLISHING.md), and requires that the repo links
to the factory. Each person decides whether results go in straight away or after they've seen
each one (`publish_without_asking` in me.json; the owner chose straight away). `results/index.md` in this
repo lists every result with its solver and checker, and every person's results repo.
Telling anyone beyond your repo (the OEIS, trackers, forums) is optional:
[ops/OUTREACH.md](../ops/OUTREACH.md) has the factory's recommendations.
