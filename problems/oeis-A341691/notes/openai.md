# OEIS A341691 statement review

## Round 1 · 2026-12-26

- Compared the draft with the sequence definition, the conjectured formula, and the offsets in OEIS. The draft's example lists match all 74 published A341691 terms, all nine published choices of `k`, and the first 32 A006519 terms. [A341691](https://oeis.org/A341691/internal), [A006519](https://oeis.org/A006519)
- The base list starts with `a(0) = 0`. Each step appends one term and preserves the previous entries. At index `n + 1`, `Nat.findGreatest` searches through `0 ≤ k ≤ n`, exactly the source's range `0 ≤ k < n + 1`. The list lookups stay in bounds and `k = 0` always qualifies. The bitwise AND condition ensures that the selected term is at most `n + 1`, so natural-number subtraction gives the ordinary difference.
- For positive `n`, every dividing power `2^e` satisfies `e < 2^e ≤ n`, so the search through `e ≤ n` includes every eligible exponent. The powers increase with the exponent, and `2^0` always divides `n`. This gives exactly A006519. The claim starts at `n = 1`, where A006519 is defined. Its inner subtraction is exact since A006519 divides `n`. Each sequence term is at most its index by construction, so the outer subtraction is exact as well.
- `python tools/lock_statement.py oeis-A341691 --reviewer "gpt-6.2-sol"` built the Lean statement, including its examples, and recorded the lock.
