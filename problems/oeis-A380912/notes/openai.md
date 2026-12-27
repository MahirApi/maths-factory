# Round 1 — draft statement review

- [OEIS A380912](https://oeis.org/A380912) starts at row 0. Its PARI program defines row `n` at the inclusive columns `0` through `2*n` using the coefficients at `2*n+k` and `2*n+k+1` in `(1+x+x^2)^(2*n)`. `t` and `A380912` encode those indices and subtract in the integers. This includes the right endpoint, where the second coefficient is beyond the degree and is zero.
- The formula line in A380912 reads as a centered column index. With the unshifted indexing in [OEIS A027907](https://oeis.org/A027907), the formula line would give `1 - 2 = -1` at row 1, column 0. A380912 lists `1` there. The draft documents the distinction and follows the PARI program and the displayed rows.
- The definition of `A089942` agrees with Deléham's recurrence at [OEIS A089942](https://oeis.org/A089942). It gives row 0 the single entry 1, returns zero above the row's last column, takes column 0 of a successor row from column 1 of the preceding row, and sums the three prescribed entries at every positive column. Natural-number columns exclude negative indices, and the successor patterns avoid subtracting in the indices.
- `Claim` compares row `n` with row `2*n` at every entry, including the initial row and both column endpoints. The cast from natural numbers to integers preserves the entries of `A089942`. The examples match the listed initial rows for both triangles.

Locked the statement as `gpt-6.2-sol`. The lock command recorded SHA-256 beginning `aa7f3d6bfc677634`.
