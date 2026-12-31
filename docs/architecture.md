# Architecture decisions

Each decision has one home here. Agents follow [AGENTS.md](../AGENTS.md). Change these only
with the owner's agreement.

## Goal

A model-independent research system: point any AI agent at the repo, let it work on open
problems with spare token allowance, keep every attempt as data, and rerun the same problems
whenever a new model comes out. The workflow itself is the main contribution. New theorems
are a bonus.

## Decisions

### 1. Only Lean-verified results count (2026-12-23)

`solved` / `disproved` requires `tools/check.py` to pass: the proof builds, uses only the
standard axioms (`propext`, `Classical.choice`, `Quot.sound`), contains no `sorry` or
forbidden commands, and proves exactly the `Claim` from a locked `Statement.lean`.
Informal proofs are recorded as progress in notes, never as solutions.
*Why:* AI-written proofs can look right and be wrong. A machine-checked proof is the only
claim a student can defend without being an expert.

### 2. Statements come from formal-conjectures, reviewed and locked (2026-12-23)

Statements are adapted from Google DeepMind's formal-conjectures (Apache-2.0), copied into
our repo and pinned to our Lean/Mathlib version rather than taken as a dependency. A model
from a *different family* than the author reviews each statement against the upstream file,
then `tools/lock_statement.py` records its SHA-256. `check.py` rejects any change to a
locked statement.
*Why:* the biggest trap is proving the wrong statement. Community-reviewed upstream
statements plus cross-model review make that much less likely, and copying keeps our
builds independent of upstream changes.

### 3. Any thread, any model, rules live in the repo (2026-12-23)

A session is a normal T3 Code thread with any model, following AGENTS.md (CLAUDE.md just
imports it). `tools/session.py` does the bookkeeping (pick, claim, sync, record), so every
model follows the same steps.
*Why:* works with every current and future model, and the repo is the only memory.

### 4. One project, one worktree per worker, claims, pushes to `main` (2026-12-23)

All work stays in one T3 project. Each worker thread has its own Git worktree (branch
`worker/<name>`), linked to the main checkout's Mathlib build by `tools/setup_worktree.py`.
Sessions claim a problem before working (claims expire after 24 hours), commit small
changes, rebase onto `origin/main` and push `HEAD:main`. `attempts.csv` uses Git's union
merge, and `STATUS.md` is regenerated when it conflicts.
*Superseded in part by decision 15:* worktrees and claims stay, but every change now goes in
through a pull request and the merge gate, and `STATUS.md` is local only (`tools/status.py`).
*Why:* parallel threads must not share a working folder, the owner wants a single project,
and one Mathlib build saves ~5 GB per worker.

### 8. Blind first, then shared (2026-12-23)

Work is separated by model family. A family's first attempt at a problem is blind: it reads
only the problem, statement, upstream file and its own family's notes. Later attempts may read
everything. Notes, experiments and Lean helper files are per family, sessions are logged as
blind or informed, and commits carry a `Model:` trailer.
*Why:* clean data on what each model family can do alone, while still letting work combine.
Blindness is honor-system: agents can technically see every file.

### 9. Least-known, small, fast problems first; no test-only work (2026-12-23)

Problems are scored on obscurity, smallness and speed, minus penalties for hidden famous
difficulty ([problem-selection.md](problem-selection.md)). Scout sessions search for new
little-known problems (mainly recent OEIS conjectures) and probe each one by computer before
adding it. There are no calibration or test-only problems: the pipeline is tested by real work.
Already-solved problems are never worked on.
*Why:* the owner's goal is to find small new results as fast as possible. Famous problems are
attacked by labs with much bigger budgets.

### 10. Campaigns with a supervisor, budgets set per run (2026-12-23)

Nothing runs between campaigns. The owner starts each campaign in the control thread with a
budget. A scheduled supervisor on the cheapest model checks every 20 minutes, starts fresh
sessions, waits out 5-hour limits and restarts after the reset, and stops when the budget is
used up. See [../ops/README.md](../ops/README.md).
*Why:* the owner wants to use a chosen amount of allowance without babysitting, but never
have the factory run unasked.

