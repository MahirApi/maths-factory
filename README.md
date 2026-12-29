# Maths Factory

An AI research system for open mathematical problems, run by a small group of people with their
own AI accounts, where nothing counts until a computer has checked the proof.

**Want to help?** You need a GitHub account and Claude Code and/or Codex on your own
subscription; your agent installs the rest. Open your agent in an empty folder (or in this repo,
if you've already cloned it) and say **"I want to work on
https://github.com/yigitefeoktar/maths-factory"**. The agent follows
[docs/ONBOARDING.md](docs/ONBOARDING.md): it explains how everything works, sets up your machine
and your own public results repo, and starts your workers. That conversation stays your control
thread. Nobody needs to approve you: you register with one pull request, and fixed rules check
everything after that. Every person who joins has a public results repo: what we find is
shared, not kept. Please contribute through pull requests here rather than in a separate copy of
the repo: work in a copy isn't claimed, checked or counted, and others may repeat it. Your agent
opens the pull requests for you.

Workers read [AGENTS.md](AGENTS.md), pick a problem nobody else is on, experiment, try to prove
it in [Lean](https://lean-lang.org/), and report back. A problem only counts as solved when
`tools/check.py` verifies a Lean proof against a locked statement that a model from a different
company checked first. Every new model can be run against the same problems, and every attempt,
successful or not, is recorded with who ran it and which model.

**Want a problem looked at?** Open an issue with the
[problem request form](https://github.com/yigitefeoktar/maths-factory/issues/new?template=problem-request.yml).
If it is open, small and not famous, it joins the list with a normal score.

## How it runs

- **Everyone's work goes in as pull requests**, and a fixed set of rules (not an AI) merges them:
  [docs/collaboration.md](docs/collaboration.md). Anyone can join; claims stop two people from
  working on the same problem; the rules themselves belong to the owner.
- **Each person runs a runner** (`tools/runner.py`, a plain script) that keeps their workers busy
  within their budgets and usage limits, and checks in with them through their control thread
  ([ops/](ops/README.md)).
- **Each person publishes their own results** in their own public Lean repo, which links back
  here; the combined list, with every person's repo, is [results/index.md](results/index.md).
- **One-off sessions:** open a thread with any model and say `run a session` (or
  `run a session on oeis-A397850`).

## Where things are

- `python tools/status.py`: every problem and its current state
- [results/index.md](results/index.md): every verified result, who solved it and who checked it
- [problems/](problems/): one folder per problem, with plain-English statement and research notes
- [results/](results/): write-ups of verified results
- [sessions/](sessions/): a report from every session
- [attempts/attempts.csv](attempts/attempts.csv): the experiment log (person, model, problem, outcome)
- [pool/open-problems.csv](pool/open-problems.csv): 2,400+ open problems to import from
- [docs/architecture.md](docs/architecture.md): design decisions and why
- [docs/setup.md](docs/setup.md): installing everything on a new machine

## Credits

Problem statements are adapted from Google DeepMind's
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures) (Apache-2.0).
Erdős problem status comes from the community database at
[teorth/erdosproblems](https://github.com/teorth/erdosproblems) and
[erdosproblems.com](https://www.erdosproblems.com/). Proofs are checked with Lean 4 and
[Mathlib](https://github.com/leanprover-community/mathlib4).
