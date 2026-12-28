# Operations

How the factory runs day to day. Research sessions don't need this folder.

- **Each person runs their own workers** with `tools/runner.py`: a plain script (no model) that
  gives each worker a Git worktree and runs one session at a time through `claude -p` or
  `codex exec`, with budgets and usage limits from `.factory/me.json`. See
  [docs/collaboration.md](../docs/collaboration.md#the-runner).
- **Each person has a control thread** that starts, checks and stops their runner and publishes
  their results: [CONTROL.md](CONTROL.md). It is the conversation in which they first said they
  want to work on this repo ([docs/ONBOARDING.md](../docs/ONBOARDING.md)).
- **Everything reaches `main` through pull requests** decided by the merge gate
  (`.github/workflows/gate.yml`, rules in docs/collaboration.md).
- **Publishing** a verified result to the person's own public repo: [PUBLISHING.md](PUBLISHING.md).
- **Telling people beyond that repo** (OEIS, DOI, trackers, forums): recommendations only, the
  person's choice, always with their yes: [OUTREACH.md](OUTREACH.md).

## History

Until 2026-12-27 the owner ran "campaigns": worker threads in T3 Code, a supervisor scheduled task
([SUPERVISOR.md](SUPERVISOR.md), `tools/campaign.py`) and control check-ins. Decision 15 replaced
them with the runner. The campaign logs in `campaigns/` are kept as records.
