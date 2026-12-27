# OpenAI notes on A384337

## 2026-12-26, round 1

Compared `InSeq` and `Claim` with the [OEIS entry](https://oeis.org/A384337).
The definition keeps the strict inequality `k < m`, both divisibility conditions,
and the cubic powers. Quantifying over natural numbers also allows `k = 0`,
which cannot satisfy `0 | m^3 + 1` because `m^3 + 1` is positive. The sequence
starts at index 1. `Claim` says no term is divisible by 4, the negative answer
to the question in the entry.

A Python check of the 11 stated witnesses confirmed all their divisibility
conditions. A finite search for `1 <= k <= 14`, with `k < m <= k^3 + 1`,
returned exactly `1, 2, 3, 5, 9, 14` as in the entry. The lock command built
`Statement.lean` in Lean, including its examples, and recorded the reviewed
statement hash. The proof was outside the scope of this review.
