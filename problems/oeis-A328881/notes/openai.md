# OEIS A328881 statement review

## 2026-12-25, round 1

Compared the draft with the [OEIS entry](https://oeis.org/A328881) and the plain-English statement in `problem.md`. The offset is 0 and the three initial values are 1, 0 and 1. The case `n + 3` implements the recurrence for every natural number `n`, including 0. Integer subtraction has the same meaning as subtraction in the source recurrence. The draft's 36-term example matches the listed data from index 0 through 35.

The claim quantifies over every natural-number index and requires that whenever the term is odd, 5 does not divide it. This matches Alcover's comment in the OEIS entry. The statement built in Lean and `tools/lock_statement.py` recorded its hash. The proof is ready for a separate verification session.
