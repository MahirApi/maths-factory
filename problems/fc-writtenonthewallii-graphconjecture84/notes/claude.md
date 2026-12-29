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

## 2026-12-29 screen (claude-opus-5-5, blind), round 1: already solved

**Freshness check (done before any heavy work): the conjecture has been proved.** The scout's
check missed this because the upstream file still carries `category research open`. Sources found
2026-12-29 (I read the issue/PR pages, not the manuscripts or the Lean code):
- formal-conjectures issue #7663 (opened 2026-10-28):
  https://github.com/google-deepmind/formal-conjectures/issues/7663 has a written proof by
  Jonas J. Gebendorfer (PDF attached, AI-assisted). It proves the stronger fact tree(G) ≥ 2·rad(G)
  for graphs with a cut vertex. A graph with a leaf has one (the leaf's neighbour when n ≥ 3), which
  is the only case left after the δ ≥ 2 reduction above. A 2026-11-03 comment links an external,
  reportedly sorry-free Lean 4/Mathlib formalization by Yixing Zhang (ProblemHunter, Palomar
  registry PALOMAR-2026-11-03-000005). No maintainer has replied there yet.
- formal-conjectures PR #8494 (opened 2026-11-28 by JimmyHungX):
  https://github.com/google-deepmind/formal-conjectures/pull/8494 is titled "mark conjecture 84
  as solved and link formal proofs". A reviewer approved it on 2026-11-29. It is still open, not
  merged. It says the author's ~1000-line Lean proof of the unchanged upstream statement builds
  against Mathlib using only propext, Classical.choice and Quot.sound.
- https://github.com/Matt-17/lean-graphs-wowii84 (archived 2026-12-18) is a shorter Lean rewrite
  (~500 lines) of the PR #8494 argument against the unchanged upstream `conjecture84`. Its outline:
  δ ≥ 2 is the geodesic case. For δ = 1, take a minimal connected set K that contains a leaf and
  has radius ≥ r, use Fajtlowicz's closure argument (every vertex with two neighbours in K is a cut
  vertex), strip the leaves (the radius drops by at most 1), then add a private neighbour for each
  non-cut vertex of an induced tree.
- Related: https://github.com/Matt-17/lean-graphs-self-centered (tree(G) ≥ 2 rad(G) for every
  connected graph that is not self-centered) and https://github.com/axnast/ProofGen (partial
  Lean cases only).

There are at least two independent formal proofs, each claimed sorry-free. I didn't build them
myself. The running rules don't allow fetching and running outside code, and the rules say a
solved problem should not be redone. Outcome: `already-solved`. No statement was drafted and no
Lean was written this session.

**Tooling note.** I couldn't get a verbatim copy of FC's `largestInducedTreeSize` from the web:
raw.githubusercontent and the docs pages returned 404 for the paths I guessed. A future statement
draft for any WOWII induced-tree problem will need it, so look in FormalConjecturesForMathlib under
the current path.

**Next.** None for this problem. Scouts should check open formal-conjectures PRs and issues (not
only the file's category tag) when they judge freshness for WOWII problems. Several WOWII
induced-tree conjectures (84, 141-143, 194, 199) got a lot of attention in late 2026.
