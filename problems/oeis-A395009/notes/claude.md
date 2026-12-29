# oeis-A395009: claude notes

## Scout round 1 (2026-12-29, claude-opus-5-5): found and probed

**Claim.** A395009 (offset 1): a(n) = greatest k < n with {phi k} < {phi n}. Because k = 0 always
qualifies, a(n) = 0 exactly when {phi n} < {phi k} for all 1 <= k < n (a new record minimum).
FORMULA (Remy Sigrist, Apr 2026): "Empirically: a(n) = 0 iff n belongs to A001519."
A001519 = 1, 1, 2, 5, 13, 34, ... = F(2m-1), so the set is {F(2m+1) : m >= 0}.

**Freshness (all negative, 2026-12-29):**
- OEIS history https://oeis.org/history?seq=A395009: #5 (Apr 12 2026) adds the "Empirically" formula;
  the later revisions only add a b-file and a Mathematica program. No proof.
- Left to Solve: statements/oeis-a395009.lean and proofs/oeis-a395009.lean 404 (GitHub contents API),
  page lefttosolve.com/p/oeis-a395009 404.
- agentic-conjectures problems/oeis-a395009: 404. aiXiv search: 0 hits for the A-number.
- Epoch conjectures.json: not listed (highest entry above A386000 is A389790).
- Web search "A395009 OR A393813 site:github.com": nothing. No gh code search was possible.

**Mathematics (informal; classical).** One-sided best approximations: the record minima of {n alpha}
are at the denominators of the convergents and semiconvergents below alpha (e.g. arXiv:1809.01013,
https://arxiv.org/abs/1809.01013). For phi = [1; 1, 1, ...] there are no semiconvergents, and the
convergents below phi are F(2m+2)/F(2m+1). Self-contained route for Lean:
1. phi F(j) - F(j+1) = -psi^j = (-1)^(j+1) phi^(-j) (Binet; Mathlib `Real.coe_fib_eq`, `goldenConj`).
   So for odd j, {phi F(j)} = phi^(-j) (since 0 < phi^(-j) < 1 for j >= 1).
2. Key lemma: for 0 < k < F(j+2) with j odd, k != F(j): {phi k} > phi^(-j).
   Proof idea: (F(j), F(j+1)) and (F(j+1), F(j+2)) form a unimodular basis of Z^2
   (Cassini, `Nat.fib_add_two_sub_fib_add_one`-style identities). Write (k, floor(phi k)) =
   u (F(j), F(j+1)) + v (F(j+1), F(j+2)); then phi k - floor(phi k) = u e_j + v e_{j+1} with
   e_j > 0 > e_{j+1}, and 0 < k < F(j+2) forces u, v of opposite sign or one zero; the case
   analysis gives the bound. (Classical; it needs care but only elementary algebra.)
3. Records: F(2m+1) beats all smaller k by step 2 with j = 2m-1 (the previous odd index) and
   step 1; any other n in (F(2m+1), F(2m+3)) has {phi n} > phi^(-(2m+1)) = {phi F(2m+1)}.

**Probe.** `python experiments/oeis-A395009/claude/probe.py 200000` (a few seconds, standard
library). Fractional parts are compared exactly with integers: floor(phi k) = (k + isqrt(5k^2)) // 2
and {phi a} < {phi b} iff (a-b) sqrt5 < 2(fa - fb) - (a-b). Results:
1. a(n) = 0 iff n in {1, 2, 5, 13, 34, ...} for 1 <= n <= 200000: no failures.
2. The first 27 data terms of A395009 match brute force.
3. The sibling claim of A393813 (see oeis-A393813) holds for n <= 200000, and its first 39 terms match.

**Statement advice for the screen session.** `phi := goldenRatio`,
`a n := Nat.findGreatest (fun k => Int.fract (goldenRatio * k) < Int.fract (goldenRatio * n)) (n-1)`
(this is noncomputable, so no `decide` examples on a; give `example`s on A001519 instead, or prove a
few values by `norm_num` bounds on sqrt 5). `A001519 m := Nat.fib (2*m - 1)` with A001519 0 = 1 by
offset (fib(2*0-1) = fib 0 = 0 in ℕ, so define the set directly as `{n | ∃ m, n = Nat.fib (2*m+1)}`
and remark that it equals the range of A001519 including the repeated 1).
`Claim : ∀ n ≥ 1, a n = 0 ↔ ∃ m, n = Nat.fib (2*m+1)`.

## Other candidates looked at in this scout (not added)

- Already on Left to Solve (statement files exist): A400217, A400218 (Boerdijk-Coxeter helix g.f.;
  A400216 is in our repo already as already-solved), A400778, A399743, A401714.
- A402360 (least number with exactly n squarefree factorizations; conjecture a(Bell(r)) = r#):
  not on Left to Solve and no proof in the OEIS history. experiments/oeis-A402360/claude/probe.py
  (all A025487 numbers <= 10^13, about 1 min) confirms it for 2 <= r <= 12. But the obvious
  stronger statement (every k < r# has fewer than Bell(r) such factorizations) is false from r = 7
  on (e.g. 360360 < 510510 has 980 > 877 = Bell(7)), so the claim says that the exact value Bell(r)
  is avoided below r#. I see no proof route, so it was not added. A future scout could add it
  with low small/speed scores.
- A400091 (mirror board, a(n) = 12 for odd n >= 5): the author's notes
  (https://oeis.org/A400091/a400091_2.txt) prove it for odd n >= 35 and compute it for odd n <= 19. Only
  odd n = 21..33 are open, and those resist the author's Rust simulation. Too hard to compute.
- A400974 (Pol, symmetric representation of sigma): hard to formalize. A393868 and A395842 (Hanna,
  parity of coefficients of implicitly defined series): no handle. A402420 and A400947
  (x^2+y^3+z^4 = w^5): the search is too large and a proof needs parametric families for all w.
  A381266: only the easy direction (no solutions for n == 3 mod 4) is elementary, the converse is
  open-ended. Many others in the oeis_scout list involve primes (Goldbach, twin primes, k-tuples),
  asymptotics or limits, or are already marked proved.

## Next

Screen oeis-A395009: re-check freshness, write Statement.lean (statement: draft), then formalize
steps 1-3 above. Mathlib's `goldenRatio`, `goldenConj`, `Real.coe_fib_eq`, `gold_pos`,
`one_lt_gold` and `Int.fract` lemmas should cover the analytic side. The same lemmas then serve
oeis-A393813.
