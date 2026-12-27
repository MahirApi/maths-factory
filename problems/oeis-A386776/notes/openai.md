# OEIS A386776 review

## Round 1, 2026-12-26

The draft counts each positive divisor of `n` once if `d ^ d` and `d ^ n` have the same remainder modulo `n`. This agrees with the OEIS definition and its reference programs. The entry starts at `n = 1`, and the draft's example compares `a (i + 1)` with the zero-based list entry `i`. All 86 displayed terms match the list in Lean. [OEIS A386776](https://oeis.org/A386776)

The condition `1 < n ∧ ¬ n.Prime` ranges over exactly the composite natural numbers. The equality `a n = 2` is exact. `Claim` is the negative answer to Robert Israel's existence question, and `¬ Claim` is the affirmative answer by classical logic. The draft matches the source and the problem description.

The statement build passed, including the examples, and `lock_statement.py` recorded the lock. The next research session can run the proof checker against the locked statement.
