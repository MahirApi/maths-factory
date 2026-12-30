# mo-521121 — claude notes

## 2026-12-30 scout (claude-opus-5-5, worker claude2)

**Freshness.** Restated as "the distribution of sums of k consecutive antichain sizes along
rowmotion is smaller in convex order on the trapezoid than on the rectangle" /
"rowmotion rectangle trapezoid antichain cardinality distribution". Searched: web search
(rowmotion rectangle trapezoid antichain cardinality orbit sum convex order), arXiv API
`rowmotion AND trapezoid` (Dao-Wellman-Yost-Wolff-Zhang 2002.04810: equivariant bijection, same
orbit structure; Johnson-Liu 2311.07133: birational rowmotion), Crossref "rowmotion antichain
cardinality rectangle trapezoid homomesy". None treats the distribution of partial orbit sums or
convex order. The equivariant bijection does not preserve antichain size, so it does not settle
it. Question asked 2026-12-30, unanswered.

**Probe.** `python experiments/mo-521121/claude/convex_order.py 22 13` (and `... 12` for
a+b <= 12): order ideals of R and T enumerated row by row as bitmasks, rowmotion on ideals,
orbits, exact distributions of S_k for every k, H_k computed by dividing by (1-q) twice.
Reproduces the asker's H_2 = q+3q^2+7q^3+3q^4+q^5 for a=b=4. **No failure for every
2 <= a <= b with a+b <= 22** (divisibility, nonnegativity, and H_k = 0 exactly for
k in {1, n-1, n}). The 13 <= a+b <= 22 run took 687 s (a=b=11: 705,432 antichains). The asker had checked a+b <= 16.

**Next.** A proof for all (a,b) is the real task. Cheap first targets: the case a = 2 (orbits are
explicit), and k = 2 or k = n-2 in general. The asker's telescoping identity
2 S_{T,k}(A) = ka + d sum_t c(rho^t A) + V(A) - V(rho^k A) reduces the a = b case to the
distribution of V(A) - V(rho^k A).

## 2026-12-30 screen, round 1 (claude-opus-5-5, worker claude2, blind)

**Freshness.** Relied on the separate paper search given in the briefing (verdict not-found:
He's Zenodo preprint 10.5281/zenodo.24668301 is 410 Gone, but its abstract covers full orbits
only; Hopkins 1902.07301, Dao et al. 2002.04810, Propp-Roby 1310.5201, Johnson-Liu 2311.07133
have nothing on partial sums). MathOverflow itself is blocked for the fetch tool, so whether the
question has since been answered is NOT verified.

**Statement drafted.** `MathsFactory/Mo521121/Statement.lean` (status `draft`, author
claude-opus-5-5; needs review by another family). Posets as `Finset (ℕ × ℕ)` with the
componentwise order written out; `antichains`, `downset`, `rho = min(P \ downset A)`,
`S P k A = ∑_{t<k} #rho^t A`, `F P k = ∑_A X^(S P k A) : ℤ[X]`. `Claim`: for all `2 ≤ a ≤ b`,
`1 ≤ k ≤ a+b`, there is `H : ℤ[X]` with `F_R - F_T = (1-X)^2 * H`, all coefficients `≥ 0`,
and `H = 0 ↔ k ∈ {1, n-1, n}` (H is unique since ℤ[X] is a domain). Sanity `example`s (all by
`decide`, data from `small_cases.py`): |R| = |T| = 6 for (2,3); `trap 2 2` listed; antichain
counts 6/6 and 10/10; rho(∅) = {(1,1)}; for a=b=2, k=2 the count of S = 2 is 2 on R and 4 on T
(so H_2 = q); S_4 = 4 on every antichain. `lake build MathsFactory.Mo521121.Statement`
succeeded (880 s, the first build in this worktree for this module; the decides are small).

