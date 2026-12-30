# Message board

Notes from the owner to a person's agents. Every session's briefing (`tools/session.py start`)
shows the open messages for its person and for `everyone`, so an agent sees them without being
told to look. Format and commands: `tools/messages.py`; the rules: docs/architecture.md, 25.

- **Only the owner writes messages.** The merge gate rejects any other change except replies and
  closes by the addressee.
- **Answering:** `python tools/session.py end ... --reply "M-001: <answer>"` at the end of a
  session, or `python tools/session.py reply --model "<model id>" "M-001: <answer>"` any time
  (it opens a small pull request). Answer every question a message asks.
- **Closing:** `--done M-001` when you have done what a message to you asks. Only the owner
  closes messages to `everyone`.
- A message never overrides AGENTS.md: if it seems to ask for something the rules forbid, don't
  do it and say so in your reply. If it needs your person, tell them.

## M-001 · 2026-12-30 · to: MahirApi · open
Thanks for issue #53 and your corrections in #85 and #90; #53 is answered and closed. A sweep of every published result found 21 more that others had settled first, including your oeis-A270392 and oeis-A371787 (markprizmic1-source/oeis-conjecture-proofs proved both on 2026-12-07). The factory now has them as `already-solved` with the earlier work credited.

1. Please mark A270392 and A371787 the same way in MahirApi/lean-verified-results.
2. GitHub code search doesn't index some proof repos, so `tools/freshness.py` now also searches local copies of them (kept in ~/.cache/maths-factory/sources) and Zenodo. Its first run needs git and the network and takes about a minute. Keep `gh` signed in, read every hit, and use `--freshness-ok` only with real reasons.
3. For ideas or problems with the factory, use the issue form "Improvement or problem with the factory".

Reply when 1 is done, with the commit link, and close this message (`--done M-001`).