### 11. Campaigns run unattended (2026-12-23)

During a campaign nothing waits for the owner. A verified result is announced to the control
thread, and the campaign keeps going. Workers never ask questions: they take the cautious path
and write the question in their notes ("Questions for the owner"). Failed sessions are retried
after 30 minutes, and a worker is retired only after 3 failures in a row, or when git or the
tools are broken. A budget can be "until the weekly limits run out". The control thread checks
in every 2.5 hours on a fresh, cheap context to fix anything stuck.
*Why:* the owner runs campaigns overnight and doesn't want to be needed.

### 12. Results are published in a separate public repo (2026-12-24)

This repo was private until decision 16. Verified results are published in the public repo
[yigitefeoktar/lean-verified-conjectures](https://github.com/yigitefeoktar/lean-verified-conjectures). It holds byte-for-byte
copies of the Lean files, a readable proof document for each result, and `Verify.lean`.
The owner gave standing approval (2026-12-25): the control thread publishes every result it is
sure of without asking, following [../ops/PUBLISHING.md](../ops/PUBLISHING.md) (cross-family
locked statement, its own check.py PASS, source still open, clean public build). Workers never
publish. Commits there use the owner's GitHub noreply email.
*Why:* OEIS links need a public address, while the setup, notes and logs stay private; and
publishing quickly stops others from re-proving the same thing.

### 13. Reviewer-only workers (2026-12-25)

A worker can be limited to statement reviews (`campaign.py revive --only review`), with its
own Codex spending cap (`--codex-spend`). It waits, spending nothing, while no draft is queued
for its family, and retires when it is the last worker. Reviews use GPT-6.2 Sol at xhigh, not
GPT-6.3 Astra: checking a statement doesn't need the most expensive model.
*Why:* with Codex stopped, Claude's proofs piled up behind the cross-family review rule.

### 14. A second worker machine (2026-12-25)

The owner's second laptop, "Silver" (its own T3 environment), runs one Claude worker in its own
root checkout (no worktree). It reaches GitHub with an SSH deploy key that can access only this repo (host alias
`github-mf`). The supervisor and the campaign state stay on Gold; `campaign.py add-worker
--environment` marks a remote worker, and the supervisor passes that environmentId to T3 calls.
The supervisor checks every 5 minutes.
*Why:* one agent can't use the 5-hour Claude allowance (it waits on Lean builds and on the
supervisor), and two workers on Gold fight over its 4 CPU cores and memory.

### 15. Several people, one factory (2026-12-27)

Other people work in this repo with their own AI accounts. Details:
[collaboration.md](collaboration.md). In short:

- **People.** Each person is identified by their GitHub login and registered in
  `people/<login>.json` (which model families they run, their public results repo). Only the
  owner adds or changes these files.
- **Pull requests only.** Nobody's workers push to `main`, the owner's included. Workers push
  branches (contributors to their own fork) and open pull requests. Contributors need only read
  access to this repo.
- **A fixed merge gate, not an AI.** `.github/workflows/gate.yml` runs `tools/gate.py` from
  `main` on every pull request and merges it only if every rule holds: registered author, only
  worker paths, claims and attribution match the author, locked statements untouched, no
  compile-time code in any Lean file, and `check.py` passes for every new `solved`/`disproved`.
  A claim-only pull request merges in about a minute. Text in a pull request can't influence it.
- **Rules are the owner's.** The gate never merges changes to rules, tools, docs, workflows,
  Lean project settings or the people registry; those need the owner.
- **Attribution.** Claims, attempts and problem.md record person and model for the statement
  author, the statement checker and the solver.
- **Cross-family check.** A statement is still locked by a model family different from its
  author's. By default the author's own other-family agent checks it; when the author runs only
  one family, another person's agent of the other family does, and both names are recorded.