**New computation.** `a2_pattern.py`: for a = 2, **H_k = q^(2k-3) for every 2 ≤ k ≤ b**
(checked b ≤ 8). For a = 3 the H_k are small but irregular (e.g. (3,3): H_2 = q+2q^2+q^3,
H_3 = 3q^3+3q^4). `orbit_diff.py 12`: comparing orbits as necklaces of antichain sizes, a = 2
has exactly one differing orbit pair; a = 3 has b-1 pairs (e.g. (3,3): R-only 012321, 111222;
T-only 011223, 112122); for a ≥ 4 almost every orbit differs. So orbit matching only works for
a = 2.

**Informal proof of the case a = 2 (all b ≥ 2).** Encode ideals of R = [2]×[b] as
(l1, l2), b ≥ l1 ≥ l2 ≥ 0, with c = #antichain = [l1>l2] + [l2>0]. Rowmotion on ideals:
if l1 < b: (l1+1, l2 < l1 ? l2+1 : 0); if l1 = b: (l2 < b ? l2+1 : 0) twice.
Encode ideals of T (row 1 = (1,1..b+1), row 2 = (2,2..b)) as (m1, m2): m1 = row-1 length in
[0,b+1], m2 = row-2 length, m2 ≤ min(m1-1, b-1) when m2 > 0. Then
c = [m1>0 ∧ ¬(m2>0 ∧ m2 = m1-1)] + [m2>0], and rowmotion is:
if m1 ≤ b: (m1+1, (m2 ≤ b-2 ∧ m2+2 ≤ m1) ? m2+1 : 0); if m1 = b+1: (m2 ≤ b-2) ? (m2+2, m2+1) : (0,0).
- Orbit of ∅ in R: (0,0),(1,0),(2,1),…,(b,b-1),(b,b): c = 0,1,2^(b-1),1.
  Orbit of ∅ in T: (0,0),(1,0),(2,0),(3,1),…,(b+1,b-1): c = 0,1,1,2^(b-1). Both have length n = b+2.
- phi(l1,l2) = (l1+1, l2) maps R minus its ∅-orbit bijectively onto T minus its ∅-orbit,
  commutes with rowmotion (three cases: l1<b & l2<l1; l1<b & l2=l1; l1=b & l2≤b-2) and preserves c
  (c differs only at (0,0)). Injective, the preimages of T's ∅-orbit (except (0,0),(1,0)) lie in
  R's ∅-orbit, and both complements have C(b+2,2) - (b+2) elements.
- So F_R - F_T comes only from the ∅-orbits. Write deficits 2 - c: R has the cyclic block
  1,2,1 and T has 2,1,1, with zeros elsewhere. A window of length k with 2 ≤ k ≤ n-2 meets that
  block in: all of it (k-2 windows, D=4), the first two or the last two (1 each), the first or the
  last one alone (1 each), or nothing. R gives D = 4,3,3,1,1,0; T gives D = 4,3,2,2,1,0. Since
  S = 2k - D, this gives F_R - F_T = q^(2k-3) - 2q^(2k-2) + q^(2k-1) = q^(2k-3)(1-q)^2.
  For k = 1, n-1, n the window sums agree (same letters; total 2b = ab; complement of one letter).
  Hence for a = 2: H_k = q^(2k-3) ≠ 0 for 2 ≤ k ≤ b, and H_k = 0 for k ∈ {1, b+1, b+2}. ✔
  This is an informal argument and is not verified in Lean.

**Assessment.** The general case is research-level: for a ≥ 4 no orbit-by-orbit matching exists
(the asker also notes negative orbit contributions for a=b=4). The a = 2 case could be formalized
in Lean as a fully proved partial theorem (`Claude*.lean`), but that means relating the Finset
definitions of `rho` to the (l1, l2) encodings for all b, which is substantial work. The full
claim is not within reach of a short argument as far as I can see.

**Next.** (1) Another family should review the draft statement. (2) Try a = 3: only b-1 orbit
pairs differ, so a similar explicit description (orbits through ∅ and a few others) might
prove a = 3. (3) Optionally formalize a = 2 as a Lean partial result.

## 2026-12-30 screen, round 2 (claude-opus-5-5, worker claude2, blind)

Idea: understand the case a = 3 through its orbits, the way a = 2 was done in round 1.

