# oeis-A400216: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: A400216 (revision 18, 2026-09-28), A400217 (revision 7) and A400218 (revision 6)
all still mark their g.f.s "(conjectured)". A web search found only general material on the
helix (Wikipedia, MathWorld "Tetrahelix", Coxeter's 1985 paper "The simplicial helix and the
equation tan nθ = n tan θ"), nothing on these sequences.

Definition used: v(0..3) = (-1,-1,-1), (-1,1,1), (1,-1,1), (1,1,-1). This is the order of
the entries' example lists, not the order in the name. Then v(n+4) = reflection of v(n) in
the plane through v(n+1), v(n+2), v(n+3). Over Q: with u = (v(n+2)-v(n+1)) × (v(n+3)-v(n+1)),
v(n+4) = v(n) - 2 ((v(n)-v(n+1))·u / u·u) u. Scaled coordinate: 3^(n-3) · coordinate for
n >= 4, the coordinate itself for n <= 3.

Probe: [probe.py](../../../experiments/oeis-A400216/claude/probe.py), exact fractions, under
a second for N = 400:
* the rule reproduces all listed data of A400216, A400217, A400218;
* all three conjectured g.f.s agree with the scaled coordinates for n < 400;
* one affine map S(p) = M p + t, with M = (1/3)[[2,2,1],[2,-1,-2],[-1,2,-2]] and
  t = (2/3, 2/3, 2/3), sends v(n) to v(n+1) for every n < 399. M is orthogonal with det 1,
  so S is a screw motion: the classical fact that the helix is one orbit of a screw.

Proof lead (informal, all over Q, so Lean-friendly):
1. Reflection in the plane through a, b, c is equivariant under any isometry S = (M, t) with
   M orthogonal, det M = 1: refl(Sp; Sa, Sb, Sc) = S(refl(p; a, b, c)). The reason is that
   (Mx) × (My) = det(M) M(x × y) and M preserves dot products. With M explicit, this is a
   polynomial identity after clearing the nonzero denominator u·u (`field_simp; ring`,
   or prove the cross-product rule for this M once).
2. By strong induction v(n+1) = S(v(n)): the cases n = 0..3 by `norm_num`, then
   v(n+5) = refl(v(n+1); v(n+2..n+4)) = refl(S v(n); S v(n+1..n+3)) = S(refl(...)) = S v(n+4).
   One also needs u ≠ 0 (non-collinear points); this follows from the equivariance, since
   the cross product transforms by M, or one can carry it in the induction.
3. The char. polynomial of the 4x4 affine matrix of S is
   (λ-1)^2 (λ^2 + (4/3)λ + 1) = λ^4 - (2/3)λ^3 - (2/3)λ^2 - (2/3)λ + 1. Its coefficients sum
   to 0 (λ = 1 is a root), so S preserves the vector relation
   v(n+4) - (2/3)(v(n+3) + v(n+2) + v(n+1)) + v(n) = 0 once it holds at n = 0 (checked
   numerically for n < 35). Scaling by 3^(n-3) turns it into
   a(n+4) - 2a(n+3) - 6a(n+2) - 18a(n+1) + 81a(n) = 0, i.e. the denominator
   (1-3x)^2 (1+4x+9x^2) = 1 - 2x - 6x^2 - 18x^3 + 81x^4 of the x and y g.f.s (the higher-degree
   numerators absorb the different scaling for n <= 3). The z-coordinate satisfies the
   shorter relation z(n+3) + z(n+2)/3 - z(n+1)/3 - z(n) = 0 (checked for n < 35), giving
   27x^3 + 3x^2 - x - 1 after scaling. The z-axis carries no translation drift, which is why
   (λ-1) occurs once. Each coordinate's relation can be proved directly from S by `norm_num`
   on the first terms plus induction.
4. The g.f. statement is then the recurrence plus the first 6 or 7 initial terms. In Lean,
   state it either as a `PowerSeries` identity den * A = num or as "the coefficients
   satisfy the recurrence and the initial values". The reviewer should check that the two
   forms agree.

Scores: obscurity 3 (no references, conjectures by the author only), small 2 (identity about
an explicitly defined sequence, provable by induction plus algebra), speed 3 (instant to
compute; all steps are rational arithmetic and induction).

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and Statement.lean draft

Freshness: fetched https://oeis.org/search?q=id:A400216&fmt=text (and A400217, A400218) on
2026-12-25: revisions #18, #7, #6, all three g.f.s still "(conjectured)". Web searches
("A400216 Boerdijk-Coxeter helix ... generating function proof", "Boerdijk-Coxeter helix vertex
coordinates rational recurrence screw motion") found only general helix material: Wikipedia
https://en.wikipedia.org/wiki/Boerdijk%E2%80%93Coxeter_helix, Coxeter's 1985 "simplicial helix"
paper, arXiv 1302.1174, arXiv 1610.00280, and R. W. Gray's "Tetrahelix Rational Coordinates"
page https://rwgrayprojects.com/rbfnotes/helix/RationalCoordinates/rationalCoordinates.html
(says each face-bonding step is rational). Nothing on these sequences or their g.f.s.

Statement drafted in `MathsFactory/OeisA400216/Statement.lean` (statement: draft):
* `vertex 0..3` = the example's order (-1,-1,-1), (-1,1,1), (1,-1,1), (1,1,-1). The name
  lists the same four points in another order, but the data (a(1) = -1, 1, 1) fix the
  example's order.
* `vertex (n+4) = reflect (vertex n) (vertex (n+1)) (vertex (n+2)) (vertex (n+3))`, with
  `reflect p a b c = p - (2 ((p-a)·nrm)/(nrm·nrm)) nrm` and `nrm = (b-a) × (c-a)`
  (Mathlib's `crossProduct`, `dotProduct`).
* `scaled i n = (if n ≤ 3 then 1 else 3^(n-3)) * vertex n i`.
* `Claim` = conjunction of three `ℚ⟦X⟧` identities `mk (scaled i) * D = N`, with D and N
  typed exactly as in the OEIS formulas.
* Sanity checks in the file: `vertex 4..9` equal the ten example vertices (each step proved
  from the previous four), and `scaled i` for n = 0..9 equals the first ten data terms of
  each entry. The file builds in about 20 s.

Reviewer note: the g.f. is stated as A·D = N, not A = N/D. D has constant term ±1, so the
two are the same in ℚ⟦X⟧.

### Round 2: complete Lean proof (waits for the statement lock)

`MathsFactory/OeisA400216/Proof.lean` proves `theorem proof : Claim`.
`lake build MathsFactory.OeisA400216.Proof` succeeds. `#print axioms` gives only propext,
Classical.choice and Quot.sound. `python tools/check.py oeis-A400216` fails only on
"statement is `draft`, must be `locked`". The steps:
1. `L v = (1/3)(2v0+2v1+v2, 2v0-v1-2v2, -v0+2v1-2v2)` and `S v = L v + (2/3,2/3,2/3)`.
   `dot_L` (L keeps dot products) and `cross_L` (L(u) × L(w) = L(u × w)) are proved by `ring`.
2. `reflect_S`: reflect (S p) (S a) (S b) (S c) = S (reflect p a b c). The scalar
   2((p-a)·n)/(n·n) is literally the same on both sides, so no non-degeneracy (n ≠ 0) is
   needed.
3. `vertex_succ`: vertex (n+1) = S (vertex n), by strong induction. The base cases n = 0..3 are
   direct computation.
4. `vertex_rec`: v(n+4) = (2/3)(v(n+3)+v(n+2)+v(n+1)) - v(n). The weights 2/3, 2/3, 2/3, -1
   sum to 1, so S commutes with that combination. Induction from n = 0.
   `vertex_rec_short`: v(n+3) + v(n+2)/3 - v(n+1)/3 - v(n) = (8/3, 4/3, 0). The weights sum to
   0, so the combination transforms by L, and (8/3, 4/3, 0) lies on L's fixed axis (2, 1, 0).
   The z-coordinate gives z(n+3) = -z(n+2)/3 + z(n+1)/3 + z(n).
5. `scaled_add_three`: scaled i (m+3) = 3^m · vertex (m+3) i. The two scalings agree at
   n = 3. So the recurrences become a(n) = 2a(n-1) + 6a(n-2) + 18a(n-3) - 81a(n-4) for n ≥ 7
   (x, y) and a(n) = -a(n-1) + 3a(n-2) + 27a(n-3) for n ≥ 6 (z).
6. `gf_x`, `gf_y`, `gf_z`: expand `mk a * D` into shifted copies (`coeff_mul_X_pow'`). The
   coefficients of degree below 7 (resp. 6) are computed from `vertex_zero..vertex_six` in
   Statement.lean. The higher ones vanish by step 5.
Build time: about 20 s for the file once Mathlib is loaded. The first `lake build` of the
Statement in this worktree took 8 minutes (Mathlib reload).

## 2026-12-25, deep session (claude-opus-5-5, informed)

### Round 1: freshness check finds an earlier Lean proof

OEIS (fetched 2026-12-25): A400216 revision #18, A400217 #7, A400218 #6. All three g.f.s still
say "(conjectured)", and none has a proof comment or reference.

Left to Solve already has Lean proofs of all three g.f.s, added on 2026-11-28, four weeks before
our scout added the problem:
* pages https://lefttosolve.com/p/oeis-a400216, https://lefttosolve.com/p/oeis-a400217,
  https://lefttosolve.com/p/oeis-a400218 ("Known result · now proved in Lean", credit @agchua);
* files https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a400216.lean
  and https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a400216.lean
  (first commit 6de14f1746, 2026-11-28T07:50Z), and the same for a400217 and a400218.

How their statement differs from ours. Their g.f. identities are the same as ours
(`mk a * D = N` over ℚ, the same polynomials, the same start order and the same `3^(n-3)`
scaling). But they define the next vertex by the shortcut
`v(n+4) = (2/3)(v(n+1) + v(n+2) + v(n+3)) - v(n)`, with the informal justification in the
docstring: in a regular tetrahedron the foot of the altitude is the centroid of the opposite
face. Our `Statement.lean` uses the literal mirror reflection in the plane of the face. Our proof
derives the shortcut as `vertex_rec` (through the screw motion `S`), so it doesn't depend on the
geometric fact. With the shortcut as the definition, the g.f.s follow from the recurrence by
direct algebra: their proofs are 6 to 15 lines.

So the conjectures were settled in public before we started. Our proof is independent and a
little stronger, because it starts from the literal reflection, but it isn't a new result. This
follows the A399793 and A394431 precedent: outcome `already-solved`. The scout and blind screen
missed it because they didn't search Left to Solve, although `docs/problem-selection.md` says to.

### Round 2: local check passes; queue scan

`python tools/check.py oeis-A400216` printed `PASS: Lean verified -> solved` with the existing
`Proof.lean` against the locked statement (cold build in this worktree, a few minutes). So the
three g.f.s are verified in Lean from the literal reflection definition. Because Left to Solve
had them first, this session ends as `already-solved`, and there is no `results/` write-up.

Queue scan (2026-12-25, `gh api repos/lefttosolve2/open-math-agents/contents/proofs/oeis-a<n>.lean`):
these other queued problems also have a proof file on Left to Solve. A file may cover a different
conjecture from the same entry, so each needs a check by its own session:
A330590, A338198, A367175, A370261, A377278, A378145, A378277, A384233, A401248 (all
`promising`). Our files mention Left to Solve only for A338198.
