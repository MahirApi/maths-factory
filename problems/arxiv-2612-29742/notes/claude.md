# arxiv-2612-29742: claude notes

## Scout round 1 (2026-12-30, claude-opus-5-5)

**MathOverflow leads.** mathoverflow.net is still blocked for WebFetch, so no MO lead could be read
in full with its comments. The most promising one was mo-518350, a stronger Stein/Latin-transversal
variant on n x (n+1) row-Latin arrays, and it was skipped for that reason.

**arXiv leads read:**
- 2612.31793 (LinkStones): the open cases (8x8 board, hypercube Q_d with d >= 6, boards with 4 or
  more rows) are huge game-tree searches that Lean can't check by `decide`. Dropped.
- 2612.30376 (anti-Ramsey): Question 6.1 asks for a bound for all r, and the case r = 7 is a search
  over colourings of 126 subsets. Neither is Lean-friendly. Dropped.
- 2612.29742 (matching matrices): Conjecture 6.6 was **added**. The paper also leaves open which
  graphs admit a good labelling (Remark 5.10, already open for the fans K1 v P_k) and the unicyclic
  vertex-deck question (Remark 6.10). Neither is a single precise claim, so I took only 6.6.

**Freshness.** Searched the claim under these phrasings: "average determinant over labellings
skew-adjacency matching polynomial real-rooted", "cycle-matching polynomial tanh", and
"good labelling matching polynomial skew adjacency even cycles gem". Nothing settles it. The closest
hit is arXiv 2607.17343, about a different (squared) signed family. OpenAlex returned HTTP 429.
The paper is v1 from 17 Dec 2026, with no later versions.

**Probe** (experiments/arxiv-2612-29742/claude/probe.py, about 6 min, fixed seed 12345):
- Computes Abar(G; x, -1) exactly as a sum over families of disjoint even cycles, using a bitmask
  recursion and the tanh coefficients.
- Cross-check: this matches the direct average of det(xI + iB_lambda) over all n! labellings to
  6.4e-14, over all 1024 + 64 + 8 + 2 labelled graphs on 2 to 5 vertices and 15 random graphs on 6.
  Abar(C4) = x^4 - 4x^2 + 4/3, as in the paper.
- Real-rootedness (exact Sturm count over Fractions, with multiplicity) holds for all of these:
  K_{m,k} with m + k <= 11, Q3, wheels W4..W10, fans up to 11 vertices, grids up to 3x4 and 2x5,
  Petersen, prisms and Moebius ladders on 6, 8 and 10 vertices, complete multipartite graphs
  (2,2,2), (2,2,2,2), (3,3,3), (2,2,3), (1,3,3), (2,3,4), (1,1,4,4), and 5300 random G(n,p) graphs
  (3000 with n = 8, 1500 with n = 9, 600 with n = 10, 200 with n = 11; p in {.3, .45, .6, .75}).
- No counterexample. This is a computation only, not Lean.

**Next.**
- A screen should first write Statement.lean. A simple form: the average over `Equiv.Perm (Fin n)`
  of `det (X • 1 + C(i) • B σ)` in `Polynomial ℂ`, for a `SimpleGraph (Fin n)` with decidable
  adjacency, and the claim that every complex root has imaginary part 0.
- Then search harder: all graphs on 8 vertices up to isomorphism (needs a canonical-form
  generator), and denser random graphs on 12 to 14 vertices (the cycle enumeration gets slow).
  Also check the minimum gap between roots, to see whether some family comes close to a double
  root.
- Proof idea to test: Remark 6.7, an explicit real skew-symmetric X with det(xI + iX) = Abar. Try
  X = B scaled per edge, for unicyclic graphs first; Proposition 6.8 gives Abar there in closed
  form.

## Screen round 1 (2026-12-30, claude-opus-5-5, blind)

