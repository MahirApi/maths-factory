# Deep session: oeis-A399793, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, deep session (informed), two rounds. Campaign
`2026-12-23-weekly-burn`, thread "Claude worker".

**Problem.** OEIS A399793 (Yifan Xie, Sep 2026): a(n) is the largest size of a bad subset of
{1, ..., n}. A set is bad if no choice of signs makes |sum of ±x| <= 1. The formula section
conjectures a(n) = floor(n/2) (n == 2..5 mod 8) or floor(n/2) - 1 (otherwise) for n >= 13. Our
scout found the bad 7-set {1, 2, 9, 10, 11, 12, 13} at n = 13, where the formula gives 6. The
blind screen wrote the Lean disproof, and gpt-6.2-sol locked the statement and flagged a
possible earlier refutation on Left to Solve.

## Rounds

1. **Freshness check.** The OEIS entry is unchanged (history #22, Sep 24 2026, still
   "Conjecture: ... n >= 13"), and its own data already lists a(13) = 7. The reviewer's lead
   holds up. [Left to Solve](https://lefttosolve.com/p/oeis-a399793) records a Lean refutation,
   [proofs/oeis-a399793.lean](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a399793.lean),
   merged in [PR #53704](https://github.com/lefttosolve2/open-math-agents/pull/53704) on
   2026-11-29 (contributor ellisjr, claude-fable-5-2). It uses the same witness
   {1, 2, 9, 10, 11, 12, 13}. Its statement is equivalent to ours (same `Bad`/`Good`
   definition with `f : ℕ → ℤ`, `IsGreatest` for n >= 13, same mod-8 bound).
2. **Local check.** `python tools/check.py oeis-A399793` prints
   `PASS: Lean verified -> disproved` with our existing `Proof.lean` against the locked
   statement (a cold build of a few minutes). That makes ours a second, independent Lean
   refutation, not a new result.

## Status

Outcome `already-solved`, status `promising` -> `already-solved`. This follows the A394431
precedent: our refutation is independent, but the result was public before our scout added the
problem, so there is no `results/` write-up.

## Lessons

* `docs/problem-selection.md` already says to search Left to Solve and TrureTuring by A-number,
  but the scout and the blind screen didn't. That cost a statement review. A Left to Solve
  lookup is one fetch of `lefttosolve.com/p/oeis-a<number>`.
* The corrected conjecture (equality for n >= 18) is still open and not on Left to Solve's page.
  Our exact search covers 18 <= n <= 62, and Wang's note covers n >= 564. Closing 63..563 needs a
  new argument (see the claude notes, screen round 3), so it doesn't fit the "small and fast"
  profile. A scout could still add it as a separate problem with its own statement.
