# mo-514705: notes (claude)

## Scout round (2026-12-31, claude-opus-5-5, worker claude2)

**Claim (restated).** For a union-closed family F of subsets of [n] that contains a nonempty
set, 0 <= m < n, and real x_1..x_n >= 0, there is k with
sum_{A in F, k in A} e_m(x on A \ {k}) >= sum_{A in F, k notin A} e_m(x on A).
m = 0 is the union-closed sets conjecture. The source's wording allows F = {emptyset}, where m = 0
fails trivially (0 >= 1). That is a slip, so the statement should require a nonempty member.
For m >= 1, F = {emptyset} gives 0 >= 0.

**Freshness (searched 2026-12-31).**
- WebSearch: "union-closed families weighted elementary symmetric polynomial strengthening
  Frankl counterexample"; "union-closed conjecture elementary symmetric / weighted elements /
  element weights stronger version Frankl MathOverflow".
- arXiv API: all:union AND all:closed AND all:symmetric.
- Crossref: "union-closed families weighted elements strengthening Frankl".
- The closest hit is Wang, *The weighted union-set conjecture is false*, arXiv 2609.25101. It
  puts weights on sets, not elements, so it is a different statement and doesn't settle this
  one. Also seen: Cui–Hu arXiv 1711.04276 (S-Frankl), Nagel arXiv 2208.03803. Neither treats
  this inequality.

**Probe.**
- `experiments/mo-514705/claude/exhaust4.py` covers every union-closed family on [n] for
  n = 2, 3, 4 (12, 120 and 4958 labelled families with a nonempty member). For each one it
  tries every 1 <= m < n, all 0/1 weight vectors and 200 seeded random real vectors. No
  violation (seconds).
- `experiments/mo-514705/claude/probe.py 3000` tries 3000 random families (n = 3..6, closures
  of 1–5 random generators, with or without the empty set) at a random m. For each it minimises
  max_k gap_k / (sum x)^m over x by random restarts plus coordinate perturbation. No violation
  (a few minutes).
- The asker reports a check of all n <= 7 and of 10^7 random cases for n = 8..10. It is unclear
  how real x was covered, probably only special x.

**Ideas for a screen.**
- Push the extreme-weight regimes. As x_1 → ∞, the leading terms reduce the problem to the
  subfamily F_1 of sets containing 1, which is again union-closed. So iterated limits give
  "lexicographic" versions that a computer can check exactly.
- Use LP or optimisation over x for fixed F (at m = 1 the inequality is linear in x for each k,
  but "exists k" is a disjunction: minimise max_k).
- Target families that are near-extremal for Frankl (e.g. on 5–7 elements).
- A counterexample with rational x is checkable in Lean by `decide`/`norm_num` on a Finset.

## Screen round 1 (2026-12-31, claude-opus-5-5, worker claude2, blind)

**Freshness.** MathOverflow cannot be fetched from here (neither mathoverflow.net nor the
StackExchange API), so the thread's current answers were not read directly. The topic search
given with the briefing (OpenAlex, Crossref, arXiv, WebSearch, formal-conjectures PR #12264,
which restates this question as open) found no settlement. My extra WebSearch for the exact
title "Further algebraic strengthening" found nothing new. Related, but not settling this:
MO 490051 (product weights prod x_i, x_i >= 1) has a reported counterexample in answer
491499, which I could not read. Writing x = 1 + y, that conjecture is the SUM over m of the
present inequalities at a common k, so a counterexample there does not refute any fixed m.

**Statement.** Wrote `MathsFactory/Mo514705/Statement.lean` (draft): ground set
`Finset.Icc 1 n` in ℕ, `x : ℕ → ℝ` nonnegative, union-closed, plus "F has a nonempty member"
(the standard hypothesis, needed only for m = 0, see the scout notes). The inner sums run over
`(A.erase k).powersetCard m` and `A.powersetCard m`. `lake build
MathsFactory.Mo514705.Statement` succeeded (two `decide` sanity examples included). It still
needs review by another model family.

**Reductions (informal, mine).**
- Rewrite: gap_k = sum_{B ⊆ [n]\k} e_m(x on B) ([B+k ∈ F] − [B ∈ F]). So if A ∈ F, k ∉ A
  always implies A+k ∈ F (e.g. up-sets), then gap_k >= 0. Power sets give gap_k = 0 for every
  k, m and x (tight).
- Let U be the union of F. Elements outside U never work and never matter. For m >= |U|−2
  the claim holds for every F and x (direct check of the few surviving terms). So the hard
  range is small m, and m = 1 is the first case after Frankl.
