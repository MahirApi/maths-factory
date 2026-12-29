# claude notes: fc-writtenonthewallii-graphconjecture84

## 2026-12-29 scout (claude-opus-5-5), round 1

**Freshness.** formal-conjectures `WrittenOnTheWallII/GraphConjecture84.lean` still says
`category research open` (checked 2026-12-29). A web search for WOWII Conjecture 84 found no proof or
counterexample. Related 2026 work on WOWII induced-tree conjectures: arXiv:2608.01396 (proofs of
Conjectures 141-143, with Lean), arXiv:2609.19195 (Conjecture 194 refuted). Neither mentions 84.

**Reduction (informal, easy).** Claim: `2 * rad(G) / δ(G) ≤ tree(G)` for connected G with δ ≥ 1.
- If δ ≥ 2: a shortest path between two vertices at distance diam(G) is an induced path, so
  tree(G) ≥ diam + 1 ≥ rad + 1 > rad ≥ 2 rad / δ. Nothing to prove.
- So the conjecture is exactly: **every connected graph with a vertex of degree 1 has an induced
  tree on at least 2·rad(G) vertices.**
- Literature: Erdős, Saks, Sós, "Maximum induced trees in graphs" (JCTB 1986), Theorem 2.1:
  t(G) ≥ 2 rad(G) − 1 for every connected G (proof by induction, via a shortest path from a
  non-cut vertex to a farthest vertex). https://core.ac.uk/download/328818555.pdf (403 for my
  fetcher, content from a search summary; read it before relying on the exact statement).
  The conjecture asks for one more vertex when G has a leaf. C_{2k} plus a pendant vertex gives
  equality (rad = k, tree = 2k), so the bound is tight.
- A counterexample must be H + pendant at w with t(H + pendant) = 2r − 1, so every maximum-size
  induced tree of H containing w has ≤ 2r − 2 vertices. Twin vertices, triangles and cones on a
  cycle all failed by hand.

**Probe.** `experiments/fc-writtenonthewallii-graphconjecture84/claude/probe.py` writes every
graph with a leaf as H + pendant at w, with exact tree(G) and rad(G) by brute force over subsets.
- Exhaustive: all labelled H on ≤ 6 vertices, so all connected graphs with a leaf on ≤ 7 vertices.
  No counterexample.
- Random (seed 84): 3000 G(n,p) with n in [6,9]; 3000 sparse large-radius graphs (cycle or random
  tree plus short chords) with n in [6,13], so G has ≤ 14 vertices. No counterexample.
- Runtime: a few minutes in total.

**Next.** Try to adapt the Erdős–Saks–Sós induction to the "leaf" case. A natural lemma: for
connected H and any vertex w, some induced tree contains w and has ≥ 2·rad(H + pendant at w) − 1
vertices. A proof would then need Mathlib `SimpleGraph.radius`/`eccent` plus the FC helper
`largestInducedTreeSize` copied verbatim. A counterexample is unlikely given the probe.
