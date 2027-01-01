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

## Screen round 2 (2026-12-31, claude-opus-5-5, blind)

**Freshness.** I tried the paper's open-access PDF link from Semantic Scholar
(`.../S0004972724000972a.pdf`). It returns the abstract page only, saying "purchase temporarily
unavailable". So I still can't tell whether the paper has an all-n lemma. The orchestrator's
GitHub code search found no hits.

**Threshold graphs (`threshold.py 40`).** These are graphs built by adding isolated or
dominating vertices. They are not enough: they miss some t ≤ C(n-1,3) for n = 6..35. Dropped.

**Result: a complete informal proof, with part of it checked by computation, not by Lean.**
Let n be the number of vertices and j = n-2. By induction (T_{n-1} ⊆ T_n), it is enough to
cover the window t = C(j,3) + r, 1 ≤ r ≤ C(j,2). Two families do it.

- **Family B.** Take K_j plus vertices v ~ A and w ~ B, with the edge vw, where |A| = a,
  |B| = b ≤ min(a, j-a) and |A∩B| = c ≤ b. Then t = C(j,3) + C(a,2) + C(b,2) + c. The
  triangles are those inside K_j, v with a pair in A, w with a pair in B, and vwx for x in A∩B.
  - For fixed a, varying b and c covers r in [C(a,2), C(a,2) + C(min(a,j-a)+1, 2)].
  - Consecutive a's chain while C(min(a,j-a)+1,2) ≥ a-1. For a > j/2 this is
    (d+1)(d+2) ≥ 2j with d = j-a.
  - So with d* the least d for which (d+1)(d+2) ≥ 2j (so d* ≤ √(2n)+1), B covers
    **r ≤ C(j-d*+1, 2) - 1**.
- **Family S.** Take G = K_n minus H, where H is a spider (centre degree k, β ≤ k legs of length
  2) plus μ disjoint edges. H is a triangle-free forest, so inclusion–exclusion gives
  t = C(n,3) - (n-2)e + P, with e = k+β+μ and P = C(k,2)+β cherries. H uses 1+k+β+2μ ≤ n
  vertices.
  - Write Δ = C(n,3) - t; the window is C(n-1,2) ≤ Δ < C(n-1,2) + C(j,2).
  - Fix e, and let s = max(0, 2e+1-n) and K = ⌊e/2⌋. The values k in [s, K], β in [0, k] are all
    feasible, and they give P in [C(s,2), C(K+1,2)]. So Δ covers
    I_e = [(n-2)e - C(K+1,2), (n-2)e - C(s,2)].
  - Start at e0 = ⌈(n-1)/2⌉, where I_e0 contains C(n-1,2), and chain upward through e.
- **Large n, crude conditions.** Take e from e0 to e0 + d* + 6.
  - (C1) C(K(e+1)+1,2) ≥ n-3 + C(s(e),2), so consecutive I_e overlap.
  - (C2) the start condition.
  - (C3) S reaches Δ ≥ C(n-1,2) + C(j,2) - C(j-d*+1,2), which meets B's range.
  - Analytically, s ≤ 2d*+14 and C(K+1,2) ≥ (n-3)²/32. Then (C1) needs about
    (n-3)²/32 ≥ 5n + 32√(2n) + 128, and (C3) needs 7(n-2) ≥ (d*+7)(2d*+13), about
    3n ≥ 44√n + 134. Both hold for n ≥ 400. This is an informal check; it should be redone
    carefully before formalizing.
- **Computation.**
  - `crude.py 97 200000`: (C0)–(C3) hold for every n in [133, 200000]. They fail for n ≤ 132.
  - `intervals.py 3000`: the chained intervals alone already cover the window for every n in
    [97, 3000]. They fail for some n ≤ 96.
  - `probe5.py 120` (about 1 min): the exact value sets of B and S cover the window for every
    n in [4, 120].
  - Together with the analytic bound for n ≥ 400, this covers all n. That proves
    [1, C(n-1,3)] ⊆ T_n for all n, which is equivalent to the conjecture.