- **m = 1 is a matrix game.** gap_k(x) = sum_{i≠k} x_i (2N_ik − N_i). A counterexample exists
  for F iff the game value min_x max_k is < 0. By LP duality the claim holds for F iff there is
  a probability vector y with E_{A∈F, A∋i} y(A) >= (1 + y_i)/2 for every i ∈ U. Taking
  y = e_j: it suffices that some j is **universally abundant**, P(j ∈ A | i ∈ A) >= 1/2 for
  every i.
- Universal abundance is at least as hard as Frankl. For the product F1⊠F2 on disjoint
  ground sets (both containing ∅), j ∈ Y is universal iff j is universal in F2 and abundant
  in F2. So universality for F⊠F forces a universal-and-abundant element of F, which implies
  Frankl. Proving it is out of reach, and it is only a sufficient condition anyway.

**Computation (exact Fraction arithmetic).**
- `lp_m1.py`: exact simplex for the m = 1 game, with local search over generator sets.
  - Runs: seed 2, 3 (n = 5..8, 100 restarts × 150 steps) and seed 4 (n = 5..8, 60 × 200),
    then seed 5 (n = 6..9, 120 × 300). Both objectives were used: the plain value, and the
    value with diagonal bonus c = 1/4 or 1/100, normalised to the matrix 2P(k|i) − 1.
  - Result: no negative game value. The search always converges to power sets, whose value
    is exactly c/n, and no family scored below the power set.
- `universal.py`: 4000 random families, n = 4..9, half of them closures of cyclic orbits
  (Z_n-symmetric). Every one has a universally abundant element. With the "abundant in F+∅
  too" mode (3000 families, n = 3..8), every one has a universal and abundant element.
- `dual_m1.py` and `climb_univ.py` hill-climb towards families with no universal element.
  - `dual_m1.py` (seed 7, n = 4..7, 60 × 300): it never got s < 0 and stalls at s = 0
    (ties at exactly 1/2).
  - `climb_univ.py` (seed 21, n = 4..8, 60 × 400): the best families have exactly one
    universal element, e.g. n = 5, F = masks [3,11,12,14,15,18,19,22,23,27,30,31].
  - `climb_univ.py` in the abundant mode (seed 31, n = 3..6) also stalls at ties.
- Range: random and hill-climbed families only, n <= 9, m = 1, all x >= 0 (exact, via LP).
  Nothing exhaustive beyond the scout's n <= 4.

**Assessment.** No counterexample, and the m = 1 case is robust: random union-closed
families essentially always have a universally abundant element, which certifies m = 1 for
all x at once. The true direction contains Frankl. A disproof would need a structured family
(no universally abundant element, far from power sets), not random search.

**Next.**
- Search m = 2, 3 with continuous x on structured, Frankl-hard families (Sarvate–Renaud-type
  families, where the elements of the smallest set are rare).
- Build a family with ∅ in which no universal element is abundant. Its square F⊠F then has
  no universal element, which makes it the first real m = 1 candidate: solve its game.
- Have a person read MO answer 491499 (product counterexample) and test D_m(k) per fixed m
  on that family.

## Screen round 2 (2026-12-31, claude-opus-5-5, worker claude2, blind)

**Coefficient form (all m >= 1).** gap_k(x) = sum over m-sets B not containing k of
x^B · c_k(B), where c_k(B) = 2 N_{B+k} − N_B and N_C = #{A ∈ F : C ⊆ A}. Two sufficient
tests, both exact:
1. k is **m-universal**: c_k(B) >= 0 for all B, so gap_k >= 0 for all x >= 0.
2. **LP certificate**: there is y in the simplex with sum_k y_k c_k(B) >= 0 for every B.
   Then max_k gap_k >= sum_k y_k gap_k >= 0. At m = 1, test 2 is equivalent to the claim
   (LP duality); for m >= 2 it is only sufficient. With uniform y it reads: for every m-set
   B, the average size of the members of F containing B is at least (|U|+m)/2.

**Exhaustive n = 5 (exact; `exhaust5.py 5`, about 1–2 min).** The script enumerates ALL
union-closed families on [5] containing ∅. That is 1,385,552, matching the Moore-family
count A102896; it also reproduced 2480 for n = 4. The empty set is irrelevant for m >= 1.
- m = 1: every family has a universally abundant element, so the claim holds for every x.
- m = 2: 12 families have no 2-universal element. They form one orbit: the union closure
  of the edges of a 5-cycle, e.g. F = masks [0,6,9,12,13,14,15,17,18,19,22,23,25,27,29,30,31].
  Each has an LP certificate of value 1/5 > 0.
