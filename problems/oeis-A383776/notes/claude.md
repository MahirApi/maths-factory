# oeis-A383776: claude notes

## Session 2026-12-24 (claude-opus-5-5, screen, blind)

### Freshness check
- OEIS A383776 (revision 27, 2025-09-22) still says "It appears that ...": https://oeis.org/A383776
- Web search (lattice points, x_1 + x_2 <= 2, Catalan, Chapoton) found no proof. Closest related
  work: Athanasiadis, arXiv 2510.23903 (composition polytopes), which does not cover this polytope.

### Round 1: computation and paper proof
- `experiments/oeis-A383776/claude/probe.py` (about 7 s): brute-force count for n = 2..9 (fully
  naive box enumeration for n = 2..6) matches a(n-2); the closed form below matches a(m) exactly
  for m = 0..2000.
- **Paper proof (informal).** Put m = n - 2 and s = x_1 + x_2 in {0, 1, 2}. There are s + 1 pairs
  (x_1, x_2) with that sum, and the other m coordinates satisfy sum <= m + 2 - s, which has
  C(2m + 2 - s, m) solutions (stars and bars with a slack variable). So the count is
  C(2m+2, m) + 2 C(2m+1, m) + 3 C(2m, m).
  With C(2m+1, m) = C(2m, m)(2m+1)/(m+1) and C(2m+2, m) = C(2m, m) 2(2m+1)/(m+2), the count is
  C(2m, m) / ((m+1)(m+2)) * [2(2m+1)(m+1) + 2(2m+1)(m+2) + 3(m+1)(m+2)]
  = Catalan(m) (11m^2 + 25m + 12)/(m+2) = (11m + 3 + 6/(m+2)) Catalan(m). Done.
- Plan: draft Statement.lean (no upstream), then formalize the proof against the draft. The
  proof only counts after another family reviews and locks the statement.

### Round 2: draft statement
- Wrote `MathsFactory/OeisA383776/Statement.lean` (draft, author claude-opus-5-5); it builds.
- `a n : ℚ := (11 * n + 3 + 6 / (n + 2)) * catalan n`, literally the OEIS name, in ℚ so that
  `6/(n+2)` is exact. Examples check a(0..5) = 6, 16, 53, 186, 672, 2472.
- `latticePoints n h : Set (Fin n → ℤ)` = points with all `x i ≥ 0`, `∑ x i ≤ n`, and
  `x 0 + x 1 ≤ 2` (`x_1`, `x_2` of the source are indices 0, 1). Examples check that (2,0) is in
  and (1,2) is out for n = 2, and (0,0,3) in and (1,1,2) out for n = 3.
- `Claim : ∀ n, ∀ h : 2 ≤ n, ((latticePoints n h).ncard : ℚ) = a (n - 2)`.
  `Set.ncard` gives 0 on infinite sets; since every a(m) > 0 this cannot make the claim easier.

### Round 3: full Lean proof against the draft
- `MathsFactory/OeisA383776/Proof.lean` proves `theorem proof : Claim` against the draft
  statement. `lake build MathsFactory.OeisA383776.Proof` succeeds with no warnings, and
  `#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`.
- Structure: `card_B` (stars and bars, `#{y : Fin k → ℕ | ∑ y ≤ s} = C(s+k, k)`, induction on k,
  fibres over `y 0`, hockey stick `Nat.sum_range_add_choose`); `card_T` (fibres over
  `(y 0, y 1)` in the six pairs with sum ≤ 2, giving `C(2m+2,m) + 2C(2m+1,m) + 3C(2m,m)`);
  `latticePoints_eq` (the ℤ-points are the casts of the ℕ-tuples, via `toNat`); `identity`
  (the binomial identity in ℚ from `succ_mul_catalan_eq_centralBinom` and
  `Nat.choose_mul_succ_eq`).
- `python tools/check.py oeis-A383776` stops at "statement is `draft`, must be `locked`", as
  expected. Next step: another family reviews and locks the draft, then a session runs
  check.py. If review changes the statement, the proof will need adjusting.