- **Status of this proof:** informal argument plus computation. Nothing is in Lean yet. The
  statement is still a draft and needs review by another family.

**What a Lean proof needs (deep sessions).**
1. Triangle counts of the two explicit graph families on Fin n, in closed form. Family S is the
   hard one: either a general "complement of a triangle-free forest" count, or a direct count.
2. The interval-chaining arithmetic for n ≥ N0. Use explicit d*, either via Nat.find or by
   taking d = ⌈√(2j)⌉ through Nat.sqrt. Use the crude inequalities, with nlinarith or
   polyrith-style bounds.
3. The finite range n < N0 (N0 ≈ 133 with the crude conditions). Checking about C(131,3) values
   one by one is too heavy for `decide`. Better options:
   - sharpen the crude conditions so N0 is small (about 20?), then handle the rest by interval
     lists checked with `decide` on a Bool function;
   - or prove a per-n interval-list checker correct once and run it with `decide`
     (no native_decide).
4. The reduction from "a k - 1 ≤ a n" to the windows (Nat.sInf API, monotonicity of T_v under
   adding an isolated vertex).
This is several deep rounds of work, but every step is concrete.

**Novelty caveat.** Kittipassorn–Popielarz (2024) already give the large-n case
asymptotically. What is new here is the explicit all-n covering. Any write-up must cite them.

**Next round (round 3 of the screen).** Pick one:
- start the Lean side with family B's triangle-count lemma, which is the easier family; or
- tighten the crude inequalities so the finite range is small. For example, allow k < s with
  β ≥ s-k, and allow b > j-a in family B.
Then end the screen as `promising`.

## Screen round 3 (2026-12-31, claude-opus-5-5, blind)

**Freshness.** I tried one more full-text URL for Kittipassorn–Popielarz
(`cambridge.org/core/services/aop-cambridge-core/content/view/764AEE60...`). It returned the
abstract, references and a purchase notice, and no theorem statements. So it is still unknown
whether the paper has an explicit all-n lemma. The orchestrator's GitHub code search found no
hits. I couldn't run `tools/freshness.py`, because the orchestrator doesn't allow it.

**Re-derivation of the large-n argument (on paper, informal but careful).** Notation as in
round 2: j = n-2, and d = d* is the least d with (d+1)(d+2) ≥ 2j.
- **Family B** chains from a = 1 to a = j-d. It covers r ∈ [0, R_B], where
  R_B = C(j-d,2) + C(d+1,2). Then C(j,2) - R_B = d(j-d-1).
- **Family S** therefore has to cover Δ ∈ [C(n-1,2), C(n-1,2) + d(j-d-1) - 1].
  - **Start.** Take e0 = ⌈(n-1)/2⌉, so s0 ≤ 1. This needs C(⌊e0/2⌋+1,2) ≥ (n-2)/2, which is
    true for n ≥ 20 or so.
  - **Chain.** Consecutive intervals overlap when C(K_{e+1}+1,2) ≥ n-3 + C(s_e,2).
  - **End.** Take e1 = e0 + d + c. The top of I_{e1} is at least
    C(n-1,2) + (n-2)(d+c) - C(2d+2c+2,2).
  - The end condition then reduces to c(n-2) ≥ d² + d(4c+2) + (c+1)(2c+1) - 1.
    - With c = 1 it **fails**, since it needs n ≥ d²+6d+7 ≈ 2n.
    - With c ≥ 3 it holds for large n, because d² ≈ 2n.
    - Round 2 used c = 6.
  - The chain condition needs roughly n²/32 ≥ 5n + O(√n). That is the bottleneck that pushes the
    crude N0 to about 133.

**New check: `intervals2.py N [coarse]`.** This is a finer interval version, meant as the finite
part of a Lean proof.
- **What it does.**
  - B gives one r-interval per (a, b): c ∈ [max(0,a+b-j), b]. Here b may exceed j-a.
  - S gives one Δ-interval per (e, k): β ∈ [max(0,2e+1-n-k), min(k,e-k)].
  - The script sorts and merges these and checks that the window [1, C(j,2)] is covered.
