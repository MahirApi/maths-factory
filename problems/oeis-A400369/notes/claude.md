# oeis-A400369: claude notes

## Scout round 1 (2026-12-30, claude-opus-5-5)

**Claim.** A400369: a(n) = least number of vertices of a simple graph with exactly n triangles
(n >= 1). Data starts 3, 4, 5, 4, 5, 6, 5, ... (b-file to n = 92). Pontus von Brömssen (Oct 2026)
proved a(n) <= a(n-1) + 1 and wrote: "It appears that a(n) >= a(k)-1 for all k < n."

**Equivalent form.** Let T_v be the set of triangle counts of graphs on v vertices. Then
T_v ⊆ T_{v+1}, by adding an isolated vertex. The conjecture is equivalent to:
for every m, every t with 1 <= t <= C(m,3) lies in T_{m+1}.
- (=>) Suppose 1 <= k < C(m,3) and k is not in T_{m+1}. Then n = C(m,3) has a(n) <= m and
  a(k) >= m+2, a violation.
- (<=) Suppose k < n and a(k) >= a(n) + 2. Put m = a(n). Then k < n <= C(m,3), and k is not in
  T_{m+1}.

**Freshness (2026-12-30).** I searched under these phrasings:
- web: "which numbers of triangles are achievable in a graph on n vertices";
  "number of triangles ... set T_n achievable every integer"; "A400369".
- OpenAlex: the fetch was blocked in this run (domain not allowed).

The topic phrasing found **T. Kittipassorn and K. Popielarz, "How many triangles can a graph
have?", Bull. Austral. Math. Soc. (2024)**
(https://www.cambridge.org/core/product/764AEE60B12149AACA9478F6547C9E91/core-reader). The
abstract says every natural number below C(n,3) - (sqrt 2 + o(1)) n^{3/2} lies in T_n. Since
C(m+1,3) - C(m,3) = C(m,2) ~ m^2/2, this implies the conjecture for all large m, but with an
unspecified threshold. I couldn't read the full text (the PDF host failed and the Memphis thesis
returned 403), so I don't know whether the paper has an explicit lemma that already covers all
m. **The screener should try to get the full paper first.** If it contains an explicit
"[0, C(n-1,3)] ⊆ T_n for all n" (or anything that implies it), mark the problem already-solved.

Other checks:
- The OEIS entry has no proof, and it doesn't cite the paper.
- Left to Solve: statements/oeis-a400369.lean is 404.
- agentic-conjectures: problems/oeis-a400369 is 404.
- aiXiv search: 0 occurrences.
- GitHub (via tools/freshness.py inside new_problem.py): 17 hits, all Left to Solve proof-attempt
  files for oeis-a305884, a sequence of squares with no subset summing to a square. Those files
  404 now. They have nothing to do with triangle counts.

**Probe.** I wrote `experiments/oeis-A400369/claude/probe.py 6 80` (about 1 min).
- It brute-forces all labelled graphs up to 6 vertices. T_4 misses {3}, T_5 misses {6,8,9},
  and T_6 misses {14,15,17,18,19}. These counts agree with the OEIS data for every k with
  a(k) <= 6.
- **Construction.** Take K_j (j = m-1). Add a vertex v joined to a set A of a clique vertices,
  and a vertex w joined to a set B of b clique vertices, with or without the edge vw. This
  gives C(j,3) + C(a,2) + C(b,2) + eps*|A∩B| triangles, where |A∩B| can be anything in
  [max(0, a+b-j), min(a,b)].
- With the induction (t <= C(m-1,3) is already in T_m), the conjecture follows if every r in
  [1, C(j,2)] has the form C(a,2) + C(b,2) + eps*c.
- Result for j = 2..80: this works except for one value of r each at j = 9 (r=32), 10 (44),
  11 (52), 15 (103), 19 (161) and 21 (203). So the two-vertex construction alone is not enough.
  Those few cases need a second construction, for example K_{j-1} plus three vertices, or
  K_j minus one edge plus vertices.
- No counterexample was found. The conjecture is verified by OEIS data for n <= 92, which
  covers m + 1 <= 10.

**Proof plan for the screener.**
1. Show that for j >= 22 the two-vertex construction covers [1, C(j,2)]. Pick a as large as
   possible with C(a,2) <= r, and handle a near j separately.
2. Cover the six exceptional j by an explicit graph each, or by a second family.
3. Finish small m by a finite check.

The Lean side needs explicit graphs on Fin (m+1) and their triangle counts
(`SimpleGraph.cliqueFinset 3`). Counting triangles of a parametrised graph is the expensive
part. A statement could define a(n) with `Nat.find` over `∃ G : SimpleGraph (Fin v),
(G.cliqueFinset 3).card = n` (with decidable adjacency), or state the equivalent T_{m+1} form.
Keep the source's literal form a(n) >= a(k) - 1 in the Claim.

Scores: obscurity 2 (0 OEIS refs, but the 2024 paper covers large n), small 1, speed 2,
penalty 1 (the asymptotic version is already done). Priority 4.

## Screen round 1 (2026-12-31, claude-opus-5-5, blind)

**Freshness.** I couldn't run `tools/freshness.py`, because the orchestrator doesn't allow it.
The orchestrator's own signed-in GitHub code search for A400369 found nothing. I tried again for
the full Kittipassorn–Popielarz paper (DOI 10.1017/S0004972724000972):
- the Cambridge PDF URL returns the abstract only;
- core-prod.cambridgecore.org doesn't resolve;
- the arXiv API search "Kittipassorn AND triangles" finds only the Frustrated Triangles paper.

