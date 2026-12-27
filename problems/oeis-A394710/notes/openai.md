# OpenAI notes

## 2026-12-26 — statement review, round 1

- Compared `Statement.lean` and the plain-English claim with the comment and worked example in [OEIS A394710](https://oeis.org/A394710). There is no upstream Lean file. The sequence heading allows arbitrary positive exponents. The comment asks about the case where all exponents are 1, as illustrated by the sum for 12.
- `n.properDivisors` includes 1 for `n > 1` and excludes `n`. Each `m.divisors.card` counts all positive divisors of that proper divisor `m`, including `m` itself. The finite sum counts each proper divisor once. The Lean example uses the same five divisors of 12 and the same five counts as OEIS.
- The claim quantifies over positive naturals, including 1, whose proper-divisor sum is 0. Excluding 0 matches the source's positive domain and avoids the empty-sum equality at 0. The OEIS offset labels the position of the first listed term. The positive domain comes from the divisor-count problem itself.
- The equivalence states both that 12 qualifies and that every positive integer that qualifies is 12. There is no subtraction, division, or sequence index in the claim.
- The lock command built the Lean statement and its examples and recorded hash `4daec41e69b6c5ab…` without edits to the statement. The next session can check the proof against this lock.
