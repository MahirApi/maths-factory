## 2026-12-26 — Round 1: cross-family statement review

Compared the draft by claude-opus-5-5 with the first question in [OEIS A401105](https://oeis.org/A401105) and with the problem record. The Lean definition starts at index zero and uses the common exponent stated by OEIS. The conditions `Prime` and `≠ 2` select odd primes. The order `p < q` selects one orientation of each unordered pair and enforces distinctness.

The bound `k + 3 ≤ n` captures the source's exponent range, including the empty range for `n < 3`, without truncated subtraction. The finite search bounds lose no representation: each prime is strictly below the sum `2^n` because each summand is positive, and the exponent bound implies `k ≤ n`.

The claim ranges over all odd primes and allows the given prime to occur in either position at any index. The two Lean examples match the first six counts and the five representations at index 5 in the source.

Lean built the statement and checked both examples. The draft is now locked under checksum `338f17ad9b0a8f6a...`.