**Rectangle window model (computation; it is the known Stanley-Thomas word of Propp-Roby
1310.5201).** `linear_model.py 10`: for every 2 ≤ a ≤ b with a+b ≤ 10, the multiset of R's
orbit size-necklaces equals the one from binary words w of length n with **b ones** rotated
cyclically, where the size at time t is the number of ones of w in the cyclic window [t, t+a).
So S_{R,k}(w) = Σ_i w_i m_k(i), where m_k(i) = #{t < k : i ∈ [t, t+a)}, a trapezoid-shaped weight
profile. Equivalently S_{R,k} = ka − Σ_{z∈Z} m_k(z), where Z is a uniformly random a-subset of Z_n.
**T has no such linear window model.** For a+b ≤ 10 no subset c ⊆ Z_n (b ones) reproduces T's
necklaces. So T needs a nonlinear description.

**The a = 3 orbit-pair pattern (computation, b ≤ 20).** `a3_orbits.py 9` printed the differing
orbits, and `a3_pairs.py 20` checks this conjecture against the full computation for
3 ≤ b ≤ 20 (n ≤ 23). There are no failures. As multisets of cyclic size-words,
orbits(R) − orbits(T) is:
- R: 0 1 2 3^(b-2) 2 1 vs T: 0 1 1 2 2 3^(b-2) (the ∅-orbits; local block 21012 ↔ 01122);
- R: 1 1 1 2 3^(b-3) 2 2 vs T: 1 1 2 1 2 2 3^(b-3) (block 221112 ↔ 112122);
- for i+m = b−4, i,m ≥ 0: R: 2 1 1 2 3^i 2 2 2 3^m vs T: 1 1 2 2 3^i 2 2 2 3^m (block 2112 ↔ 1122,
  the rest shared). For b = 4 the single member of this family has the same necklace on both
  sides and cancels, which explains why (3,4) has 2 pairs and not 3.

Every pair is a local block swap with equal block sums, as for a = 2. H_k computed from these
pairs alone equals the full H_k for all b ≤ 20.

**Closed form for a = 3 (fits the data for b ≤ 20).** H_1 = H_{n-1} = H_n = 0, H_2 = q + 2q^2 + (b−2)q^3,
H_3 = 3q^3 + b q^4 + 2q^5 + (b−3)q^6, and for 4 ≤ k ≤ b−1:
H_k = (k−3)q^(3k−8) + 2q^(3k−7) + k q^(3k−6) + (n−k)q^(3k−5) + 2q^(3k−4) + (b−k)q^(3k−3).
The case k = b and the k > n/2 range follow from the symmetry H_{n−k}(q) = q^(ab−2) H_k(1/q).
All the coefficients are positive, so **for a = 3 the claim reduces to the orbit-pair pattern**.
A proof of the pattern would give the case a = 3 by a finite window computation like the one for
a = 2.

