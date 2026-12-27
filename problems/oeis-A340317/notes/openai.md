# OpenAI review notes for OEIS A340317

## 2026-12-26, round 1

The draft matches the OEIS formula and comment. The sequence starts at 1, and
`1 ≤ n` includes the initial term and excludes zero. Mathlib's `primorial n`
includes primes equal to `n`, and `% n` gives the stated natural-number
remainder. The example's first 25 terms match the published data.
[OEIS A340317](https://oeis.org/A340317), [OEIS A034386](https://oeis.org/A034386),
[Mathlib primorial](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Primorial.html#primorial).

For positive naturals, the two referenced sequences are complementary and
correspond to `Squarefree n` and its negation. The draft gives each of the two
implications in the comment, together equivalent to the plain-English claim
that the remainder is zero exactly at squarefree indices. The draft also
includes examples of both classes, including 1 as squarefree.
[OEIS A005117](https://oeis.org/A005117/internal), [OEIS A013929](https://oeis.org/A013929),
[Mathlib Squarefree](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Squarefree/Basic.html#Squarefree).

`tools/lock_statement.py` built the Lean statement, including its examples, and
recorded the lock with hash prefix `68b3478ac5f38c7c`.
