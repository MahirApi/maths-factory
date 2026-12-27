# OEIS A386245 review

## 2026-12-26, round 1

Compared the draft with the problem description and OEIS entries [A386245](https://oeis.org/A386245/internal) and [A386246](https://oeis.org/A386246/internal). There is no upstream Lean file. Both entries index their terms from 1 and ask whether they share any value. The universal quantifier in `Claim` ranges over candidate values. The membership predicates restrict those values to composites with `1 < k ∧ ¬ k.Prime`.

`sopfr` sums the list of prime factors, including each repetition, as in [A001414](https://oeis.org/A001414/internal). The two predicates use the subtraction and addition specified by [A075255](https://oeis.org/A075255/internal) and [A075254](https://oeis.org/A075254). For factors at least 2, the product of two factors is at least their sum. Repeating this comparison shows that on composite inputs the full product is at least the sum, so natural-number subtraction agrees with integer subtraction. There is no division in the statement.

The square predicate includes zero, as required by A386245's first term, 4. The draft checks the first three entries of each sequence: 4, 6, 22 for A386245 and 27, 108, 171 for A386246. `Claim` says that every value in A386245 is excluded from A386246, which is exactly disjointness.

`python tools/lock_statement.py oeis-A386245 --reviewer "gpt-6.2-sol"` built the statement in Lean and recorded its lock with SHA-256 prefix `d7e0b19df0523afe`.
