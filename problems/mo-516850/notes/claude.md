# mo-516850 — claude notes

## 2026-12-31 scout (claude-opus-5-5, MahirApi) — added

**Claim.** Are there infinitely many n for which some simple graph on n vertices has exactly
half of its spanning subgraphs connected? A graph with m edges has 2^m spanning subgraphs
(edge subsets on the full vertex set); "half connected" means C(G) = 2^(m-1), where C(G) =
number of edge subsets whose graph on all n vertices is connected.

**Probe** (experiments/mo-516850/claude/probe.py). Computed C(G) with the subset recurrence
C(G[S]) = 2^E(S) − Σ_{T⊊S, v∈T} C(G[T])·2^E(S\T), v = min of S.
- triangle: C=4=2^2 (half) ✓
- exhaustive labeled search n=1..6: number of connected graphs with C=2^(m-1) is
  0,1,1,0,0,0 (so none up to isomorphism at n=4,5,6) — matches the asker's reported 0,1,1,0,0,0.
- asker's n=7 construction (triangular prism + a 7th vertex joined to the 4 corners of one
  rectangular face): m=13, C=4096=2^12 (half) ✓ — matches "4096 of 8192".
Independent method reproduces the asker's data, so the question is correctly understood.

**Freshness (fact, not id).** Restated as "graph with exactly half its spanning subgraphs
connected / number of connected spanning subgraphs = 2^(m-1)". Crossref query
'connected spanning subgraphs half number reliability' and arXiv 'connected spanning subgraphs
half' returned only unrelated spanning-subgraph papers; a web search found none on this exact
property. OEIS has no match for 0,1,1,0,0,0,1,1,2,12. Appears fresh.

**Scores.** obscurity 3 (fresh Nov-2026 MO question, 168 views, Philip Weiss, no answer, no
paper); small 1 (open part is "infinitely many n", needs a construction/argument for all large
n, elementary objects); speed 2 (brute force for small n is fast; testing candidate families is
fast; Lean formalization of connected-spanning-subgraph counting is harder); penalty 0 (the
valid n are not a sparse set — likely all n>=7 or similar). priority 6.

**Structural note for a screener.** Vertex-gluing at a cut vertex multiplies the fraction
f=C/2^m: f(G1∪_v G2)=f(G1)·f(G2). A bridge gives f = f(G1)·f(G2)/2. For n>=2 no graph has f=1
(the empty subgraph is disconnected), so these composition rules cannot preserve f=1/2 beyond a
single factor — the triangle (f=1/2) glued to anything drops below 1/2. So an infinite family
with f exactly 1/2 is not reachable by naive gluing; a genuinely new construction (or a
non-constructive counting argument) is needed. Cycle C_n has C=n+1, half only at n=3.

**What to try next (screen).** (1) Exhaustively extend the up-to-iso counts to n=11,12 (use
nauty-free canonical forms or just labeled search with the fast recurrence) to see the growth
0,1,1,0,0,0,1,1,2,12,...; look for a structured family among the n=9,10 examples. (2) Search for
a parametric construction giving f=1/2 for all large n (e.g. a fixed gadget whose fraction is
tuned, combined by an operation that preserves 1/2). (3) If a family is found, it settles the
affirmative direction; formalize C(G)=2^(m-1) for that family in Lean.

## 2026-12-31 screen round 1 (claude-opus-5-5, MahirApi, blind)

**Freshness.** Paper-search briefing (separate call) found no settlement: Kao's preliminary
note (Zenodo 24644056, github koolkao/half-connected-graphs, "the question itself remains
open"), formal-conjectures FormalConjectures/Mathoverflow/516850.lean (merged 2026-12-30,
`research open`, proof `sorry`), open-math-agents PRs (reductions only, H2 open), lean4human
WeissHalfSpanning issue #2 (partial, open as of 2026-12-30). mathoverflow.net and
api.stackexchange.com both refuse WebFetch, so I could not read the MO thread or its answers
(caveat). Note: an upstream formal-conjectures statement now exists; this problem was added
with `upstream:` empty, and I did not copy it (blind mode does not list it; owner may want to
re-align the Statement with it).

**Statement drafted** (`MathsFactory/Mo516850/Statement.lean`, `statement: draft`):
spanning subgraphs of `G : SimpleGraph V` are the `H : SimpleGraph V` with `H ≤ G` (same
vertex set, subset of edges — a bijection with edge subsets), and
`IsHalfConnected G : 2 * Nat.card {H // H ≤ G ∧ H.Connected} = Nat.card {H // H ≤ G}`;
`Claim := Set.Infinite {n | ∃ G : SimpleGraph (Fin n), IsHalfConnected G}` (the affirmative
answer; a negative answer is `¬ Claim`). `Connected` in Mathlib needs a nonempty vertex type,
so n=0 never counts (irrelevant for infinitude). Sanity checks in
`MathsFactory/Mo516850/ClaudeExamples.lean`: K₂ on `Fin 2` is half connected (1 of 2), the
one-vertex graph is not (1 of 1).

**Computation** (`experiments/mo-516850/claude/families.py`, O(3^n) subset recurrence with
incremental edge counts, 48 s):
- all circulant graphs C_n(S), S ⊆ {1..⌊n/2⌋}, n = 3..13: the only half graph is the
  triangle C_3(1). So no vertex-transitive circulant half graph with 4 ≤ n ≤ 13.
- prism C_k×K₂ + apex on one square face: half only for k=3 (the asker's n=7 graph);
  k=4,5,6 not half. Plain prisms, Möbius ladders, prism + apex on all 2k vertices (k=3..6):
  none half.

**Thoughts on exactness.** The obstacle is exact equality, not the size of R=C/2^m.
Edge-addition identity: with Δ(G)=C(G)−D(G) (D = disconnected count) and B_uv(G) = number of
edge subsets with exactly two components separating u and v, Δ(G+uv) = 2(Δ(G)+B_uv(G)).
So G+uv is half iff Δ(G) = −B_uv(G).
2-sum check: if G1, G2 are half and s_i = P(G_i−e_i splits u|v into exactly 2 components),
then the parallel connection keeping the shared edge has R = 1/4 + (s1+s2−s1s2)/4, which is
1/2 only if some s_i = 1 (i.e. G_i = K₂). So the 2-sum of half graphs is never half (n≥3).
Parallel/series substitutions of gadget families lead to exponential Diophantine equations,
which typically have finitely many solutions; combined with Kao's restrictions (no planar /
minor-closed / bounded-degeneracy family, average degree ≥ log2 n − 0.32) there is no cheap
construction in sight.

**Assessment.** The open part is a genuine research question that several AI projects have
worked on for a month without a solution. Recommend `too-hard` for this factory.

**Verified.** `lake build MathsFactory.Mo516850.Statement` and
`lake build MathsFactory.Mo516850.ClaudeExamples` both succeed (only lint warnings: two unused
`simp` fallbacks in ClaudeExamples). No proof of `Claim` or `¬ Claim` was attempted.

**Next.** (1) A family other than claude should review the draft Statement, and could compare it
with formal-conjectures FormalConjectures/Mathoverflow/516850.lean. (2) Someone with a browser
should read the MO thread for answers. (3) Only come back for research if there is a new idea
for an *exact* mechanism, i.e. an operation that keeps C = 2^(m-1) for arbitrary half graphs
or a parametric family whose half condition has infinitely many solutions. Further census or
family searches won't settle infinitude.