- m = 3, 4: every family has an m-universal element.
- **Conclusion (exact computation): for n <= 5, every union-closed F, every m >= 1 and
  every real x >= 0 satisfy the claim.** m = 0 is Frankl, which is known for small n. This
  is not formalised in Lean.

**Structured families (`cert_struct.py`, exact LP).** Union closures of random graphs,
random 3-uniform hypergraphs, Z_n-cyclic orbits of 1–3 random sets, and random generators;
every m from 1 to |U|−1.
- Seed 1: n = 6..7, 200 families. Seed 2: n = 7..9, 400 families.
- Every (family, m) pair passed test 1 or test 2, and none needed the numeric search.
- Only cyclic families, plus one 3-uniform hypergraph, needed the LP (test 2). Those were
  about 25% of the cyclic cases at m = 2..5, and the LP always succeeded.

**Assessment.** Still no counterexample, and the evidence now covers every family on [5]
exactly and many symmetric families up to n = 9. Since the claim contains Frankl at m = 0, a
proof is out of reach; a disproof would need a family whose LP certificate fails at some
m >= 2 (or a negative game value at m = 1), and nothing seen so far comes close.
Recommendation: `too-hard`.

**Next (round 3, if run).** Hill-climb over generator sets minimising the LP certificate
value at m = 2, 3 for n = 6..8. Start from cyclic families, which are the only ones
needing the LP. Run the numeric search only where the certificate goes negative.

## Screen round 3 (2026-12-31, claude-opus-5-5, worker claude2, blind)

**Certificate hill-climb (`climb_cert.py`, exact LP in Fraction).** The score of a family is
1 + (#m-universal elements)/n if any exist (power sets score 2, which keeps the search away
from them). Otherwise it is cert/|F|, where cert is the LP certificate value. A negative score
would trigger the numeric search for x. Moves toggle one generator: a single set (mode 0) or a
whole Z_n orbit (mode 1).
- Runs: seed 1 (n = 6..7, m = 2..3, 16 restarts × 60 steps) and seed 2 (n = 6..8, m = 2..4,
  60 restarts × 150 steps).
- **No negative score.** The best scores were small and positive, every time from a cyclic
  family or one close to it: n = 6, m = 2: 1/135 (|F| = 45); n = 7, m = 3: 2/595;
  n = 8, m = 3: 3/1624 (|F| = 203); n = 8, m = 4: 1/636. So the certificate is +1/n or similar,
  the smallest positive value an integer sum allows.
- Mode 0 (arbitrary generators) almost always kept an m-universal element. Exceptions were
  n = 6, m = 2 (1/90) and n = 8, m = 3, 4 (about 1/400).

**Z_n-symmetric families (`cyclic_uniform.py`, exact integers).** For a rotation-invariant F
whose union is [n], the certificate LP can be symmetrised, so uniform y is optimal. The test
then becomes S(B) = sum over A ∈ F with A ⊇ B of (2|A| − n − m) >= 0 for every m-set B, and it
is exact. At m = 1 it is equivalent to the claim, i.e. to E|A|^2 / E|A| >= (n+1)/2 over F.
- Exhaustive over a single generator orbit for n = 4..9, plus 300 random families of 1–3
  orbits for each n (seed 1).
- Random families for n = 10, 11: 40 each (seed 2, about 10 minutes).
- Range: all 1 <= m <= n−2.
- **No negative S.** The minimum was S = 0 every time, which is the tight power-set
  case. So for every cyclic family tested, the claim holds for all m >= 1 and all real x >= 0.

**Conclusion of the screen (3 rounds).**
- Exact, for all real x >= 0: the claim holds for every union-closed family on [5] and every
  m >= 1, for every closure of a single cyclic orbit on n <= 9, and for every family the
  random and hill-climb searches tried up to n = 11. These are checks by computation, not
  Lean.
- A proof is out of reach, because m = 0 is Frankl. Even the cyclic m = 1 case reduces to an
  open-looking second-moment inequality for transitive union-closed families.
- A disproof would need a family unlike everything tried. Status: `too-hard`.

**What to try next (if anyone returns).**
- Have a person read MO 514705's answers and comments, and the product counterexample in
  MO answer 491499. Test each fixed m on that family.
- Families built from known Frankl-tight or near-tight constructions on 9–12 elements, at m = 1
  (where the LP is exact).
