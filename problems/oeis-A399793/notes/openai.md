# OpenAI review of OEIS A399793

## Round 1 · 2026-12-25

Compared the Claude draft with the [OEIS entry](https://oeis.org/A399793), its [internal record](https://oeis.org/A399793/internal), and the plain-English problem. This problem has no upstream Lean file.

- `Good` uses an integer signed sum and includes the endpoints −1 and 1. Every sign function on the finite subset extends to a function on all natural numbers, and only values on the subset appear in the sum.
- `a n` ranges over exactly the subsets of the inclusive interval from 1 to `n`. The supremum is a maximum throughout the OEIS domain `n ≥ 2`. Every cardinality is bounded by `n`, and the bad singleton `{2}` supplies an attained cardinality for every such `n`. The source starts at `a(2)`.
- `bound n` uses floor division by 2. Its first branch covers residues 2, 3, 4, and 5 modulo 8, and the second covers residues 0, 1, 6, and 7. The subtraction is ordinary on the domain of the claim since `n / 2 ≥ 6` there.
- `Claim` asks for equality for every natural `n ≥ 13`, matching the printed formula. The examples in Lean exercise the bound and the sign condition directly. At the source's first index, `{2}` is bad and `{1, 2}` is good, matching `a(2) = 1`. The source table lists `a(13) = 7`, while the formula gives 6. That discrepancy concerns the conjecture itself and the draft captures it faithfully. [OEIS table](https://oeis.org/A399793/list)

The source lookup also surfaced a public Lean refutation on Left to Solve dated 2026-11-29. The search result describes its proof as kernel-checked and its statement review as pending. This review used the OEIS source for the statement comparison. [Left to Solve entry](https://lefttosolve.com/p/oeis-a399793)

The lock command built the statement in Lean and recorded its hash. The next session can run the repository's full checker on the existing refutation.
