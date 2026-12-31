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