- **Result:** the window is covered for **every n = 4..450**, with no failures. The run took a few
  minutes.
- **Coarse mode** (one interval per a and one per e, as in `intervals.py`) fails for most
  n ≤ 88. The per-(a,b) and per-(e,k) refinement is what makes the interval argument work for
  small n.
- **What this gives:** the full window argument is now checked by computation for n ≤ 450 using
  intervals only, with no explicit sets. The crude analytic conditions are checked by computation
  for n ∈ [133, 200000]. The informal analytic proof covers n ≥ 400.
- **Overall:** [1, C(n-1,3)] ⊆ T_n for all n, which proves the conjecture. Status: informal
  proof plus computation. Nothing is in Lean.

**Plan for a deep session (Lean).**
1. Graph lemmas on `Fin n`:
   - the triangle count of family B, K_j + v~A + w~B + vw, equals C(j,3)+C(a,2)+C(b,2)+|A∩B|;
   - the triangle count of K_n minus (spider + matching) equals C(n,3)-(n-2)e+C(k,2)+β.
   - A cheaper route for S may be to build it as a vertex-addition sequence instead.
2. A Bool checker `cover n`: merge the O(n²) intervals of `intervals2.py` (or a sparser subset)
   and prove it sound once.
   - Running it with kernel `decide` for n < N0 ≈ 133 may be heavy (about 10⁴ intervals per n).
   - Two ways to lighten it: lower N0 analytically to about 30 by using the per-(e,k) intervals
     in the analysis, or generate only the intervals the merge actually needs.
3. The analytic part for n ≥ N0 (nlinarith with Nat.sqrt for d*).
4. The reduction from `a k - 1 ≤ a n` to window coverage (Nat.sInf, and monotonicity of T_v via
   an isolated vertex).

The statement is still a **draft**. It needs a review by another family before any proof can count.

## Deep round 1 (2027-01-01, claude-opus-5-5, informed)

**Freshness.** The orchestrator's GitHub code search for A400369 found no hits. The 17 briefing
hits are the oeis-a305884 Left to Solve files that the scout already reviewed; they're unrelated.
The paper-search report again found only Kittipassorn–Popielarz (asymptotic, body unread), so the
problem stays open. The statement is now **locked** (reviewed by gpt-6.2-sol).

**Simplification: family B alone is enough, apart from 6 values** (`deep1.py 120`, about 1 min).
I used only the version with the vw edge: r = C(a,2)+C(b,2)+c, where c ≤ a, c ≤ b, a ≤ J and
a+b ≤ J+c. For J = 1..120, this covers every r in [1, C(J,2)] except (J,r) =
(9,32), (10,44), (11,52), (15,103), (19,161) and (21,203). Family S isn't needed.

The six exceptions have witnesses of the form K_{J-1} plus three vertices x, y, z, all three edges
xy, xz, yz present, with neighbourhoods X, Y, Z in the clique. The Venn sizes found are:
- J=9: |X|=5, |Y|=6, |Z|=7, |XY|=3, |XZ|=4, |YZ|=6, |XYZ|=3
- J=10: 6, 7, 8, 4, 5, 6, 3
- J=11: 6, 8, 9, 4, 5, 8, 4
- J=15: 6, 13, 13, 5, 5, 12, 4
- J=19: 6, 17, 17, 5, 5, 16, 4
- J=21: 9, 18, 19, 7, 8, 17, 6

Triangles: C(J-1,3) + C(|X|,2) + C(|Y|,2) + |XY| + C(|Z|,2) + |XZ| + |YZ| + 1.

**Lean: `MathsFactory/OeisA400369/ClaudeGraph.lean` builds, with no sorry.** A build took between
1 and 20 minutes on this PC. It contains:
- `extend H N`: adds a last vertex to a graph on `Fin n`, joined to `N`.
- `cnt G k M`: the number of k-cliques inside M.
- `cnt_extend`: cnt (extend H N) (k+1) M = cnt H (k+1) (pre M) + [last ∈ M] · cnt H k (pre M ∩ N).
  This recursion computes the triangle count of any graph built by adding vertices.
