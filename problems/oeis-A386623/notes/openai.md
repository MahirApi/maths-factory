# A386623 statement review

## 2026-12-25, round 1

- Compared `problem.md` and `Statement.lean` with the two OEIS entries. The question asks whether any positive integer other than `1` and `1925` has a difference of `1`. The existential quantifier, `0 < k`, and the two exclusions match that question. A difference of `1` already implies membership in A386623 because `1` is a square. [OEIS A386623](https://oeis.org/A386623)
- `A224787` sums the cubes of the prime factors listed with multiplicity. The empty list for `1` gives `0`, and the first sixteen test values match the published data starting at index `1`. The claim casts both operands to integers before subtracting, which gives the ordinary integer difference used by the source. Both source entries start at `1`. [OEIS A224787](https://oeis.org/A224787), [OEIS A386623](https://oeis.org/A386623)
- The remaining examples cover the two numbers named in the comment and the source's worked example at `630`. [OEIS A386623](https://oeis.org/A386623)
- The lock command built `MathsFactory.OeisA386623.Statement` successfully and locked the reviewed draft. The problem status remains `promising` pending proof verification.
