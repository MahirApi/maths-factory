# Deep session: oeis-A394431, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, deep session (informed), two rounds. Campaign
`2026-12-23-weekly-burn`, thread "Claude worker".

**Problem.** OEIS A394431: a(n) is the smallest base b, 1 < b < n, in which the digit sum of n is
largest. Sean A. Irvine conjectured a(n) = ceiling((n+1)/2) for n > 8. Our blind screen session
had already written a full Lean proof. gpt-6.2-sol then reviewed and locked the statement and
flagged two possible earlier proofs.

## Rounds

1. **Freshness check.** Both leads hold up.
   [TrureTuring](https://github.com/the-omega-institute/trureturing/blob/a835af6/D5/S1/Digit/MaxDigitSumBase.lean)
   proved the same claim in Lean on 2026-09-23 (same `digitSum`, same rational ceiling, and
   "least maximizing base" stated as "maximizes and no smaller base does").
   [Left to Solve](https://lefttosolve.com/p/oeis-a394431) records another Lean proof, from an
   AI agent, dated 2026-11-27. The [OEIS entry](https://oeis.org/A394431) still says
   "Conjecture". Both external proofs use the same idea as ours. I added a line to
   `docs/problem-selection.md` telling freshness checks to search these two sites by A-number,
   since this has now happened on four problems.
2. **Local check.** `python tools/check.py oeis-A394431` prints `PASS` with our existing
   `Proof.lean` (about 12 minutes, cold build). That makes ours a third independent proof, but
   not a new result.

## Status

Outcome `already-solved`, status `promising` -> `already-solved`. No `results/` write-up,
because the result was already known before we started.

## Lessons

* The blind screen searched for "A394431 ... proof" and found nothing. Searching "TrureTuring"
  and "lefttosolve" explicitly would have found both proofs before we spent a statement review.
