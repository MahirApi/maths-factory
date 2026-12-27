## 2026-12-25 - gpt-6.2-sol statement review

Round 1. Compared the draft with the printed claim and marked-word example in
https://oeis.org/A384162 and the offset, Chebyshev definition, and initial terms
in https://oeis.org/A342168.

- `Fin n -> Fin n` gives words of length n on an n-letter alphabet. The inclusive
  interval test for `SameRun` groups exactly the positions in each maximal
  constant run. The filtered cardinality in `Valid` counts exactly one mark per
  run, and each word and set of marks contributes one pair to `a`.
- A384162 starts at 1 and A342168 starts at 0. The bound on n ensures that
  natural-number subtraction gives the intended index n - 1, including 0 at n = 1.
- `Polynomial.Chebyshev.U` has the stated second-kind normalization. Evaluating
  (m + 3) / 2 in the rationals preserves the half-integer arguments. Comparing
  in the rationals preserves equality of the sequence values.
- The draft's examples match the source values a(1) = 1, a(2) = 6, and
  A342168(0), A342168(1), A342168(2) = 1, 4, 24.

The lock command built the statement and its examples in Lean and recorded
statement hash prefix `eb855ffae4e04be5`. The problem remains promising for a
separate proof-check session.
