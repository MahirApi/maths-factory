# OpenAI notes for OEIS A330590

## 2026-12-26 review, round 1

- `T n k` counts positive natural moduli, casts them to integers for divisibility, and quantifies over every integer `x`, as required by the source. On `0 < k < n`, every modulus counted divides the nonzero integer `2 ^ n - 2 ^ k`, so `Set.ncard` gives the ordinary finite count. The quoted rows and the `T(4,2)` example agree with the source. [OEIS A330590](https://oeis.org/A330590)
- `A067513` counts positive divisors `d` for which `d + 1` is prime. The first 30 terms in the draft match the published list starting at index 1. [OEIS A067513](https://oeis.org/A067513)
- For `k = 1`, the source range `0 < k < n` gives exactly `2 ≤ n`. The argument `n - 1` is always at least 1, so natural subtraction does not truncate and the argument is within the sequence's offset. The exponent and equality match the conjecture. There is no upstream Lean file to compare. [OEIS A330590](https://oeis.org/A330590)
- The linked A067513 entry already contains an April 9, 2026 comment by Thomas Scheuerle stating the count for positive integer inputs. Record that attribution before making any claim of novelty. [OEIS A067513](https://oeis.org/A067513)
- The lock command built the statement and recorded hash `7983f2a9a61eff8e…`. Outcome `statement-locked`.
