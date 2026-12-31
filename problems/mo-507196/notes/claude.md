# mo-507196: claude notes

## 2026-12-31 scout (claude-opus-5-5, worker claude3), round 1

**Lead.** MathOverflow 507196 (Marcel K. Goh, 2026-01-19), "Which (if any) of these sumset
inequalities hold?". Statements 3, 3', 3'' were refuted by Fedor Petrov in comments. Statements 1
and 2 got no comment and no answer at fetch time. This problem takes Statement 2 by itself:
for all finite A, B ⊂ ℝ, |(A+B)·A| ≥ |B·A|. (It implies Statement 1 via B = hA.)

**Freshness (searched the fact, not the question id):**
- WebSearch: `"(A+B)A" sumset product set inequality |(A+B)·A| ≥ |A·B| finite sets reals`.
  Hits were the Balog-type bound |A(A+A)| ≫ |A|^{3/2+c}, Chang's "Sum and product of different sets"
  and Hart–Niziolek. None of them compares |A(A+B)| with |AB|.
- WebSearch: the question title plus "mathoverflow". Only general sumset papers came back.
- arXiv API: `all:sumset AND all:product AND all:"A(A+A)"`, and also `all:"A(A+B)"`. Nothing relevant.
- Crossref: `product set of sumset A(A+A) lower bound monotone`. Nothing relevant.
- `tools/new_problem.py` reported no GitHub hits.

**Probe (scripts in experiments/mo-507196/claude/, all ran in seconds):**
- `probe.py 6`: tested Statement 2 on all integer sets A, B ⊂ [-6,6] with |A|, |B| ≤ 3, and
  Statement 1 on all A ⊂ [-6,6] with |A| ≤ 4 and h ≤ 3. 0 failures.
- `probe2.py 4 3 200000`: used the rational grid {p/q : |p| ≤ 4, q ≤ 3} (19 points). It checked
  every |A| = 2, |B| ≤ 3 case, plus 200000 random pairs (|A| ≤ 4, |B| ≤ 6, seed 507196). 0 failures.
- `probe3.py`: tried A = {1,t} and {1,t,t²} (t = p/q, |p| ≤ 6, q ≤ 4), with B an AP (various
  differences, including t−1) or a GP with ratio t, length ≤ 7. 0 failures. The smallest margin
  is 0, e.g. A = {1, 1/4}, B = AP from −3/2 with difference −3/4 and length 6, so equality happens.

**Thoughts.** For A = {1,t}, (A+B)A = U ∪ tU with U = B + {1,t}, and BA = B ∪ tB. Since
|U| ≥ |B| + 1, a counterexample needs U to overlap tU much more than B overlaps tB. That
suggests looking at sets that are nearly geometric in one place and nearly arithmetic in
another. A = {−1, 1} cannot give a counterexample: there (A+B)A = S ∪ −S with S = B ± 1.

**Next.** In a screen: run a hill-climbing search over larger sets (|B| up to 10, A = {1,t}),
scored by the margin. Also try A containing 0, or of mixed sign. Look for an injection proof
when A ⊂ (0,∞), for example by ordering both sets by the largest element of A. If a
counterexample turns up, it is easy to check in Lean with `decide` over ℚ-valued Finsets.

## 2026-12-31 screen (claude-opus-5-5, worker claude3), round 1: COUNTEREXAMPLE

**Result (verified in Lean against my own draft statement; needs review by another family).**
A = {-1, 1, 2},
B = {-27, -25, -24, -23, -22, -21, -20, -19, -18, -17, -16, -15, -14, -9, -7, -6, -5, -4,
1, 3, 4, 5, 11, 13} (24 integers). Then |(A+B)·A| = |B·A| − 1, so Statement 2 is false.
The 37-element first hit was rechecked with exact `Fraction` arithmetic:
|(A+B)A| = 76 < 77 = |BA|. The 24-element set has margin −1 (minimize.py).

**Freshness.** I could not fetch the MathOverflow thread (WebFetch refuses mathoverflow.net),
and a WebSearch for the thread or Statement 2 found nothing. The topic search run for this
session (OpenAlex, Crossref, arXiv, WebSearch) found no source that settles the claim.
Someone with a browser should still check whether a comment on MO 507196 added since
2026-01-19 already gives a counterexample.

**How the example was found.**
1. First I tested the "LEAD" from the paper-search briefing: the cubic-field construction
   t³ = t − 1, A of 4 elements, B a box with u ≡ −1 mod 3 (`cubic.py`). It gives **no
   counterexample** for N ≤ 12, N = 16, 24, 32, 40. The margin stays about +12 N² to +15 N².
   The predicted N³ loss is real but tiny: one element of A, 1 + t − t², has norm −5, so the
   fourfold density is only 1/135. The boundary terms of order N² dominate far beyond N = 40.
2. I tried a variant in the plastic field (t³ = t + 1, 2 inert, A = {1, t⁻¹, t⁻³} units,
   `plastic.py`). The margin is positive and grows. **Why:** with 3 dilates the triple
   intersection enters inclusion–exclusion with a plus sign. Fewer triple points in BA make BA
   smaller, not larger. The mechanism needs an even number of dilates.
3. Then I ran a direct simulated annealing over B ⊂ [−30, 30] ∩ ℤ for 13 small integer sets A
   (`anneal.py 30 20000 2`, about 2 minutes). Scaling (A, B) → (qA, qB) means integer sets
   cover all rational examples. A = {−1, 1, 2} gave margin −1 with |B| = 37. Greedy removal
   plus size-penalised annealing (`minimize.py 30 15000`) reached |B| = 24 for A = {−1, 1, 2}.
   Negation gives the same for A = {−1, 1, −2}. A = {−1, 2, 3} works with |B| = 26.
   Best margins found for the other A, all ≥ 0: {1,2}: 1, {1,3}: 1, {1,−2}: 2, {2,3}: 1,
   {1,2,4}: 1, {1,2,3}: 0, {1,3,9}: 4, {1,2,4,8}: 4, {1,2,3,6}: 2, {±1,±2}: 6,
   {2,3,4,6}: 9, {1,2,3,4}: 5. No counterexample was found with A = {−1,1,3}, {−2,1,2} or
   {±1,±2} in that run. All of these are search results, not proofs of the inequality.

**Lean.** I wrote `MathsFactory/Mo507196/Statement.lean` as a draft (`Claim : ∀ A B : Finset ℝ,
((A + B) * A).card ≥ (B * A).card`, pointwise ops; it includes an `example` check of the
notation). `Proof.lean` proves `¬ Claim`. It computes the two cardinalities over ℤ with
`decide +kernel`, then transfers them to ℝ with `Finset.image_add`, `Finset.image_mul` and
`card_image_of_injective` for `Int.castRingHom ℝ`. `lake build MathsFactory.Mo507196.Proof`
succeeds; the `decide` step takes about 10 minutes, the same as plain `decide` with a high
maxRecDepth. `tools/check.py mo-507196` FAILS only because the statement is not locked
(`statement: draft`).

**Next.** A different family should review and lock Statement.lean. It follows the MO wording
literally. Empty sets are allowed, and both sides are 0 for them, which does not matter. Then
re-run `tools/check.py mo-507196`, and if it passes, write results/mo-507196.md and record
`disproved`. Optional: find a smaller B (try |A| = 3 sets with mixed signs, larger L) so the
kernel `decide` runs faster. This example does not refute Statement 1
(|((h+1)A)A| ≥ |(hA)A|): B here is not of the form hA. Statement 1 stays open and could be a
separate problem.