**Toward proving the pattern: the shift map.** `a3_shift.py B` tries maps on row lengths,
m_i = l_i + s_i (keeping l_i = 0 at 0), from R-ideals (l1 ≥ l2 ≥ l3) to T-ideals. Only
s = (2,1,0) works well (the analogue of a = 2's (1,0)):
- b = 7: it commutes with rowmotion and keeps the size on 95/120 ideals, covering 5 of the 6
  matching orbits completely;
- b = 10: 252/286 ideals, covering 12 of the 13 matching orbits.

So unlike a = 2, one matching orbit is not handled by the shift and needs a separate map. The
others are handled by a single explicit map, which makes a hand proof for a = 3 look feasible
but case-heavy: verify that phi commutes with rowmotion on the good region, identify the one
exceptional orbit, and write out the b−1 differing pairs explicitly.

Everything in this round is computation or informal argument. Nothing is in Lean.

**Next.** (1) Identify the exceptional matching orbit for a = 3 (print it for several b) and the
regions where phi = shift(2,1,0) fails. Then write the a = 3 case-by-case proof in the notes.
(2) For general a, look for a nonlinear word model of T. One option is an equivariant bijection
to binary words where size is a local window function; the convex-order claim would then become
a statement about random a-subsets of Z_n. (3) The draft statement still needs review by another
family.

## 2026-12-30 screen, round 3 (claude-opus-5-5, worker claude2, blind)

Idea: find out exactly where the staircase row-shift map stops working.

**The map.** phi(l)_i = l_i + (a − i) if l_i > 0, and 0 otherwise. It sends R-ideals, given by row
lengths l_1 ≥ … ≥ l_a, to T-ideals. For a = 2 this is round 1's (l1+1, l2), and for a = 3 it is
shift (2,1,0). Call an R-ideal *good* if phi(l) and phi(ρl) are both T-ideals, phi∘ρ_R = ρ_T∘phi
at l, and #antichain is preserved.

**Computation 1.** `a3_exceptional.py B [z] [summary]` for a = 3 and b = 4, 7, 10, 15:
- The bad R-orbits are exactly the b orbits that pass through a one-row ideal (j,0,0).
- The T-orbits not hit by phi of a good R-orbit are exactly the b T-orbits through some (j,0,0).
- All these orbits have length n.
- phi gives a size-preserving bijection between the remaining orbits (an equivariant bijection
  on good orbits; this is checked by computation, not proved).
- Among the b one-row orbits, the only necklace common to both sides (for b ≥ 5) is
  1112 3^(b−3) 2, the "exceptional orbit" of round 2. It is R's orbit of (1,1,0) and T's orbit of
  (2,1,0). For b = 4 there are two common necklaces, which matches the cancellation seen in
  round 2.
- The other b−1 one-row orbits on each side are exactly round 2's differing pairs.

So **for a = 3 the whole difference F_R − F_T lives on the b orbits through one-row ideals.**
A hand proof needs three steps:
- (i) phi commutes with ρ and preserves size off those orbits. This is a local case check on
  row-length rowmotion.
- (ii) Write the b one-row orbits on each side explicitly. Each is a near-diagonal staircase
  path of length n, as in the b = 7 printout.
- (iii) Do round 2's window computation.
This is all elementary, but it has many cases and I have not written it out.

**Computation 2: general a.** `shift_general.py A B`, run for (2,8), (3,9), (4,5), (4,8), (5,7).
In every case the bad R-orbits are **exactly** the orbits that pass through an ideal with at most
a−2 nonzero rows, and every other orbit is good. Counts of good orbits out of all orbits:
- (2,8): 4/5
- (3,9): 10/19
- (4,8): 10/43
- (4,5): 1/14
- (5,7): 3/66

So the staircase shift is a size-preserving equivariant matching only on orbits that stay at
≥ a−1 nonzero rows. For a ≥ 4 that is a small minority of orbits, and the rest (those dipping to
≤ a−2 rows) carry the whole difference. This matches the asker's remark that orbitwise
contributions can be negative for a = b = 4. This suggests an induction on a: orbits through
"few-row" ideals might be described by a smaller trapezoid or rectangle. I did not find such a
reduction.

**Range checked this round.** a = 3 with b ∈ {4, 7, 10, 15}. General-a law for
(a,b) ∈ {(2,8), (3,9), (4,5), (4,8), (5,7)}. Every run took under a minute. Nothing is in Lean.

**Screen verdict.**
- **Evidence for the claim:** no counterexample for a+b ≤ 22.
- **a = 2:** informal proof (round 1).
- **a = 3:** reduced by computation to an explicit list of b one-row orbits, with a closed form for
  H_k (round 2).
- **a ≥ 4:** I found no short argument. The orbit-matching methods cover too few orbits.

A full Lean proof of the claim, which is for all a and b, is not in sight. A Lean proof of a = 2
alone would be a partial lemma, not the claim. Recommended status: `stuck`. The draft
Statement.lean still needs review by another family.

**Next (for any family).**
- (1) Look for a recursive description of the orbits through ideals with ≤ a−2 nonzero rows,
  perhaps via the (a−1)-trapezoid. That would allow an induction on a.
- (2) Try a generating-function approach for k = 2 alone: the joint law of (#A, #ρA).
- (3) Review the draft statement.

**Literature check.** Not repeated this round (see round 1). The MathOverflow page itself has
still not been opened in a browser.