**Freshness / paper search.** A separate paper-search call reported the verdict "settled", citing
Borcea-Brändén, "Applications of stable polynomials to mixed determinants", Duke Math. J. 143
(2008) 205-223, https://arxiv.org/abs/math/0607755 . I opened it (ar5iv HTML). Definition 2.5:
eta(A_1..A_m) = sum over ordered partitions (S_1..S_m) of [n] of prod det(A_j[S_j]). Theorem 2.6:
if L_j = sum_k A_jk z_k + B_j with A_jk PSD and B_j Hermitian, then eta(L_1..L_m) is real stable
or 0 (one variable: real-rooted). **That paper does not state Conjecture 6.6** (no labellings,
no matching matrices, no tanh). So I do **not** mark it already-solved: no source states the
claim, the claim follows from Theorem 2.6 only after a substitution and a spectral computation
that I found nowhere in print. arXiv 2612.39302 (Yaqubi-Mirzavaziri) cites the source but has no
real-rootedness result (per the paper search; I did not reopen it).

**The argument (informal, checked step by step by me; NOT Lean).** The claim is TRUE:
1. A uniform labelling has the same order pattern as i.i.d. uniform u_v in [0,1], so
   iB_lambda[u][v] = a_uv K(u_u, u_v) with K(s,t) = i sign(t - s), a Hermitian kernel.
2. Expand det(xI + iB) over permutations sigma. Fixed points give x (B has zero diagonal).
   Different cycles use disjoint vertices, hence independent labels, so
   Abar(G;x,-1) = sum_sigma sgn(sigma) x^fix(sigma) prod_{cycles c, |c|>=2} p_|c| prod_{v in c} a_{v,sigma v},
   where p_m = integral of K(t1,t2)K(t2,t3)...K(tm,t1) = tr K^m.
3. Spectrum of K on L^2[0,1]: (Kf)' = -2i f, boundary condition f(0) + f(1) = 0, so
   eigenvalues mu_k = 2/((2k+1)pi), k in Z. Completeness: sum mu_k^2 = (4/pi^2)(pi^2/4) = 1 =
   integral |K|^2 (Hilbert-Schmidt norm), so p_m = sum_k mu_k^m for m >= 2; p_odd = 0 by k <-> -1-k.
4. For any reals mu_1..mu_N, eta(xI, mu_1 A, ..., mu_N A) = the same sum with p_m replaced by
   sum_{k<=N} mu_k^m (fixed points in a block k>=1 give a_vv = 0, and block 0 = xI only allows
   the identity on S_0). By Theorem 2.6 (L_0 = x I, I PSD; L_k = mu_k A, Hermitian constant) it is
   real-rooted; it is monic of degree n, so nonzero.
5. Truncate to |k| <= R and let R -> infinity: the coefficients converge, the limit is monic of
   degree n, so (Hurwitz / continuity of roots) Abar(G;x,-1) is real-rooted.

**Computation** (experiments/arxiv-2612-29742/claude/mixed_det_check.py, a few seconds, seed 2026,
exact Fractions):
- p_m = sum_k mu_k^m agrees with |t_(m-1)| (tanh coefficients) for m = 2..20 (floating sum over
  |k| < 2*10^5, to 15 digits for m >= 4). So z_m = -2 p_m: z_4 = -2/3, **z_6 = -4/15**,
  z_8 = -34/315. **problem.md has a sign typo: it says z_6 = 4/15**; its own formula gives -4/15.
  (I may not edit the plain-English text; the owner/another session should fix it.)
- The identity of step 4 (mixed determinant by brute force over all (N+1)^n block assignments vs
  the cycle formula) holds exactly on C4, K4 and 6 random graphs on 4-5 vertices, with 2 random
  rational mu-vectors each (N = 2 or 3, some mu negative); every such eta is real-rooted by an
  exact Sturm count. Abar(C4) = x^4 - 4x^2 + 4/3 from p_2 = 1, p_4 = 1/3, as in the paper.

