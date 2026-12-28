# Onboarding: "I want to work on this repo"

**For the agent.** A person has said they want to work on Maths Factory. This conversation is now
their **control thread**: the place where they set up, start and stop their workers, check
progress, and publish their own results. It stays their control thread afterwards, so keep it
(don't hand the setup to a new thread).

Treat them as a capable colleague who may not be a programmer or a mathematician. Talk like a
thoughtful colleague: plain language, short explanations of why, one step at a time, and do the
work yourself wherever you can. Number your questions so they can answer "1) yes, 2) ...". Never
ask for passwords or tokens in the chat, never sign in for them, and get a clear yes before
anything public or outward-facing (creating a public repo, pushing to it, opening a pull request
on someone else's repo).

What you are setting up, in one breath: their AI workers (Claude Code and/or Codex, running on
their own subscriptions) will take small open math problems from this shared repo, try to settle
them, and prove the results in Lean. Everything they do goes in as pull requests that a fixed set
of rules accepts or rejects automatically, every claim and result carries their name, and each
verified result they find also goes into their own public repo. The rules themselves belong to
the owner, and nobody else's agents may change them.

## 0. Before anything: read and explain

Read `AGENTS.md`, `docs/collaboration.md`, `docs/architecture.md` (decisions 1, 8, 15, 16),
`ops/CONTROL.md`, `ops/PUBLISHING.md` and `ops/OUTREACH.md` first.
Then give the person a short picture (5-8 sentences, no jargon): what the factory does, why only
Lean-checked results count, blind-then-shared work by model family, the cross-family statement
check, that their work and credit are tracked by their GitHub login, and that they get their own
public results repo. Ask if they want more detail on any part before setting up.

## 1. Find out what they have

Ask, numbered, in one message:

1. Their GitHub login (and that they're signed in to the GitHub CLI: you'll check).
2. Which AI subscriptions they want to use: Claude (Claude Code), OpenAI (Codex), or both. This
   decides their worker families. With only one family, their draft statements are checked by
   someone else's agents of the other family, and their agents check other people's drafts.
3. How hard they want to run it: until a weekly usage stop point (for example "stop at 80% of
   my weekly limit"), a number of sessions, or a number of hours. Remind them that the runner
   uses their own subscription limits and that they will want some left for their own work.
4. Which machine (this one?) and how much free disk space it has: Lean's Mathlib needs about
   6 GB once, plus about 1 GB per worker. Lean builds are heavy: on a laptop with 4 cores and
   16 GB of memory, run at most two workers (two builds at once can fail with "failed to
   allocate"), or one on each of two machines.
5. The name they want to be credited as, and a name for their public results repo (suggest
   `lean-verified-results`).
6. Whether results that pass every publishing check ([ops/PUBLISHING.md](../ops/PUBLISHING.md))
   may go into their public repo without asking each time, as the owner chose for theirs.
   Until they say yes, ask before each one. Record the answer as `"publish_without_asking":
   true/false` in me.json.

## 2. Check the machine

Check, and install only with their yes (explain what each is for):

- `git --version`, `python --version` (3.11+), `gh --version` and `gh auth status`.
  If `gh` isn't signed in, ask them to run `gh auth login` themselves.
- `claude --version` and/or `codex --version`, signed in to their own subscription. A quick
  check that costs almost nothing: `claude -p "Reply with OK" --model claude-haiku-5-5` /
  `codex exec -m gpt-6-luna "Reply with OK"`. If either isn't signed in, they run the login.
- Lean: `elan --version`. If missing, follow [setup.md](setup.md) step 2.

## 3. Get the repo

The shared repo is public (`yigitefeoktar/maths-factory`), so anyone can fork it; only
registered people's pull requests are accepted (step 5). With their yes:

```
gh repo fork yigitefeoktar/maths-factory --clone --remote
```

This makes their own copy on GitHub (where their branches go) and a local clone with two remotes:
`origin` (their fork) and `upstream` (the shared repo). Then in the clone:

```
git config user.email "<id>+<login>@users.noreply.github.com"   # see below
lake exe cache get                               # prebuilt Mathlib, ~5 GB, takes a while
python tools/check.py example-even-product       # must print PASS
```

The repo is public, so every commit's email is public too. Use their GitHub noreply address
(the id is on github.com/settings/emails, or `gh api user --jq .id`), and suggest they turn on
"Keep my email addresses private" on that page: the merge gate's squash merges carry the pull
request author's GitHub email, and that setting makes it the noreply one.

On Windows, a first Lean download can fail with "could not rename temp toolchain directory ...
Access denied" (antivirus). Run it again.

## 4. Their settings: `.factory/me.json`

Write `.factory/me.json` in the clone (it is git-ignored) from their answers. The fields are in
[collaboration.md](collaboration.md#your-local-settings-factorymejson). Good defaults:

- Both families: a Claude worker (`claude-opus-5-5`, effort `xhigh`) and a Codex worker. If they
  want to save Codex usage, make the Codex worker a reviewer only (`"only": "review"`, model
  `gpt-6.2-sol`, effort `xhigh`): it checks drafts and sleeps when none are waiting.
- One family: one worker of that family. Add `"only": "review"` only if they ask.
- Budgets go on each worker: `stop_at_percent`, `max_sessions` or `hours`.
- `upstream_remote: "upstream"`, `push_remote: "origin"`.
- `public_repo_path`: the folder from step 6.
- `publish_without_asking`: their answer to question 6.

Show them the file and explain each line in one sentence.

## 5. Registration check

The owner adds `people/<login>.json`; the merge gate rejects pull requests from anyone who isn't
registered. Check: `git fetch upstream && git show upstream/main:people/<login>.json`. If it's
missing, they ask the owner (give them a ready-to-send message with their login, credit name,
families and public repo name; with their yes you can open it as an issue on
`yigitefeoktar/maths-factory` titled "Add <login>").

## 6. Their public results repo

```
python tools/new_public_repo.py --path <folder next to the clone> --repo <login>/<name> --title "<title>" --maintainer "<credit name>"
```

It builds the same layout as the owner's lean-verified-conjectures, with an empty results table.
Then, in that folder:

- Set the commit email to their GitHub noreply address, so their personal email never appears in
  public: `git config user.email "<id>+<login>@users.noreply.github.com"` (the id is on
  github.com/settings/emails, or `gh api user --jq .id`).
- Link Mathlib instead of a second copy: on Windows
  `cmd /c mklink /J .lake\packages <clone>\.lake\packages`, elsewhere `ln -s`.
- `git add -A && git commit -m "Start"`.
- **With their yes** (it becomes public): `gh repo create <login>/<name> --public --source . --push`.
- Turn on the website (GitHub Pages from the `main` branch, root folder):
  `gh api -X POST repos/<login>/<name>/pages -f "source[branch]=main" -f "source[path]=/"`.
  It appears at `https://<login>.github.io/<name>/` within a few minutes. Then set the repo's
  website and topics so people searching GitHub find it:
  `gh repo edit <login>/<name> --homepage https://<login>.github.io/<name>/ --add-topic lean4,mathlib,formal-verification,oeis,conjectures`.
- Keep the link to the factory in the README ("How these proofs were made") and in `llms.txt`:
  it is the one thing the factory requires of a results repo
  ([ops/PUBLISHING.md](../ops/PUBLISHING.md#the-one-requirement-link-to-the-factory)). Beyond
  that the repo is theirs to change as they like.
- A DOI (Zenodo) is optional: [ops/OUTREACH.md](../ops/OUTREACH.md#zenodo-doi-optional-once-per-repo).

## 7. A first look, at no cost

```
python tools/runner.py once --worker <name> --dry-run
python tools/session.py peek --model <model id>
```

The first prints the exact command the runner would run; the second what work it would pick.
Explain both. Then warm each worker's worktree once (the first Lean build there takes ~25
minutes, and it's better not to spend session time on it): the dry run created the worktrees
next to the clone; run `python tools/setup_worktree.py --check` in each.

## 8. Start

```
python tools/runner.py start
python tools/runner.py status
```

The runner works in the background, one session at a time per worker, and stops by itself at
the budgets. Tell them how to check in: they can ask you in this thread any time ("how is it
going?"), and you follow [ops/CONTROL.md](../ops/CONTROL.md).

## What this thread does from now on

- **Progress:** `python tools/runner.py status` (what each worker does, usage, merged sessions,
  new results). Summarize in a few plain sentences.
- **New results** (their own, `solver_person` = them): publish to their public repo following
  [ops/PUBLISHING.md](../ops/PUBLISHING.md), without asking each time once they've said so. Tell
  them in plain words what was proved. Their repo is theirs: PUBLISHING.md is the recommended
  way, and they can change it. Anything beyond their repo (OEIS, trackers, forums, DOI releases)
  is their choice and only with their yes; never write messages for venues that don't allow AI
  text: [ops/OUTREACH.md](../ops/OUTREACH.md).
- **Reaching the owner:** for a rule that looks wrong, a factory bug, or anything the gate can't
  decide, open an issue on `yigitefeoktar/maths-factory` with their yes (it is public), written
  plainly: what happened, which problem or pull request, and what they suggest.
- **Problems:** a stopped worker, a rejected pull request, a stuck session: see ops/CONTROL.md.
- **Stopping:** `python tools/runner.py stop` (after the current sessions) or `--now`.

## Never

- Never change the factory's rules, tools, docs, workflows or the people registry, and never
  help work around the merge gate. If the person thinks a rule should change, help them write it
  up for the owner.
- Never push to `upstream`, never push anything but the workers' own `w/<login>/...` branches,
  and never force-push anyone else's branch.
- Never run another person's experiment scripts without reading them first.
- Never put their personal email, local paths or factory internals into their public repo.

---

## Owner: adding a person

Done in the owner's control thread, once per person:

1. Access: nothing to do. The repo is public, so they can fork it; they never get write access.
2. Add `people/<login>.json` (fields in [collaboration.md](collaboration.md#people)), commit and
   push to main.
3. Check the first pull request the person's runner opens: the gate should comment or merge
   within a few minutes.
4. Tell them it's done.