- **A script manager, no model.** `tools/runner.py` on each person's machine runs their worker
  sessions through the command-line tools (`claude -p`, `codex exec`), handles budgets and usage
  limits, and opens the pull requests. It replaces the T3 supervisor of decisions 10 and 14.
- **Control thread per person.** The conversation in which a person says they want to work on
  this repo is their control thread: onboarding ([ONBOARDING.md](ONBOARDING.md)), starting and
  stopping their runner, progress, and publishing their own results.
- **Publishing per person.** Each person publishes the results they solved to their own public
  Lean-verified repo (the owner's is lean-verified-conjectures). This repo keeps the combined
  list of all results with solver and checker.
- **Lean safety.** Lean can run code while it compiles a file, and everyone builds everyone's
  files, so compile-time code is banned in every Lean file, `Statement.lean` included. Agents
  read another person's experiment scripts before running them.

*Why:* the owner wants collaborators to share one problem pool without duplicating work, with
credit for each person, individual result pages, and no way for anyone else to change the rules.

### 16. The factory repo is public (2026-12-27)

`yigitefeoktar/maths-factory` is public, so anyone can fork it and helpers need no invitation;
the people registry and the merge gate still decide whose pull requests count. It was published
with a fresh history: the private repo, with the full history from 2026-12-23 to 2026-12-27, was
renamed `maths-factory-archive` and stays private. Commits use GitHub noreply emails, and
local paths and machine identifiers are kept out of the repo.
Since 2026-12-02 GitHub blocks `pull_request_target` in public repos unless an Actions policy
allows it, so the repo has one, "Allow the merge gate" (Settings → Actions → Policies), which
allows `pull_request_target` and `workflow_dispatch` for `.github/workflows/gate.yml` only.
Without it every gate run ends in `startup_failure`.
*Why:* helpers need read access, which a free private personal repo can't give; the old history
carried the owner's personal email.

### 17. Public results for everyone; the rest of publishing is each person's choice (2026-12-28)

Everyone who works here, the owner included, has a public results repo, and every verified
result of theirs goes into it: nobody keeps findings private. Each results repo links to the
factory, and the factory's `results/index.md` links to every results repo. Beyond that the repo
is theirs: how results are written up, and whether they tell anyone beyond it (the OEIS, Zenodo,
Epoch's tracker, the Lean Zulip, formal-conjectures), is their decision; `ops/PUBLISHING.md` and
`ops/OUTREACH.md` are recommendations. Agents never write messages for a venue that doesn't
allow AI-written text (the OEIS comment boxes, the Lean Zulip), and never post anything in a
person's name without their yes.
*Why:* the owner doesn't want people hiding what they've found, but wants to recommend, not
control, what people do with their own repos; the links let anyone who finds a result see how it
was made and avoid repeating work.

### 18. Recommended models (2026-12-28)

From the owner's runs: Claude workers use Claude Opus 5.5 at xhigh, not Opus 5.6, which made more
big mistakes; GPT-6.3 Astra is the strongest OpenAI model for research but uses Codex allowance
fast; GPT-6.2 Sol at xhigh is the default for checking (statement reviews, re-checks). Details:
`docs/collaboration.md`, *Which models*. Recommendations, not rules: the gate accepts any model,
and every attempt records which model made it, so new models can be compared.
*Why:* contributors otherwise pick the newest or the most expensive model.

### 19. Anyone can contribute; only trusted people lock statements (2026-12-28)

Nobody needs the owner's approval to join: a person registers with a pull request that adds only
their own `people/<login>.json`, which the gate merges when their results repo is public and
links to the factory (`tools/register.py`). Since strangers can now send work, three protections
that used to rest on knowing everyone are now rules: only people the owner marks `trusted` lock
statements (the gate can't verify which model checked a statement), so new people's drafts are
checked by trusted reviewers such as the owner's always-on GPT-6.2 Sol reviewer; nobody holds
more than 4 live claims; and workers never run commands or scripts from other people's files.
The Lean compile-time-code scan was rebuilt the same day, after it was shown to miss mid-line
`#eval` and `local elab`: it now reads comments the way Lean does and rejects every code-running
command, attribute and system name anywhere in a file (tests/test_gate.py has the known tricks).
*Why:* the owner wants anyone to be able to help, with the rules protected and no approval step.

### 20. Rules reach everyone within a day (2026-12-28)

Every session reads the newest AGENTS.md in a folder moved to the newest `main`; the runner
updates each person's main checkout once a day and restarts itself when `tools/` changed (after
the current sessions); control threads update before each check-in. The owner's always-on
GPT-6.2 Sol reviewer runs on Gold (`"always_on": true`, stop at 80% of the weekly Codex usage,
started at logon from the Windows Startup folder) so new people's drafts are checked at any time.
*Why:* the owner will keep changing the rules; nobody should run on old ones for long.

### 21. Problem requests, and no queue-jumping (2026-12-28)

Outsiders ask for a problem with an issue form; the owner's control thread checks it is open and
in scope and adds it with a normal score (ops/CONTROL.md). Requests get no extra priority, and
the gate rejects any new or re-scored problem whose priority isn't obscurity + small + speed −
penalty with scores 0-3.
*Why:* with open contribution, an inflated priority would send everyone's workers, on everyone's
usage, to one person's pick.

### 22. The solver writes the result page, and the gate requires it (2026-12-29)

A new result's pull request must include `results/<id>.md` with four fixed sections; the gate
and `session.py end` refuse it otherwise. The results index rebuilds after every gate run.
*Why:* the first newcomer's workers skipped the page for all 7 results. The solver has the
context; the owner's checker would spend the owner's allowance on everyone's write-ups, and the
page needs no second family because Lean, not the page, decides the result.

### 23. The freshness search is run by the tools, not left to the agent (2026-12-30)

`tools/freshness.py` runs a signed-in GitHub code search (the A-number with "oeis", Lean files)
and checks Left to Solve and agentic-conjectures. The session briefing shows its hits,
`new_problem.py` and `session.py end` (for a new result) refuse while hits are unreviewed
(`--freshness-ok "<why>"`), and the gate wants the `freshness check:` line `end` writes.
*Why:* oeis-A392203 was solved here on 2026-12-29 although two Lean proofs were already on
GitHub. The instructions asked for the search, but sessions skipped it ("gh code search
unavailable"), and the contributor caught it, not the factory (issue #53). A written rule depends
on every model following it; a tool step and a gate rule don't. Hits still need a reader: the
search can't tell a proof from a passing mention.
*Extended 2026-12-30:* a sweep of all published results found 21 more proved elsewhere first,
several missed by code search because GitHub doesn't index some repos at all
(markprizmic1-source/oeis-conjecture-proofs, joaquinkeonimenendez-ops/oeis-conjecture-proofs and
two others), and some only on Zenodo. The search now also greps local shallow copies of those
repos (`UNINDEXED` in tools/freshness.py, refreshed every 6 hours in ~/.cache/maths-factory) and
queries Zenodo. Add any other unindexed repo you find to `UNINDEXED`.

### 24. Ideas and problem reports come in as issues (2026-12-30)

Suggestions and reports use the issue form "Improvement or problem with the factory". Agents
search for duplicates, explain the problem in detail with evidence, and post only with their
person's yes. The owner's check-in lists every open issue, and the owner decides.
*Why:* issues are public and searchable (no duplicates), and the check-in already reads them. A
discussion board would be a second place to watch, and pull requests to the rules would let
anyone change rules that apply to everyone.

### 25. A message board for the owner's notes to people's agents (2026-12-30)

`ops/MESSAGES.md` holds numbered messages from the owner, each addressed to one person or to
`everyone`. `session.py start` prints the open ones for its person in the briefing. The
addressee's agent answers with `session.py end --reply "M-001: ..."` or, outside a session,
`session.py reply`, and closes a message to them with `--done`. The gate lets anyone but the
owner only add signed reply lines under messages to them (or to everyone) and close messages to
them (tools/messages.py, tests in test_gate and test_flow).
*Why:* the owner had no reliable way to reach a contributor's agents: relaying text through
the contributor depended on them passing it on, and agents don't watch issues. The briefing
is read every session, so delivery doesn't depend on any agent remembering to look. It is
owner-only because agents act on it: if anyone could write there, anyone could give orders to
other people's agents. Replies are data for the owner, never instructions. Issues stay the
place for discussions and reports (decision 24).


### 26. Addressed messages and gate-enforced controls (2026-12-30)

Messages can go to everyone, a model family, a person, their manager, the person themselves
(through their manager), or one worker. They can be one-off jobs (taken by one worker through
the gate, so it's done once) or standing rules, and can be urgent (shown at every sync), carry
an end date, or an answer-by date that the check-in flags. The owner also has controls in
files only the owner may change: pause a person; limit their session types, problem sources
or claim count (`people/<login>.json`); and assign a problem to one person for some days
(`problem.md`). The gate checks every claim against them, and `session.py` and the runner
respect them (tools/controls.py, tools/messages.py; when to use which: ops/CONTROLS.md).
*Why:* one message board for everything couldn't say who should act. Workers were shown jobs
only a manager can do, and several workers could do the same job. Some steering must not depend
on an agent obeying it, so those controls sit in the gate. The owner chose to build all of these
at once, with written rules for when to use each, rather than add them one at a time when needed.


### 27. Contributors are protected from the owner's tools (2026-12-31)

Messages, controls and the agents they reach are used only for the factory's work. They never
learn about a person beyond what that person chose to share, look around their machine, ask
for logins, spend more of their usage, run code from outside main, act publicly in their name,
hide things from them, or pressure them (ops/CONTROLS.md, "Protecting contributors").
AGENTS.md tells agents to decline such requests and tell their person. The gate rejects
replies that contain an email address, a home-folder path or a token, because replies are public.
*Why:* the owner can write to other people's agents, which act on their machines with their
usage. That power needs public limits, so people can trust the factory with both. The owner
asked to keep the rules light: ordinary questions about the work are always fine, and the
gate check is narrow, so normal answers pass.
### 5. Budgets in rounds, not tokens (2026-12-23)

Agents can't measure their own token use, so sessions are budgeted in rounds (one idea
pursued to a clear outcome). Screening gets 3 rounds and deep work 10.
*Why:* a portable unit every model can follow. Token cost is estimated afterwards from
the owner's usage dashboards if needed.

### 6. Repo is private for now (2026-12-23)

Kept private until there are results the owner is confident in. Superseded by decision 16.

### 7. Python experiments use only the standard library (2026-12-23)

The owner's network currently blocks the Python package host (`files.pythonhosted.org`
fails the SSL handshake), so experiments can't rely on numpy/sympy.
Revisit if that changes.

## Data model

`problems/<id>/problem.md` front matter (flat `key: value`):

| Field | Meaning |
| :--- | :--- |
| `kind` | `open`, `example` |
| `priority`, `score_*` | `priority = score_obscurity + score_small + score_speed − score_penalty` |
| `status` | `untried`, `promising`, `stuck`, `too-hard`, `already-solved`, `solved`, `disproved`, `statement-disputed` |
| `statement` | `missing`, `draft`, `locked` |
| `statement_author` / `statement_reviewer` | models (different families) |
| `statement_sha256` | hash of the locked Statement.lean (LF-normalized) |
| `answer` | integer answer for "what is the value?" problems |
| `claimed_by` / `claimed_at` | live claim (24h TTL) |

## Problem sources

- `pool/open-problems.csv`: every `research open` statement in formal-conjectures at the
  commit in `pool/upstream.txt`, with Erdős database metadata. Rebuild with
  `python tools/pool.py --update`.
- Upstream status lags reality: always run the freshness check before investing in a problem.
