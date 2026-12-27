# oeis-A392203: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (created 2026-01-05, revision 12) still says "It appears that
a(2*n) == 1 (mod 8) and a(2*n+1) == 3 (mod 8) for n >= 1." A web search found the entry and
its sibling A392204, no proof. A389537 (a similar Hanna congruence, mod 4) turned out to be
already proved elsewhere, so a screener should search again (GitHub, "TrureTuring").

Probe: [probe.py](../../../experiments/oeis-A392203/claude/probe.py) (~2 s):
* computes a(n) exactly from the functional equation (one coefficient at a time) and
  reproduces the listed data;
* the mod-8 pattern holds for 2 <= n < 120;
* the polynomial congruence below holds mod 8 (and fails mod 16, as expected).

Proof (informal, complete):
1. Uniqueness. Write A = Sum_{k>=2} a_k x^k. In A(x - A(x)) = Sum_k a_k (x - A)^k, the
   coefficient of x^n is a_n + f(a_2, ..., a_(n-1)): for k >= 2 the power (x - A)^k only
   involves a_j with j <= n - k + 1 <= n - 1 at x^n. The coefficient of x^n on the right is
   [n = 2] + a_(n-1). So a_n is determined by earlier terms over any commutative ring, and in
   particular over Z/8. Reduction Z -> Z/8 commutes with the recursion, so (a_n mod 8) is the
   unique solution with zero constant and linear terms over Z/8.
2. Candidate. R(x) = x^2 (1 + 3x)/(1 - x^2) = x^2 + 3x^3 + x^4 + 3x^5 + ... Then
   u := x - R(x) = Nu/Du with Nu = x - x^2 - 4x^3, Du = 1 - x^2, and
   R(u) = u^2 (1+3u)/(1-u^2), while x^2 + x R(x) = (x^2 + x^3 + 2x^4)/(1 - x^2). All
   denominators have constant term 1, so they are units in (Z/8)[[x]], and R(u) = x^2 + x R(x)
   reduces to the polynomial congruence
     Nu^2 (Du + 3 Nu)(1 - x^2) ≡ (x^2 + x^3 + 2x^4) Du (Du^2 - Nu^2)   (mod 8),
   which probe.py checks coefficient by coefficient (degree 9).
3. By uniqueness, A ≡ R mod 8: a(2n) ≡ 1 and a(2n+1) ≡ 3 (mod 8) for n >= 1.

Lean plan / difficulty: the statement needs composition of power series. Mathlib has
`PowerSeries.subst` (Mathlib.RingTheory.PowerSeries.Substitution, needs a nilpotent constant
coefficient, here 0). A faithful Claim: for every `A : PowerSeries ℤ` with constant and
linear coefficients 0 and `A.subst (X - A) = X^2 + X * A`, the congruences hold for n >= 1
(plus, ideally, that such an A exists and matches the data, via `example`s). The proof must
transport `subst` along `PowerSeries.map (Int.castRingHom (ZMod 8))`, prove the uniqueness of
step 1 at the coefficient level, and verify step 2 in (ZMod 8)[[x]] (multiply out by the unit
denominators). Feasible but laborious, hence speed 1.

Scores: obscurity 2 (two references, Hanna-style congruence, a known genre), small 2 (a
congruence for an explicitly defined series; the proof above is algebra), speed 1 (Lean
power-series composition support is thin).
