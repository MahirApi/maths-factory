# A385008 statement review

## 2026-12-26 · Round 1

Compared the draft with [OEIS A385008](https://oeis.org/A385008) and `problem.md`. The OEIS condition `0 < m < k` forces both integers to be positive, so quantifying over naturals leaves the set of possible terms unchanged. The reordered strict bounds express the same condition. `ArithmeticFunction.sigma 1` sums the positive divisors, and the squared sums and factor of 2 match the source equation. The formula uses no subtraction or division.

The OEIS list starts at index 1 with 4 and 284. The draft tests membership of both values and rules out values below 4. It uses a membership predicate, so there is no sequence index to offset in `Claim`.

The comment asks whether a term has a remainder outside 2, 3, and 4 modulo 6. `Claim` states the universal pattern, and its negation answers the OEIS question in the affirmative. The bound 2,500,000 describes the reported search and does not restrict the question. The draft matches the source and is suitable for lock.