- `cnt_top`: cliques of ⊤ are C(|M|, k).
- `Ach v t`, `ach_succ` (add an isolated vertex), `ach_le_choose`.
- `familyB J a b c`: Ach (J+2) (C(J,3)+C(a,2)+C(b,2)+c) under the feasibility conditions above.
- `claim_of_window`: **the Claim follows from**
  `∀ J r, 1 ≤ r → r ≤ C(J,2) → Ach (J+2) (C(J,3)+r)`.

So what's left is pure arithmetic plus six concrete graphs.

**What's left (next rounds).**
1. *Exceptions* (`ClaudeExc.lean`). Build each witness as `extend (extend (extend ⊤ X) Y') Z'`,
   with explicit `Finset (Fin _)` defined by value filters. Compute its count by rewriting with
   `cnt_extend` and `cnt_top`, then `decide` the card values of the concrete finsets.
2. *Arithmetic covering* (`ClaudeArith.lean`): for J ∉ {9,10,11,15,19,21} and 1 ≤ r ≤ C(J,2),
   ∃ a b c feasible with r = C(a,2)+C(b,2)+c. Plan:
   - The feasible set R_J grows with J, so it's enough to prove [1,C(22,2)] ⊆ R_22 and, for each
     J ≥ 23, the top window C(J,2) - D, 0 ≤ D ≤ J-2. Small J ≤ 21 are checked directly.
   - Analytic top window for large J: chain over s = a+b fixed and a ∈ [s/2, (J+s)/3]. The
     intervals [C(a,2)+C(s-a,2)+s-J, C(a,2)+C(s-a,2)+s-a] are contiguous there (the step 2a-s+1
     is at most the length J-a+1 when 3a ≤ J+s). Consecutive s overlap once (2J-s)²/36 ≳ s/2.
     That needs about J ≥ 110 (informal estimate).
   - Finite part, J ≤ ~110: a kernel `decide` on a Bool checker. Per value, search a and get c
     from r - C(a,2) - C(b,2); use a·(a-1)/2 rather than `Nat.choose` in the checker. That's
     about 6000 top-window values plus 1540 values for J ≤ 21. If kernel time is too high, use
     a certificate list made by a Python script.
3. `Proof.lean`: `claim_of_window` + window lemma (family B ∪ the exceptions).

## Deep round 2 (2027-01-01, claude-opus-5-5, informed)

**Freshness.** The orchestrator's GitHub code search for A400369 found no hits. The 17 briefing
hits are the same unrelated oeis-a305884 files. Nothing new from the paper search.

**Result: the whole arithmetic covering lemma is verified in Lean.**
`MathsFactory/OeisA400369/ClaudeArith.lean` builds, with no sorry.
- `Good J r` means r = C(A,2)+C(B,2)+c with A ≤ J, c ≤ A, c ≤ B and A+B ≤ J+c. These are the
  family-B values.
- **Main theorem.** `good_all : ∀ J r, 1 ≤ r → r ≤ C(J,2) → isExc J (C(J,2)-r) ∨ Good J r`.
  `isExc` flags exactly the six pairs (J, D) = (9,4), (10,1), (11,3), (15,2), (19,10), (21,7),
  where D = C(J,2)-r.
- **Top window, J ≥ 71 (`top_large`).** This uses an explicit rule with no search; the
  experiment is `deep2.py`.
  - Set R = r+J. Let a be largest with a²+a ≤ R (via a generic `Nat.find` floor lemma), and put
    y = R-a²-a ≤ 2a+1.
  - If y ≤ a: write y = i²+c' with i ≤ I = (J-a)/3 and c' ≤ J-a-i, and take
    (A,B,c) = (a+i, a-i, c'+2a-J).
  - Otherwise: write y-a-1 = i(i+1)+c', and take (A,B,c) = (a+1+i, a-i, c'+2a+1-J).
  - The bounds needed are 7a ≤ 5J (from 2a²+2a ≤ J²+J), 2a ≥ J, and I ≥ 7 with
    a+I ≤ I²+(J-a). They hold for J ≥ 71.
