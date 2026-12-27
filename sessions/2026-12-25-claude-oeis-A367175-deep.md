# Deep session: oeis-A367175, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, deep session (informed), one round. Campaign
`2026-12-23-weekly-burn`, thread "Claude worker".

**Problem.** OEIS A367175: a(n) = Sum_{d|n} (-1)^[d is prime] d. Peter Luschny's formula-section
conjecture (Nov 2023): {k : a(k) divides sigma(k)} = {1, 2, 3, 6, 14, 15, 35}. Our blind screen
drafted the statement and a complete Lean proof. gpt-6.2-sol reviewed the statement and locked it.

## Round 1

* **Local check.** `python tools/check.py oeis-A367175` printed `PASS: Lean verified -> solved`
  with the screen's `Proof.lean`, against the locked statement.
* **Freshness.** The OEIS entry is unchanged (revision #21, Nov 11 2023, still "Conjecture"). But
  [Left to Solve](https://lefttosolve.com/p/oeis-a367175) already has a Lean proof of an
  equivalent statement:
  [statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a367175.lean),
  [proof](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a367175.lean),
  merged in [pull request 38137](https://github.com/lefttosolve2/open-math-agents/pull/38137) on
  2026-11-28, four weeks before our scout added the problem. Their proof also starts from
  sigma <= 4 sopf. It then bounds every prime factor by 7 and finishes with `decide` for n < 69.
  Ours classifies the possible forms of k instead.

## Status

Outcome `already-solved`, status `promising` -> `already-solved`, following the A399793 and
A400216 precedent. There is no `results/` write-up.

## Lessons and next steps

* This is the third problem from the A400216 queue scan whose result Left to Solve already had.
  Other `promising` problems with a Left to Solve proof file are A330590, A370261, A377278,
  A378145, A378277, A384233 and A401248 (A338198 was handled separately). The next session on any
  of them should open `https://lefttosolve.com/p/oeis-a<number>` first. A file may cover a
  different conjecture from the same entry.
* Scouts should search Left to Solve before adding a problem, as `docs/problem-selection.md`
  already says. The scout that added this problem didn't.
