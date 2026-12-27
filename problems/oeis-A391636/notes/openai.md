# OpenAI review of OEIS A391636

## Round 1 (2026-12-26)

The draft matches the problem description and both OEIS entries. A088116 sums one product per decimal digit position, counting repeated digits by position. The Lean definition enumerates every valid index once. `Nat.digits` and `Nat.ofDigits` both use least-significant digits first, so `eraseIdx` removes the intended digit and the remaining digits keep their relative order. The `getD` fallback is unreachable within the index range. Leading zeros left by deletion preserve the resulting number, and an empty list gives zero. The arithmetic uses natural-number sums, products and powers.

A391636 lists 36 first, with sequence offset 1. Its sample program starts with positive inputs, and the A088116 entry explicitly mentions zero as a fixed point before these families. The guard `0 < k` matches the domain of A391636. The natural-number exponent covers every `j >= 0`, and the disjunction preserves both families. The forward implication captures the open question and the reverse implication records the OEIS comment that both families give terms for every exponent. The displayed expression for the second family in the OEIS comment contains the typo `134^j`. The draft quotes it as printed and uses the correct digit-deletion definition and the correct 1314 example.

The draft includes the published A088116 example `a(1234) = 1366`, the initial A088116 data from index 0, the published A391636 example at 1314, and a bounded check of the first three positive fixed points. The lock tool successfully built the statement and examples in Lean and recorded the hash beginning `727fd33ced085ae9`.

Sources [OEIS A391636](https://oeis.org/A391636/internal) and [OEIS A088116](https://oeis.org/A088116/internal).