- **Top windows, J ≤ 70 (`top_small`).** This is a certificate: `ClaudeCert.lean`, 2415 triples
  generated by `gencert.py 70`. `allOK 0 certRows = true` is proved by `decide +kernel`, which
  is kernel evaluation, not native_decide. Soundness of the checker is proved.
- **Monotonicity.** `Good J r → Good (J+1) r`, plus witnesses at J+1 for the six exceptional
  values (`exc_next`, from `excwit.py`). With these, the top windows give everything.
- **Build times.** The first build of `ClaudeCert.lean` took 1163 s, mostly loading. A rebuild of
  `ClaudeArith.lean` takes about 2 min.
- `deep2.py 2000`: the direct rule, using exact search over i, already works for every J ≥ 36. The
  crude analytic bound used in Lean needs J ≥ 71.

**What's left: the six exceptional graphs, then `Proof.lean`.**
1. `ClaudeExc.lean`: for each exceptional (J, r), `Ach (J+2) (C(J,3)+r)`. Each witness is K_{J-1}
   plus x ~ X, y ~ Y ∪ {x}, z ~ Z ∪ {x,y}; Venn sizes are in deep round 1.
   - Build it as `extend (extend (extend ⊤ X) Y') Z'` and count with `cnt_extend` three times,
     plus `cnt_top`.
   - This needs `cnt (extend H N) 2 M` and `cnt _ 1 _` (the card) on concrete finsets of
     `Fin (J-1)`. Use `decide` on the cards of explicit filters; J-1 ≤ 20, so this is cheap.
   - An alternative: pick the sets so that X, Y, Z are intervals in `Fin (J-1)` and reuse
     `card_fin_Ico`.
2. `Proof.lean`: `theorem proof : Claim := claim_of_window hW`, where hW comes from
   `good_all` + `familyB` (a Good triple gives the graph directly) + `ClaudeExc` for the flagged
   cases. Then run `python tools/check.py oeis-A400369`.

## Deep round 3 (2027-01-01, claude-opus-5-5, informed)

**Freshness.** The orchestrator's GitHub code search for A400369 found no hits. The 17 briefing
hits are the same unrelated oeis-a305884 files. The paper search again found only the
Kittipassorn–Popielarz asymptotic result (body unread).

**Result: SOLVED. `python tools/check.py oeis-A400369` prints PASS.**
- `exc3.py` (under 1 s): it builds X, Y, Z from the Venn sizes of deep round 1, checks the
  formula against the target C(J,3)+C(J,2)-D, and brute-forces the triangle count of each actual
  graph. All six agree.
- `ClaudeExc.lean` contains:
  - `nIns S` (S plus the new last vertex), with its `pre`/inter lemmas;
  - `cnt_ext_univ` and `cnt_ext_nIns`;
  - `familyC m X Y Z`: `Ach (m+3) (C(m,3)+C(|X|,2)+C(|Y|,2)+|Y∩X|+C(|Z|,2)+|Z∩X|+|Z∩Y|+1)`,
    proved by seven recursion equalities and omega;
  - `exc9` … `exc21`, with literal finsets and `decide` for the cards.
- A first attempt failed: `simp only` left `choose (2+1)` unreduced. Explicit
  `show (2:ℕ)+1 = 3 from rfl` simp lemmas fixed it. The build took 728 s.
- `Proof.lean` contains:
  - `window`, which combines `good_all` with `familyB`, and uses `exc*` for the six `isExc` cases;
  - `proof : Claim := claim_of_window window`. The build took 22 s.
- I wrote `results/oeis-A400369.md`. It cites Kittipassorn–Popielarz for the asymptotic version.

**Next.** None for the proof. Someone with access to the Kittipassorn–Popielarz full text should
check whether it already has an explicit all-n lemma (a novelty question, not a correctness one).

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
