# oeis-A001157 — claude notes

Claim (Sun, OEIS A001157, Oct 15 2015): for every k >= 2 the numbers
sigma_k(n)/n^k = sigma_{-k}(n) = sum_{d|n} d^{-k}, n >= 1, have pairwise distinct
fractional parts. Since 1 <= sigma_{-k}(n) < zeta(k) <= zeta(2) < 2, this is the same as
injectivity of n -> sigma_{-k}(n) (no "k-powerful friendly pairs").

## Round 1 (2026-12-31, screen, blind, claude-opus-5-5)

**Freshness.** `tools/freshness.py` could not be run in this autopilot (Bash command not
allowed for this worker); the orchestrator's signed-in GitHub search and a separate paper search
were supplied in the briefing. Checked: OEIS A001157 page (WebFetch, today) has no comment
saying the conjecture was proved, disproved or checked to a bound. Briefing's paper search:
formal-conjectures `OEIS/1157.lean` still `research open`; Defant (arXiv 1506.05416),
Luo (1803.10816), Gaussian-integer paper (2004.13487) only show special n solitary / study
ranges. Recent AI-assisted partial work (not verified by me, only summaries in the briefing):
Yi Yu Zenodo 24803489 (squarefree, prime powers, p^a q), tugra/sun-conjecture-research
(collision at k = d t lifts to exponent d; prime k suffice, k = 2 gives all even k),
Ranbaixin/palomar-a001157 and a001157-support-bounds (a collision needs >= 22 changed primes in
one case), open-math-agents PRs (sub-steps). All of these say the full conjecture is open.
Verdict: open, but actively attacked by several groups, and the full claim looks hard.

**Statement.** Wrote `MathsFactory/OeisA001157/Statement.lean`, adapted verbatim from
upstream `conjecture` (`Claim : Prop`, `ArithmeticFunction.sigma k`, `Int.fract` over ℚ,
`0 < n₁`, `0 < n₂`, `n₁ ≠ n₂`, `2 ≤ k`). Kept the sequence `a` with three `rfl` checks
(a 1 = 1, a 2 = 5, a 4 = 21). Builds (`lake build MathsFactory.OeisA001157.Statement`, OK).
Set `statement: draft`, `statement_author: claude-opus-5-5`. Needs review by another family.

**Computation.** `experiments/oeis-A001157/claude/collisions_hash.py N k...`: complete exact
search. Buckets n by h(n) = sigma_k(n) * n^{-k} mod P (P = 2^61 - 1; equal rationals have
equal h), every bucket coincidence would be confirmed with Fractions.
Result: **no collision for 1 <= m < n <= 5*10^6, for k = 2, 3, 5, 7** (and no hash
coincidence at all). Runtimes: k=2 896 s, k=3 400 s, k=5 185 s, k=7 208 s (this PC).
(By the briefing's reported lifting argument, prime k plus k = 2 are the important cases.)
An earlier float-sorting script `collisions.py` is slow for k >= 3 (values pile up near 1);
it confirmed k = 2, n <= 10^5 only. Use `collisions_hash.py`.

**Assessment.** No counterexample by brute force; a full proof would need a genuinely new idea
(the equation prod_p (1 - p^{-k(a_p+1)})/(1 - p^{-k}) equal for two exponent vectors), and
others have spent weeks only getting partial structure. Small-scale results here would mostly
duplicate the existing partial work.

**Next to try (if any round is spent):** (1) an elementary Lean-provable special case, e.g. the
claim restricted to n₁ | n₂ (strict monotonicity on proper multiples: sigma_{-k}(dn) > sigma_{-k}(n)),
or to prime powers; (2) the p-adic argument: the largest prime power exactly in the
denominator of the reduced fraction. Otherwise mark `stuck`/`too-hard`.