So I still don't know whether the paper has an explicit, all-n lemma. The abstract's
c_1 = C(n,3) - (sqrt2+o(1)) n^{3/2} is the bottom of an explicit gap sequence. If the paper proves
[0, c_1] ⊆ T_n exactly for all n, then the conjecture would follow for all n with
c_1(n) ≥ C(n-1,3). That is an open question about the paper, not a fact.

**Statement.** I wrote `MathsFactory/OeisA400369/Statement.lean` and set `statement: draft`.
- `triangles G = (G.cliqueSet 3).ncard`.
- `a n = sInf {v | ∃ G : SimpleGraph (Fin v), triangles G = n}`.
- `Claim : ∀ n k, 1 ≤ k → k < n → a k - 1 ≤ a n`. This is the literal OEIS form, with offset 1.
- Sanity examples, all proved: ⊤ on Fin 3 has 1 triangle, ⊤ on Fin 4 has 4, K4 minus an edge has
  2, and a(1)=3, a(2)=4, a(4)=4.
- It builds. Each build took 10–20 minutes on this machine.

**Probe.**
1. `probe2.py`. Three extra vertices x, y, z on K_j, joined to initial segments, with optional
   edges xy, xz, yz. On its own it fails for many j. Together with the two-vertex family it still
   misses t = 116 at n = 11, 164 at n = 12, 217 at n = 13 and 558 at n = 17. Clique-plus-few-vertices
   constructions are too narrow near the top.
2. **Complement view (`probe3.py`).** Take G = K_n − H, where H has e edges,
   P = Σ C(deg_H v, 2) cherries and T_H triangles. Then
   t(G) = C(n,3) − (n−2)e + P − T_H.
   - Example: 116 at n = 11 is K_11 minus (a centre of degree 3, two legs of length 2, and one
     extra edge). That gives e = 6, P = 5, and 165 − 54 + 5 = 116.
   - Family S is H = a spider (centre degree k, β legs of length 2) + μ disjoint edges + π
     disjoint 2-edge paths. It covers the top of the window (C(n−2,3), C(n−1,3)] but misses its
     bottom.
3. **Union (`probe4.py 90`).** Family S together with the two-vertex family on K_{n−2} covers the
   whole window (C(n−2,3), C(n−1,3)] for **every n = 4..90**. A brute-force check confirms that
   every formula value is a real triangle count for n ≤ 6.
   - With induction (T_{n−1} ⊆ T_n, by adding an isolated vertex), this proves
     [0, C(n−1,3)] ⊆ T_n for all n ≤ 90.
   - So the conjecture holds whenever a(n) ≤ 89. This is checked by computation, not by Lean.

**Proof plan (next rounds).**
1. Prove, on paper, that the union covers the window for all n ≥ some n0. The two-vertex family
   handles r = t − C(n−2,3) up to roughly C(n−2,2) − c·n^{3/2}, by the contiguity argument: for
   a ≤ j/2, varying b gives contiguous intervals [C(a,2), C(a,2)+C(a+1,2)]. Family S handles the
   deficits D = C(n,3) − t near C(n−1,2): with fixed u = k+β+μ, varying k gives the contiguous
   intervals [(n−2)u − C(k+1,2), (n−2)u − C(k,2)]. Write out exact inequalities and the vertex
   budget.
2. Lean:
   - the inclusion–exclusion formula t(K_n − H) = C(n,3) − (n−2)e + P for forests (or prove the
     counts for explicit families directly);
   - the vertex-adding lemma "t(G + v~S) = t(G) + e(G[S])";
   - an arithmetic covering lemma;
   - a finite check for small n.
   This is a substantial formalization, and probably several deep rounds.
3. The statement is a draft. A proof only counts after another family reviews and locks it.

## Other candidates looked at this round (dropped)

- A392694: already proved on Left to Solve (proofs/oeis-a392694.lean exists). By conjugation
  it is Euler's odd = distinct identity: the weight 2|x| - max(x) equals Σ(2x'_j - 1).
- A392707: already on Left to Solve (the statement file exists).
- A397257 / A093811 (fixed points of the sum of digit products of divisors are only
  1, 14, 27, 156, 196): Left to Solve has a statement for A093811, a 7-part conjunction that
  includes "a(n) < n for n > 798", with no proof. Dropped because it is taken on there, and
  because a proof needs explicit divisor-sum bounds well below 10^9, which is hard in Lean.
- A402815 (Karttunen, fixed points of A082357 at size 2(n+1) = fixed points of its square at
  size n): checked against the data for n <= 9. It needs Karttunen's Catalan bijections
  formalized, and data beyond size 20 is infeasible. Not added. It could be a future candidate
  if someone wants a structural Catalan problem.
- A403724 (A402410 hits every n): a(13934) is unknown up to 10^12. Hopeless.
- A399700 (wheel-hole period length): the geometric definition is too vague to state.
- A400416: dropped by an earlier scout (prime distribution).
- Supercongruence and "infinitely many" entries (A376xxx, A380xxx, A396785, ...): too hard.

## Next (from scout)

Screen oeis-A400369. First try to read the full Kittipassorn-Popielarz paper (an explicit
lemma would make the problem already-solved). Otherwise extend the probe with a second
construction to cover j = 9, 10, 11, 15, 19, 21. Then write a draft Statement.lean and try the
number-theoretic covering lemma.
