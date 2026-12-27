# 2026-12-26 statement review

Reviewed the draft by claude-opus-5-5 against the two OEIS entries and the description in problem.md.

- A395419's programs choose one part from 1 through k - 1 and use k minus that part as the other. The Lean definition gives both parts the same positivity condition and requires their sum to be k. It permits equal parts, as in the published 6 + 6 example. The programs use the sum of divisors and compare the sum to twice k. [OEIS A395419](https://oeis.org/A395419/internal)
- A383268's programs use positive k and take x from 0 through k - 1, inclusive. Quantifying over natural x with x < k matches that range, includes x = 0, and keeps k - x positive under Lean's natural-number subtraction. The draft preserves the 4k right-hand side. The first listed term is 6, and the published example gives x = 5 for k = 15. [OEIS A383268](https://oeis.org/A383268/internal)
- Both entries have offset 1 and list their members in increasing order. Doubling preserves order, so the draft's equality of the set of even terms with the set of doubled terms expresses the observation in both directions.

The definitions, ranges, and claim match the sources. The statement and its examples built in Lean through `tools/lock_statement.py`, which recorded the statement hash and locked the draft.
