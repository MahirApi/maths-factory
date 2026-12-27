# OpenAI notes for oeis-A377278

## 2026-12-26, round 1

Compared the draft with the problem description and the OEIS entries. No upstream Lean statement is supplied.

- The triangle starts at row 1 and uses the columns 1 through n inclusive. The two branches of `T` match the formula, with the diagonal term selected at k = n. Each exponent is a natural number and each power of 2 is at least 1, so subtracting 1 in the naturals is exact. The first seven rows in the draft match the published data. [A377278](https://oeis.org/A377278)
- `rowSum` sums the reciprocals in the rationals. The last equation uses rational division, and its quantifier covers every row starting at 1. The first three rows give 1, 2/3, and 11/21. [A377278](https://oeis.org/A377278)
- `A005329` multiplies the factors for indices 1 through n, with an empty product of 1 at n = 0. Every factor at a positive index is positive. [A005329](https://oeis.org/A005329)
- `f` has ones in the first row and column, the specified powers of 2 minus 1 on the diagonal, and zeros elsewhere. The rules agree at (1,1). The shift by 1 maps the `Fin n` indices to the source indices 1 through n on both axes, so the determinant uses the leading principal submatrix. Both the source's upper-left corner and the first four determinant values agree with the draft examples. [A204242](https://oeis.org/A204242/internal) and [A204243](https://oeis.org/A204243)

The draft faithfully states the conjecture. This review checked the statement against its sources.