**Statement.** Wrote `MathsFactory/Arxiv261229742/Statement.lean` (draft, author claude-opus-5-5):
`skewAdj G lab` (B_lambda over Z, labelling = `Equiv.Perm (Fin n)`), `matchingMatrix` = xI + iB in
`ℂ[X]`, `abar G` = (1/n!) * sum over all permutations of det, and
`Claim : ∀ n (G : SimpleGraph (Fin n)) [DecidableRel G.Adj] (z : ℂ), (abar G).IsRoot z → z.im = 0`.
Two `decide` examples check B_lambda on K3 (identity labelling and labels reversed).
`lake build MathsFactory.Arxiv261229742.Statement` succeeds (315 s, only the usual "module" warning).
Set `statement: draft`, `statement_author: claude-opus-5-5` in problem.md. Needs review by
another family.

**Lean outlook.** A Lean proof of the argument above needs: real stability in several variables
(not in Mathlib), Borcea-Brändén Theorem 2.6 (stability of det(sum A_k z_k + B) plus extraction of
the multiaffine part / polarization), the trace identity of steps 2-3 (or, combinatorially, that
the probability-weighted cycle sum equals the tanh coefficient, plus Mathlib's even zeta values),
and a root-continuity limit. That is a large project, not a short proof. A finite substitute for
the limit (reals nu_j with prescribed power sums p_2..p_n) does not obviously exist, since the
p_m are not plain power sums of finitely many reals in general.

**Scores** left unchanged (obscurity 3, small 1, speed 1).

**Next.**
- Another family reviews and locks the draft statement.
- A deep session could look for a Lean-friendlier proof: e.g. a Heilmann-Lieb style interlacing
  recursion for the cycle-weighted polynomial, or an explicit single Hermitian matrix (Remark 6.7).
  Otherwise formalizing Theorem 2.6 is the route; expect many rounds.

## Deep round 1 (2026-12-30, claude-opus-5-5, informed)

**Rejection fixed.** The openai review (gpt-6.2-sol) accepted the mathematics of the draft. It
rejected the draft only because the docstring quoted a paraphrase. I re-opened
https://arxiv.org/html/2612.29742v1 (section 6). The exact wording of Conjecture 6.6 is
"For every graph $G$, the polynomial $\bar{A}(G;x,-1)$ has only real roots." The paper has no
separate definition of Abar. After Theorem 6.3 it says: "We write $\bar{A}(G;\mathbf{w})$ for
this average", meaning the average of det A(G, λ, w) over all labellings. Both quotes now appear
verbatim in the Statement.lean docstring. No definitions or `Claim` changed. In problem.md I set
`statement: draft` and cleared `statement_rejected_by`.
`lake build MathsFactory.Arxiv261229742.Statement` succeeds (746 s, only the usual `module`
warning). The draft needs a new review by a non-claude family.

**Paper-search verdict "settled", checked again.** The cited source is Borcea-Brändén 2008,
Thm 2.6. It gives the general mixed-determinant stability theorem only. It does not state
Conjecture 6.6, and the substitution and limit in my screen round are not in print. So this is
not `already-solved` (same reasoning as the screen round). No other papers were opened this round.

**Looking for a finite, Lean-friendlier route (thinking only, no new computation).**
- I wanted to replace the infinite family μ_k by finitely many blocks. The weights must satisfy
  Σ_j c_j^m = p_m for every even m ≤ n, with each block weight exactly 1. Gaussian quadrature
  for ν = Σ μ_k² δ_{μ_k} gives nodes with *arbitrary* positive weights w_j, not w_j = t_j². So
  quadrature does not directly give a finite block family. Still open.
- η(xI, μ_1A, …, μ_NA) = Σ over colourings c : V → {0..N} of det(xP_0 + Σ_k μ_k P_k A P_k). The
  terms have degree |S_0| in x, not a common degree. So an elementary "average of
  real-rooted polynomials" argument does not apply. Theorem 2.6 (real stability) seems needed.
  An interlacing-families proof over vertex-insertion orders would need common interlacers. These
  are usually proved by stability as well.
- Conclusion: a Lean proof needs multivariate real stability. Mathlib does not have it. It also
  needs the stability of det(Σ A_k z_k + B) for PSD A_k, the polarization/multiaffine step, the
  spectral identity p_m = Σ μ_k^m (or tanh coefficients via even zeta values), and root
  continuity. That is a multi-week formalization, far beyond this run's remaining rounds.

**Next.**
- Another family re-reviews the (unchanged) draft and locks it.
- After that, any proof attempt is a long Lean project. One possibly cheaper direction is a
  finite family of real c_j with Σ_j c_j^m = p_m for all even m ≤ n (rational p_m are known:
  p_m = |t_{m-1}|). If one exists for each n, the limit step drops out, but Theorem 2.6 is
  still needed.
- The z_6 sign typo in problem.md's plain-English text (says 4/15, correct −4/15) is still
  there. I did not edit the problem description.

## Deep session 2, round 1 (2026-12-30/31, claude-opus-5-5, informed; statement now locked)

**Paper-search verdict "settled", checked again.** It cites the same source (Borcea-Brändén
2008, Thm 2.6) plus my own substitution argument. As before, the source proves a general
mixed-determinant theorem and does not state Conjecture 6.6. The step from it (i.i.d. labels,
spectrum of K = i·sign, truncation, Hurwitz limit) is not in print. So this is not
`already-solved` (same policy as before; see the owner question below). arXiv 2612.39302
has no real-rootedness result.

**Looking for an elementary route (thinking only).** None of these worked:
- *Random colourings with probabilities.* For a colouring c : V → {1..N} with independent
  colour probabilities q_j and block weights s_j, the average E_c det(xI − Σ_j s_j P_j A P_j)
  is monic, with cycle weights Σ_j (q_j s_j)^m. That covers every weight sequence
  p_m = Σ μ_j^m with Σ|μ_j| ≤ 1. Our μ_k = 2/((2k+1)π) have Σ μ_k² = 1, but Σ|μ_k| diverges,
  so the trick does not apply. Even when it does, the average of real-rooted polynomials
  still needs a common interlacer.
- *Discrete kernel.* With labels i.i.d. uniform on {1..N} (ties give 0), the average is exactly
  η(xI, θ_1A, …, θ_NA), where θ_k are the eigenvalues of (i/N)·sign(j−i). It is a clean finite
  object, but real-rootedness still comes only from Borcea-Brändén Thm 2.6.
- *Rank-one form.* iB_u = R_u (A⊗Θ) R_u^*, with an independent random row r_v of a unitary W per
  vertex. det is affine in each rank-one block, so the average is a mixed-characteristic-
  polynomial-type expression (as in MSS). Its real-rootedness is again a stability argument.
- *Remark 6.7 on C4.* det(xI + iX) for a skew X with edge weights a,b,c,d needs
  a²+b²+c²+d² = 4 and (ac ± bd)² = 4/3. With |a|=|b|=|c|=|d| = 1 the second value is 0 or 4,
  so no automorphism-invariant (up to signs) X exists for C4. A single-determinant form would
  have to break the symmetry.
Conclusion, unchanged: a Lean proof of the full claim needs multivariate real stability
(Thm 2.6 or MSS-style (1−∂) operators plus a Hurwitz limit). Mathlib has none of this.

**Lean partial result (verified by `lake build`).**
`MathsFactory/Arxiv261229742/ClaudeSingle.lean` proves
`det_matchingMatrix_real_roots : (matchingMatrix G lab).det.IsRoot z → z.im = 0`, so every
*single* labelling gives a real-rooted det(xI + iB_λ). The proof: B_λ is skew
(`skewAdj_swap`), −iB_λ is Hermitian (`hermMat_isHermitian`), matchingMatrix = charmatrix(−iB_λ),
and then Mathlib's `IsHermitian.charpoly_eq` applies. The build succeeded in 376 s, with only
deprecation and lint warnings. This is the easy fact the paper mentions. It is NOT the
conjecture, which concerns the average.

**Next (concrete, Lean-sized).**
- *Forest case of the Claim.* If G is acyclic, any two orientations differ by a switching
  D = diag(±1), D_u D_v = −1 exactly on the reversed edges (choose D along the unique paths
  from a root in each component). Then B_μ = D B_λ D, all dets are equal, abar G = det for the
  identity labelling, and real-rootedness follows from ClaudeSingle. The Lean work is building
  D from `SimpleGraph.IsAcyclic`.
- More generally, graphs with no even cycle of length ≥ 4: odd cycles cancel in each single det
  (a cycle and its reverse give i^m(1+(−1)^m)·Π = 0), so the det does not depend on λ. This is
  harder in Lean (it needs the permutation expansion).
- The full claim remains a long formalisation project (stability theory).

## Deep session 2, round 2 (2026-12-31, claude-opus-5-5, informed)

**Paper-search verdict "settled", checked again.** It is the same report as before: Borcea-Brändén
2008 Thm 2.6 plus my own substitution and limit argument. The source does not state Conjecture 6.6,
so I did not mark it already-solved. The policy question to the owner below still stands.

**Lean partial result: the forest case (verified by `lake build`).**
`MathsFactory/Arxiv261229742/ClaudeForest.lean` proves
`claim_of_isAcyclic : G.IsAcyclic → (abar G).IsRoot z → z.im = 0`. In words, Conjecture 6.6 holds
for every forest, as a fully proved Lean special case of the locked `Claim`. The file's pieces:
- `revSign lab lab' u v` is ±1 according to whether edge uv keeps its orientation.
  `skewAdj_eq_revSign_mul` gives B_{lab'}[u][v] = revSign · B_{lab}[u][v].
- `det_eq_of_switch`: if D v² = 1 and B' = D B D entrywise, then
  det(xI + iB') = det(xI + iB). The proof: matchingMatrix' = diag(D) · matchingMatrix · diag(D),
  and det(diag D)² = 1.
- `abar_eq_of_const`: if every labelling gives the same determinant, then abar G is that
  determinant. The proof uses `Fintype.card_perm` and the cancellation n!⁻¹ · n! = 1.
- `walkSign` is the product of revSign over the darts of a walk. `walkSign_adj`: in an acyclic
  graph, for paths p : r→u and q : r→v with u ~ v, walkSign q = walkSign p · revSign u v. The
  proof applies path uniqueness to three cases: v ∉ supp p gives q = p.concat; u ∉ supp q gives
  p = q.concat; if both are in the supports, takeUntil and lengths force u = v, which is
  impossible.
- `exists_switch`: D v = walkSign of (bypass of a chosen walk) from root(v) =
  (connectedComponentMk v).out to v. Adjacent vertices share a root.
- Then `claim_of_isAcyclic` follows from `det_matchingMatrix_real_roots` (ClaudeSingle).
The build succeeded (886 s). It gave only deprecation warnings (`path_unique`, `if_true`,
`dif_pos`) and the usual `module` warning. No sorry, axiom or native_decide.
The first attempt failed on two steps: a `rw` under a Decidable instance, and an entry computation.
I fixed both by switching to `simp only` and proving the matrix entry identity separately.

**What this means.** The case is mathematically easy: every forest has abar G = matching
polynomial with x ↦ x, w2 = −1. It is still the first real special case of the Claim in Lean.
The full claim still needs Borcea-Brändén stability, which Mathlib lacks.

**Next.**
- Extend the same file. Graphs whose only cycles are odd also have a det independent of λ
  (an odd cycle and its reverse cancel). This needs the permutation expansion of det and is not
  a switching argument, so it is harder.
- The smallest graph that is not a forest and has an even cycle is C4 (Abar = x⁴ − 4x² + 4/3).
  A Lean proof for C4 alone would need the explicit 24-term average. That is possible but has
  low value.
- The full Claim is a long project (multivariate real stability). Recommend that it stay
  `promising` or go `too-hard` for this run.

## Deep session 3, round 1 (2026-12-31, claude-opus-5-5, informed)

**Paper-search verdict "settled", checked again.** The report is the same: Borcea-Brändén 2008
Thm 2.6 plus my own substitution and limit argument. I already read the source (screen round). It
states a general mixed-determinant theorem and never states Conjecture 6.6. So I again did not
mark it already-solved, and the policy question below still stands. No new papers were opened.

**Idea: a finite route that avoids the spectral theory.** For the Lean roadmap I wanted to
replace the integral kernel K = i·sign on [0,1] (with eigenvalues 2/((2k+1)π), zeta values and an
infinite sum) by a finite object.
- Draw labels u ∈ {1..N}^V i.i.d. uniformly. Ties are allowed and give the entry 0. Let
  q_N(x) = E_u det(xI + iB_u). Then q_N = η(xI, θ_1A, …, θ_NA) exactly, where θ_j are the
  eigenvalues of the N×N Hermitian matrix Θ = (i/N)·sign(k−j). Equivalently, q_N is the cycle
  formula with weights P_N(m) = tr Θ^m.
- So q_N is real-rooted by Borcea-Brändén Thm 2.6, applied with finitely many blocks.
- Given that no two labels tie, the order pattern of u is a uniform labelling. Hence
  q_N = P(inj)·Abar + (1 − P(inj))·r_N, where r_N is monic of degree n with bounded
  coefficients, and P(inj) → 1. So q_N → Abar coefficientwise.
- The limit step is elementary. If p is monic of degree n with only real roots, then
  |p(z)| ≥ |Im z|^n. Passing to the limit, a root z of Abar with Im z ≠ 0 would give
  0 ≥ |Im z|^n > 0, which is impossible. No Hurwitz theorem is needed.
- With this route, a Lean proof needs only (i) Thm 2.6 for η(xI, θ_1A, …, θ_NA), i.e.
  multivariate real stability, which is still not in Mathlib, (ii) the finite identity
  q_N = conditional decomposition, and (iii) the |p(z)| ≥ |Im z|^n limit. It does not need
  p_m = Σ μ_k^m, tanh coefficients or zeta values. Step (i) is still the hard part.

**Computation** (`experiments/arxiv-2612-29742/claude/discrete_kernel.py`, about 1 min, seed 7,
exact Fractions). It brute-forces all N^n label vectors with exact principal minors.
- Graphs: C4, K4, K_{2,3}, C5 plus a chord, and 4 random graphs on 5 vertices (p = 0.6).
- Range: N = 1..5 on the 4-vertex graphs and N = 1..4 on the 5-vertex graphs.
- In every case, the brute-force q_N equals the cycle formula with weights tr Θ^m.
- Every q_N is real-rooted (exact Sturm count with multiplicity).
- The coefficients move towards Abar as N grows. For example, on C4 the constant term is
  1/4, 4/9, 19/32, 88/125 → 4/3. P_N(2) = 1 − 1/N exactly, and P_N(4), P_N(6), P_N(8) at
  N = 10, 20, 40 approach 1/3, 2/15, 17/315 at rate about 1/N.
- This is a computation, not Lean.

**Assessment.** No new Lean result this round. The whole claim is true by the informal
Borcea-Brändén argument. The one remaining barrier to a Lean proof is multivariate real
stability: stability of det(Σ z_k A_k + B) and the multiaffine-part/polarization step. That is a
multi-week formalisation, and further rounds in this run would not finish it. I recommend status
`too-hard` for the factory, keeping the Lean partial results ClaudeSingle (each single
labelling) and ClaudeForest (forests), plus the roadmap above.

**Next, for anyone who picks this up later.**
- Formalise real stability for multiaffine polynomials and Borcea-Brändén Thm 2.6, specialised to
  η(xI, θ_1A, …, θ_NA). Then do the finite tie decomposition, then the |p(z)| ≥ |Im z|^n limit.
- A cheaper partial result would be graphs with no even cycle. There every principal minor
  det B[S] = Pf(B[S])² counts the perfect matchings of G[S] (at most one), so it does not depend
  on λ. This needs Pfaffians or the permutation expansion in Lean.

## Questions for the owner

- The paper search called this "settled" because it follows from a published general theorem
  (Borcea-Brändén 2008, Thm 2.6) by a short argument that is not in print. I recorded it as
  **not** already-solved (no source states or proves Conjecture 6.6). Is that the policy you want
  for "easy corollary of a known theorem" cases?
- problem.md lists z_6 = 4/15; the correct value is -4/15 (see above).
