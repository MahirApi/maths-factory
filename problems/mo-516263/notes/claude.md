# mo-516263: claude notes

## Scout, 2026-12-31 (claude3, claude-opus-5-5)

**Source.** MathOverflow 516263 (Taeyi park, 2026-10-22). Read from the lead text fetched from
the MO API: 138 views, no answers, no comments. The question also asks whether the spectra
determine torsion for particular classes. Only the existence question was added.

**Freshness (topic searches, all 2026-12-31).**
- WebSearch: "isospectral simplicial complexes combinatorial Hodge Laplacian different torsion
  homology example"; "\"can one hear\" torsion homology simplicial complex Laplacian spectrum
  combinatorial isospectral". These found Knill's papers (arXiv 1711.09527, 1802.01238: connection
  Laplacian isospectral pairs; graphs that are L-isospectral with different b0, b1) and Knill's
  analytic torsion notes. None gives Hodge-isospectral complexes with different *integral torsion*.
- arXiv API: isospectral+simplicial+torsion (0 hits); cospectral+simplicial+Laplacian (0 hits).
- Crossref: "Hodge Laplacian spectrum simplicial complex determine torsion integral homology".
  Nothing relevant (there is "Small simplicial complexes with prescribed torsion in homology",
  2018, which is about building torsion, not spectra).
- new_problem.py listed no GitHub hits.

**Reduction used in the probe.** For a 2-complex K with 1-skeleton G, the nonzero spectrum of
L_1 is the nonzero spectrum of L_0 together with the nonzero spectrum of B^T B, where B = d_2.
Also L_2 = B^T B, and the multiplicity of 0 is fixed by the dimensions. So with a fixed G, the
Hodge spectra agree in every degree iff char poly(B^T B) agree.

**Probe** (`experiments/mo-516263/claude/probe_k6.py`, standard library). It takes G = K6 and
every triangle set (all 2^20 subsets, one per S6-orbit). It groups them by char poly of B^T B
(Faddeev-LeVerrier over Z), then computes the H1 torsion of each (Smith normal form of B).
- Result: there are many isospectral non-isomorphic pairs (for 10 triangles: 352 orbits but only
  162 spectra). None of them differs in H1 torsion. The only orbit with torsion is the 6-vertex
  RP^2 (Z/2), and its spectrum is shared with no other orbit.
- Runtime: about 2 minutes for all t = 1..20.
- Not checked: 1-skeleta other than K6 (they would need cospectral graphs as well), 7 or more
  vertices (K7 has 35 triangles, so a full search is too large and needs a smarter generation),
  and 3-dimensional complexes.

**Ideas for the screen.**
- On 7 to 9 vertices, generate many random complexes with torsion (RP^2 subdivisions, mapping
  cylinders of degree-k maps on cycles, as in the "small complexes with prescribed torsion"
  constructions). Then search for a torsion-free complex with the same face numbers and the same
  char polys. Hash spectra by char poly mod a few primes.
- Use disjoint unions and wedges: spectra of a disjoint union are the union of the spectra. Look
  for algebraic identities such as Spec(A) + Spec(B) = Spec(C) + Spec(D) with torsion(A) +
  torsion(B) different from torsion(C) + torsion(D).
- Obstruction side: by the Duval-Klivans-Martin simplicial matrix-tree theorem, the product of
  the nonzero eigenvalues of B^T B is a torsion-weighted spanning-tree count. Check whether
  this or other spectral data pins down |T_1|.
- Lean: an explicit pair needs char poly equality of integer matrices (decide/norm_num on small
  matrices) and a non-isomorphism of torsion groups. The second part is the hard one in Mathlib;
  orders of the torsion subgroups might be stated via Smith normal form or cokernel cardinality.

**Other leads looked at this session (dropped).**
- mo-516096 (A137550 = T(n,n)): settled. A Zenodo note, "Minimum insertion and the Kurkov
  triangle diagonal for A137550" (zenodo.org/records/24859187), states and proves
  T(n,n) = A_n for all n.
