
## 2026-12-26 review, round 1 (gpt-6.2-sol)

- Compared `IsTerm` with [OEIS A365849](https://oeis.org/A365849/internal) and the triangular-number formula in [OEIS A000217](https://oeis.org/A000217/internal). The triangular index ranges over all naturals, including zero. The division by 2 is exact because one of the consecutive factors is even. Each factor of the term is prime and has remainder 3 modulo 4, and the factors must be distinct.
- The [indexed data](https://oeis.org/A365849/b365849.txt) start at 1 and list 21, 253, 1081, 13861, and 34453 in order. The draft checks that each of these five values is a member and that 21 is the least member. Excluding 21 therefore gives exactly the terms with index at least 2, even if only finitely many terms exist.
- `Claim` applies the stated remainder 1 modulo 36 to every term in that range. The draft is faithful to the source and meets the criteria for locking.
