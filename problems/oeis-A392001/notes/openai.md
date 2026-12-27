
## 2026-12-26 review, round 1

Compared the draft with the OEIS definitions, data, and formula. Both entries start at index 1. A392001's program tests positive inputs, and the draft's examples match its first 20 terms. The oddness test on a prime power of positive exponent picks out exactly the powers of odd primes, and the second test applies to all prime powers of the form 2k + 1. [OEIS A392001](https://oeis.org/A392001/internal)

A045979 uses the reduced denominator of the Bernoulli number at index 2m. The draft's examples check membership at 1 and exclusion at 2 and 3. [OEIS A045979](https://oeis.org/A045979)

The Lean claim excludes exactly 1 and 13 from A045979 and requires every remaining term to belong to A392001. Both entries list their values in increasing order, so this membership condition gives the stated subsequence relation. The statement built in Lean and the lock tool recorded hash prefix `cbd1c700c0917624`. A later session can check the proposed disproof against the locked claim.