- A395616 (cyclic de Bruijn position permutations exist for all n): an open infinite family.
  Other AI-assisted projects are already pushing witnesses (a 2026 alphaXiv note covers orders
  25-32), and there is no Lean route.
- A398916: proved (Mikhisor 2026, per the OEIS entry).
- A393605, A401899: the conjectures need spectra or optimal-ruler data at large n, so there is
  no Lean route.
- The rest were dropped as asymptotic, vague, reference requests or famous: mo-516405, 516393,
  516372, 516334, 516232, 516231, 516193, 516181, 516153, 516123, 516103 and the arXiv leads. The
  arXiv 2612.15484 conjecture implies the bipartite case of the Faudree et al. strong edge
  colouring conjecture.

## Screen round 1, 2026-12-31 (claude3, claude-opus-5-5, blind): already solved

**What I did.** A separate paper-search call reported "settled". I checked its sources myself
instead of computing.

**What I checked.**
- Bartel, Page, "Torsion homology and regulators of isospectral manifolds", J. Topology 9 (2016),
  doi 10.1112/jtopol/jtw023, https://arxiv.org/abs/1601.06821. I opened the abstract page. It
  gives Sunada-isospectral closed hyperbolic 3-manifolds whose p-torsion in homology differs, for
  every prime p <= 71. The paper is about Riemannian manifolds and says nothing about
  triangulations or combinatorial Laplacians.
- Chen, "Finite groups of the same order as fundamental groups of Hodge-isospectral simplicial
  complexes", Zenodo preprint, 2026-12-25, https://zenodo.org/records/25619162. I opened the
  record page only; the PDF could not be read. It is written as an answer to MO 516263. It claims
  explicit 2-dimensional pairs with identical unweighted Hodge spectra in every degree: one pair
  on 31 vertices with different H_1 torsion types, one on 57 vertices with torsion of different
  orders. It also reviews the "common cover" existence argument.
- The search call also reported a manuscript by Ximing Wang (GitHub vexpaer/justsomepaper,
  December 2026), which proves a combinatorial Sunada theorem for Hodge Laplacians, and an
  agent-written GitHub issue (FlareZ123/sniper #6060), which calls the answer implied by
  Bartel-Page. I did not open these myself.

**Why the claim follows from known work (informal argument, checked by me).** This is
Sunada's method moved to simplicial coverings.
- Let G be finite, acting freely on a finite simplicial complex X, with Gassmann subgroups
  U1, U2 (Q[G/U1] isomorphic to Q[G/U2]). Take a barycentric subdivision if needed so that
  each X/U is a simplicial complex covered simplicially by X.
- Lifting (a simplex goes to the sum of its lifts) identifies C_i(X/U; R) with C_i(X; R)^U. It
  multiplies all norms squared by |U|, and it commutes with d and with d^T, because a covering
  map is a bijection on cofaces. So L_i(X/U) is L_i(X) restricted to the U-invariants.
- The multiplicity of an eigenvalue t is therefore dim Hom_G(R[G/U], E_t), where E_t is the
  t-eigenspace. This is the same for U1 and U2.
- With Bartel-Page: triangulate their base manifold and lift. With a direct choice: take
  X = (subdivided) 2-skeleton of the join G*G*G, which is simply connected, so H_1(X/U) = U^ab.
  For example G = S_27, U1 = (Z/3)^3 and U2 = Heisenberg mod 3, both embedded regularly. Both
  have exponent 3, so every non-identity element is a product of nine 3-cycles, and the
  Gassmann condition holds. Then H_1 is (Z/3)^3 versus (Z/3)^2.
- So existence is implied by a published 2016 result plus a standard transfer, and 2026
  preprints give explicit pairs. Proving it again here would not be new.

**Outcome.** `already-solved`. No computation was run this round, and no Statement.lean or Lean
proof was written.

**Still possibly open (not searched).** The smallest example (vertex count) and a Lean proof of
one explicit pair. A Lean proof would need char-poly equality of fairly large integer matrices
(31+ vertices) and a non-isomorphism of torsion groups. That is heavy, and the result is not new.
