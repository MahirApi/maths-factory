# Statement review — 2026-12-25

## Round 1

Compared the draft with the zero-based offsets, initial vertex example, data, and formulas in all three OEIS entries. The draft uses the ordered vertices from the shared example. That order determines the continuation, since each new vertex is the opposite apex across the face of the preceding tetrahedron. Reflection fixes that face and preserves all distances, so each step again gives a regular tetrahedron with noncollinear faces. This keeps the denominator of the plane reflection nonzero at every step.

The coordinate indices are 0, 1, and 2 for x, y, and z. The scaling is 1 through index 3 and `3^(n-3)` starting at index 4. The checked examples reproduce the ten listed vertices and the ten corresponding scaled terms in each entry. All coefficients, signs, and exponents in the three generating functions match. The denominators have constant terms 1, 1, and -1, so multiplying through by each denominator is equivalent to the stated quotient in formal power series. [A400216](https://oeis.org/A400216), [A400217](https://oeis.org/A400217), [A400218](https://oeis.org/A400218).

Lean built `MathsFactory.OeisA400216.Statement` and the lock command recorded the reviewed statement. The problem status for this review is `promising`. The next session can verify the proof against the locked claim.
