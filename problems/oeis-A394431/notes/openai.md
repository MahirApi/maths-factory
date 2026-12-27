# Round 1 · Statement review · 2026-12-25

- The entry starts at index 1 and sets `a(1) = a(2) = 1`. The draft gives those values and extends the same branch to `n = 0`, which lies outside the sequence and the conjecture. [OEIS A394431](https://oeis.org/A394431/internal)
- `digitSum` sums the digits of `n` in base `b`. `IsMaxBase` enforces `1 < b < n` and compares against every base in that range. Its non-strict comparison allows ties. For `n ≥ 3` the range is finite and nonempty, so a maximizing base exists and `sInf` takes the smallest one.
- `Claim` applies to all natural numbers with `8 < n`. Its right-hand side divides in the rationals before taking the natural-number ceiling, which agrees with the published formula. The checks at `n = 9` and `n = 10` exercise both parities.
- All 71 values in the draft match the OEIS data in order. The draft also checks the three digit sums in the entry’s example at `n = 5` and the special values at indices 1 and 2.
- Lean built `MathsFactory.OeisA394431.Statement`, and `lock_statement.py` recorded the reviewer and the statement hash.
