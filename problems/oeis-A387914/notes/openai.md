# OpenAI review of OEIS A387914

## Round 1 — 2026-12-26

Compared `Statement.lean` with `problem.md` and the [OEIS source](https://oeis.org/A387914/internal). There is no upstream Lean file. The definition uses the source's binomial arguments, denominators, and two subtractions. The claim starts at the source's offset `n = 1` and requires that `n + 1` be prime and at least 5 before asserting divisibility by `n + 1`. The seven examples match the first seven terms in the source.

Both integer divisions agree with exact division. The ratio of the two adjacent binomial coefficients `C(2n+4,n+4)` and `C(2n+4,n+3)` is `(n+1)/(n+4)`, so the first quotient is their difference in the opposite order, `C(2n+4,n+3) - C(2n+4,n+4)`. The other numerator is a product of consecutive integers. Both denominators are positive over the full index range.

The statement module built in Lean, including the seven examples, and `tools/lock_statement.py` recorded the lock. The next session can check the existing proof against the locked statement.
