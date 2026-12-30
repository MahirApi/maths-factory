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
