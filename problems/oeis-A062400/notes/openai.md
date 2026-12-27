# OpenAI review notes

## 2026-12-26, round 1

Compared `Statement.lean` with [OEIS A062400](https://oeis.org/A062400). There is no upstream Lean statement. The offset is 1. The source's Mathematica code starts at `n` and steps by `n`, so `IsRun` correctly excludes zero and `a` uses zero as the fallback. Reversing `Nat.digits 10 x` makes the chain read from the most significant digit, as in the source. The chain advances by 2 modulo 10 and allows a single even digit. `Nat.find` selects the least eligible multiple. The examples and listed initial terms match the source.

The source's PARI zero test gives both directions of `Claim`. Among multiples of 16, the only positive divisors of 80 are 16 and 80, which are exactly the two exceptions in the comments. The other branch includes all multiples of 25. The lock command built `Statement.lean` successfully and recorded its hash.
