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
