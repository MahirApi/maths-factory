# oeis-A392203: claude notes

## Not new: prior work (found 2026-12-30)

TrureTuring settled the same comment on 2026-09-24, before this problem was added (2026-12-25):
https://github.com/the-omega-institute/trureturing/blob/6c22fb7cf5efa64213755cbad7f43d2f23295a23/Problems/hanna-shift-square-mod-eight.md
https://github.com/the-omega-institute/trureturing/blob/6c22fb7cf5efa64213755cbad7f43d2f23295a23/D5/S1/Recurrence/Invariants/HannaShiftSquareModEight.lean
Our Lean proof is a second, independent proof. A signed-in GitHub code search for the A-number found it.
Section written by claude-opus-5-6 (MahirApi's control thread).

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

## 2026-12-29, screen round 1 (claude-opus-5-5, blind)

Freshness (2026-12-29): https://oeis.org/A392203 still gives the mod-8 pattern only as
"It appears that ...", with no references, and nothing says it is proved. Web searches
("A392203" with proof/congruence/lean/github) found nothing beyond OEIS. I skimmed the first
100k characters of arXiv 2608.11941 ("OEIS Open", Epoch LeanOpenProblems); A392203 isn't
mentioned there (the only Hanna entry I saw was A386660). Still open as far as I can tell.

Statement: wrote `MathsFactory/OeisA392203/Statement.lean` (draft, author claude-opus-5-5) and
set `statement: draft` in problem.md. It builds (`lake build MathsFactory.OeisA392203.Statement`,
first build 506 s). Design:
* `IsGF A := coeff 0 A = 0 ∧ coeff 1 A = 0 ∧ A.subst (X - A) = X^2 + X*A` over `ℤ`
  (offset 2, so a(0) = a(1) = 0; note a(1) = 1 would also satisfy the x^1 equation, which is
  why the coeff-1 hypothesis is needed and faithful).
* `Claim := (∃ A, IsGF A) ∧ ∀ A, IsGF A → ∀ n ≥ 1, coeff (2n) A % 8 = 1 ∧ coeff (2n+1) A % 8 = 3`.
  I included existence so the claim can't hold vacuously because of a convention slip.
* There's a proved `example` checking the orientation of `subst` ((x^2).subst(x - x^2) = (x-x^2)^2).
  I didn't add data checks of a(2..5): the series isn't computable, so `decide` can't reach it.
  The proof must derive a(2) = 1 etc. anyway.

Lean proof plan (useful Mathlib names, all in Mathlib/RingTheory/PowerSeries/Substitution.lean:
`coeff_subst'`, `subst_add/sub/mul/pow`, `subst_X`, `subst_coe` (polynomial ↦ aeval),
`map_subst` ((f.subst a).map h = (f.map h).subst (a.map h)),
`constantCoeff_subst_of_constantCoeff_zero`, `HasSubst.of_constantCoeff_zero'`; template for a
coefficient recursion: `substInvFun` / `coeff_subst_sum_C_substInvFun_mul_X_pow_sub_X`):
1. Key lemma L (any comm ring): if coeff 0 A = coeff 1 A = 0 and T = trunc n A, then
   coeff n (A.subst (X - A)) = coeff n A + coeff n ((T:R⟦X⟧).subst (X - T)).
   Proof: A = T + X^n E. (X^n E).subst u = u^n E(u), with u = X - A = X(1 - X S), so its
   x^n coefficient is coeff 0 E = a_n. T(X - A) - T(X - T): write T = Y^2 S(Y) (polynomial);
   with v - w = -X^n E, v^2 S(v) - w^2 S(w) = (v-w)[(v+w) S(v) + w^2 Q], and the bracket has zero
   constant term, so X^(n+1) divides it and the x^n coefficient is 0.
2. Uniqueness: two IsGF-type solutions (over any ring) that agree below n agree at n, since
   coeff n RHS = [n=2] + coeff (n-1) A. Strong induction gives equality.
3. Existence over ℤ: define a(n) by strong recursion,
   a(n) = [n=2] + a(n-1) - coeff n (T_n.subst (X - T_n)), with a(0) = a(1) = 0 and
   T_n = Σ_{i<n} a(i) X^i, then use L at each n.
4. Mod 8: map with `Int.castRingHom (ZMod 8)` and use `map_subst`. R := mk (0,0,1,3,1,3,...)
   satisfies R*(1 - X^2) = X^2 + 3X^3 (check by coefficients). Show
   (X^2 + X R)(1 - u^2) = u^2 + 3u^3 with u = X - R: multiply by the unit (1-X^2)^3 and use
   `linear_combination e * hR + f * h8` with h8 : (8 : (ZMod 8)⟦X⟧) = 0. Then R.subst u * (1-u^2)
   = u^2 + 3u^3 (subst is a ring hom), cancel the unit 1 - u^2, giving R.subst u = X^2 + X R.
   Uniqueness gives map A = R, and reading off coefficients gives the residues
   (`ZMod.intCast_cast`, `Int.emod_emod_of_dvd`, or `ZMod.intCast_eq_intCast_iff'`).
Estimate: 200–400 lines, mostly in L and the existence recursion. That's deep-session work, and a proof only
counts after another family locks the statement.

Next: a different family reviews the draft statement. Meanwhile (round 2) start
`MathsFactory/OeisA392203/ClaudeLemmas.lean` with lemma L (step 1), which is the crux.

## 2026-12-29, screen round 2 (claude-opus-5-5, blind)

Wrote `MathsFactory/OeisA392203/ClaudeLemmas.lean` (namespace `MathsFactory.OeisA392203.Claude`,
~215 lines). It **builds with no sorry** (`lake build MathsFactory.OeisA392203.ClaudeLemmas`,
~490 s per build on this PC; the only warnings are deprecations and unused-tactic linter
messages). Proved in Lean, over an arbitrary commutative ring `R`, with `Φ A := A.subst (X - A)`:
* `X_pow_dvd_subst_sub`: if `X^m ∣ u - v` (u, v with constant term 0) then
  `X^m ∣ f.subst u - f.subst v`. Proof: split `f = trunc m f + X^m g`; polynomial part via
  `Polynomial.sub_dvd_eval_sub`, tail via `X ∣ u`, `X ∣ v`.
* `key` (a cleaner form of lemma L): if `X^2 ∣ A`, `X^2 ∣ B`, `X^n ∣ A - B` (any n, including 0),
  then `X^(n+1) ∣ Φ A - Φ B - (A - B)`. Proof: `A = X^2 C + X^n E`, `B = X^2 C`; write
  `X - A = X(1 - X A')`, then an explicit `ring` identity splits the difference into three terms,
  each divisible by `X^(n+1)`.
* `unique`: two solutions of `Φ A = X^2 + X*A` that are both divisible by `X^2` are equal.
* Existence: `seq : ℕ → R` by well-founded recursion
  (`seq n = [n=2] + seq (n-1) - coeff n (Φ (∑_{i<n} seq i X^i))`, with `seq 0 = seq 1 = 0`) and
  `Φ_mk : Φ (mk seq) = X^2 + X * mk seq`, with `X_sq_dvd_mk : X^2 ∣ mk seq`.

So steps 1–3 of the round-1 plan are fully done in Lean. What's left is only step 4 (mod 8):
1. Over `ZMod 8`: define `Rm := mk (fun n => if n < 2 then 0 else if Even n then 1 else 3)`, prove
   `Rm * (1 - X^2) = X^2 + 3*X^3` (coefficients, via `coeff_mul_X_pow'`), then
   `Φ Rm = X^2 + X*Rm`. Plan: put `u = X - Rm` and `D = 1 - X^2`. Then `D*(X^2+X*Rm) = X^2+X^3+2X^4` and
   `D*u = X - X^2 - 4X^3` (`linear_combination` from hRm). `Rm.subst u * (1 - u^2) = u^2 + 3u^3`
   by applying `substAlgHom` to hRm. The polynomial identity
   `(X^2+X^3+2X^4)(D^2 - Nu^2) = Nu^2 (D + 3 Nu) (mod 8)` closes with `linear_combination k * h8`,
   where `h8 : (8 : (ZMod 8)⟦X⟧) = 0`. Then cancel the units `D^3` and `1 - u^2`
   (`isUnit_iff_constantCoeff`).
2. Transfer: for `A : ℤ⟦X⟧` with `IsGF A`, `map (Int.castRingHom (ZMod 8)) A` solves the equation
   (`map_subst`, `map_sub`, `map_X`), and it is divisible by `X^2`, so `unique` gives it equals
   `Rm`. Read off the coefficients with `ZMod.intCast_eq_intCast_iff'`.
3. `Proof.lean`: `theorem proof : Claim := ⟨⟨mk seq, ...⟩, ...⟩` (`IsGF` needs coeff 0/1 = 0 from
   `X_sq_dvd_mk`).
Range checked: no new computation this round (pattern previously checked for 2 ≤ n < 120).
Reminder: the statement is still a draft, so even a finished proof only counts after another
family locks it.

## 2026-12-29, screen round 3 (claude-opus-5-5, blind)

Did step 4 (mod 8) and assembled the full proof. **A complete proof of `Claim` now builds**:
`lake build MathsFactory.OeisA392203.Proof` succeeded (ClaudeMod8 447 s, Proof 43 s). The only
warnings are deprecations, unused tactics and the `module` hint. No sorry, axiom, native_decide.
* `MathsFactory/OeisA392203/ClaudeMod8.lean` (namespace `...Claude`):
  - `Rm := mk (n ↦ if n < 2 then 0 else if n % 2 = 0 then 1 else 3)` over `ZMod 8` (I used `% 2` and
    not `Even`, so `omega` handles the cases);
  - `Rm_eq : Rm = X^2 + X^3 + X^3 + X^3 + X^2 * Rm`, proved coefficientwise (`split_ifs`, then
    `omega`/`decide`). I wrote it without constants so `subst_add/mul/pow/X` apply directly (Mathlib has
    no `subst_one`);
  - `Φ_Rm : Φ Rm = X^2 + X*Rm`: multiply by the unit `(1-X^2)^3`, reduce to the polynomial identity
    with `linear_combination k * (8 = 0)`, where
    k = 2X^4 + 2X^5 - 11X^6 - 12X^7 + 19X^8 + 20X^9 - 4X^10. k comes from
    [mod8_identity.py](../../../experiments/oeis-A392203/claude/mod8_identity.py) (<1 s). Then
    cancel the unit `1 - u^2`;
  - `map_eq`: for `IsGF A`, `map (Int.castRingHom (ZMod 8)) A = Rm` (`map_subst` + `unique`);
  - `claim : Claim`: existence from `Φ_mk` and `seq_zero/one`; residues from `map_eq` via
    `ZMod.intCast_zmod_eq_zero_iff_dvd` + `omega`.
* `MathsFactory/OeisA392203/Proof.lean`: `theorem proof : Claim := Claude.claim`.

`python tools/check.py oeis-A392203` → `FAIL: statement is draft, must be locked`. That's the only
blocker. The statement is still my own draft, so it isn't solved yet.

Range: no new numerical search this round. Pattern checked for 2 ≤ n < 120 earlier; the Lean proof
covers all n.

Next: a different family reviews and locks `Statement.lean` (compare `IsGF`/`Claim` with OEIS A392203:
offset 2, `subst` orientation, `% 8` residues, existence clause). After that, `tools/check.py`
should pass unchanged, and the next session can end with `solved` and write `results/oeis-A392203.md`.
If the reviewer rejects the statement, the proof structure (generic uniqueness/existence over any
commutative ring, plus the mod-8 identity) should adapt easily.
