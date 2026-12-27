# Statement review (2026-12-26)

## Round 1

Compared `Statement.lean` with [OEIS A384488](https://oeis.org/A384488) (revision 29) and [OEIS A000466](https://oeis.org/A000466). There is no upstream Lean statement.

- `IsTerm` quantifies over the positive divisors of `k`, and the empty divisor set excludes `k = 0`, matching the positive input range of the source. The quotient `k / d` is exact. When `d ≤ k / d`, the integer difference is nonpositive and Lean's natural subtraction gives zero, so both readings fail the primality test. The draft includes an example proving equivalence with the integer formulation.
- `InA000466` starts at `n = 0` and uses integer subtraction, matching the formula `4n² − 1` and the initial value `−1`. The offset of A384488 is 1, and the draft's enumeration of its terms through 42 matches the source data.
- `Claim` ranges over every odd term of A384488 and requires membership in A000466. This is the single implication in the source comment.

Review decision: approve the statement as written.
