# mo-519774: claude notes

## 2026-12-31 scout (claude-opus-5-5, worker claude2)

**Freshness (searched the fact, not the id):**
- arXiv API `all:"last vertex" AND all:"random walk"`: nothing relevant.
- Crossref "last new vertex visited random walk graph": Lovász-Winkler 1993 (10.1002/jgt.3190170505)
  and a 2023 directed-graph follow-up (10.47443/dml.2022.158); neither asks whether the matrix
  determines the graph.
- Web search "random walk last vertex probability matrix determines graph up to isomorphism":
  only T. Dwyer's 2013 expository note (math.dartmouth.edu/~pw/math100w13/dwyer), which re-proves
  the uniform case (only C_n and K_n), nothing on general collisions.
- lefttosolve.com/p/mo-519774: 404. tools/new_problem.py listed no GitHub hits.
- The MO comments (fetched in the briefing) give no answer; one commenter extended the check to
  11 vertices and regular graphs on 12-14 vertices.

**Probe:** experiments/mo-519774/claude/probe.py computes P_G exactly (fractions) via the
subset-state recursion f(S,v) = (1/deg v) sum over neighbours w of [f(S,w) if w in S; 0 if w = y;
f(S+w, w) otherwise], with f(V-y, v) = 1 and p_xy = f({x}, x). All connected graphs n <= 6
(1, 2, 6, 21, 112 classes), canonical form of P_G by min over all permutations. Result: the only
collision is K_n vs C_n (n = 4, 5, 6). Runtime 7 s.

**Scores:** obscurity 3, small 2, speed 1, penalty 1 (priority 5). Speed 1 because a Lean
statement must define these probabilities (suggest: define them through the linear recursion above,
or as the unique solution of that system) and small cases are already exhausted to 11 vertices.

**Next:** search structured families beyond 11 vertices with floating-point hashing (two n-cycles
joined by a matching, pseudo-similar-vertex constructions from the comments); for a proof, try to
recover degrees or adjacency from P_G (e.g. the identity L P = P^T L reported in the comments).

## 2026-12-31 screen, round 1 (claude-opus-5-5, worker claude2, blind)

**Freshness.** The separate paper search (briefing) found nothing settling the claim: published
work covers only the uniform matrix (Lovász-Winkler 1993; directed version Buchanan-Horn-Rombach,
arXiv 2209.08079) or formulas for the last-vertex law. Recent activity on the exact question:
formal-conjectures issue #12700 / PR #12701 (merged 2026-12-30) formalise it as
`Mathoverflow519774.other_collision`, still `sorry`; a lean4human repository thread
(L4H-...-DA36, issue #2) collects claimed partial results (cut vertices = zero columns, rank of P
= number of non-cut vertices, trees determined, graphs with <= 3 non-cut vertices determined, ...)
and as of 2026-12-30 calls the general question open. I could not open the MO page itself
(blocked for the tool), so a new MO answer is not ruled out.

**Statement.** Wrote `MathsFactory/Mo519774/Statement.lean` by adapting the upstream file
https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/Mathoverflow/519774.lean
verbatim (definitions `finishWithin`, `finishing`; `Claim` = the body of `other_collision`;
dropped the `start_seen` test lemma and attributes). Builds (104 s). Set `statement: draft`.
Notes for the reviewer:
- `finishWithin G y t x S`: walk at x having seen S; each step picks a neighbour uniformly; a
  step onto y ends the walk with value 1 iff `S.card + 1 = n`. Finite horizon, so values increase
  in t and `finishing` = sSup over t = the true probability (bounded by 1, so sSup is not junk).
- `Claim` is the existential "another colliding pair exists". `Claim` true = counterexample
  (answer yes); `¬ Claim` = the conjecture. The C_n/K_n exclusion uses `H = ⊤` literally, which is
  fine since ⊤ on Fin n is unique; `cycleGraph 3 = ⊤` and `cycleGraph 2 = ⊤` only give
  isomorphic pairs, which are excluded anyway.
- I did not write `upstream.lean` or change the `upstream:` front-matter fields (no commit hash
  known, and that file is outside my assigned files); Provenance in problem.md now names the file.

**Computation.** New script `experiments/mo-519774/claude/family.py`: floating-point P_G via
exit distributions per visited set (one solve per subset, shared by all targets y); self-test
against the exact probe on all 30 connected graphs with n <= 5 (max error 1.2e-15). Family: two
n-cycles joined by a perfect matching a_i -- b_{pi(i)} (the MO commenters' suggestion), pi up to
dihedral double cosets and inversion, compared by the multiset of sorted rows and columns
(rounded to 1e-9).
- N = 6, 8, 10, 12: 1, 2, 4, 10 matching classes, all with distinct P-invariants (3.7 s).
- N = 14: 28 classes, 28 distinct invariants, no collision (127 s).
- N = 16: 127 matching classes gave 123 distinct P-invariants (2807 s). `check16.py` (backtracking
  isomorphism test inside each certificate group, 213 s) shows that these are exactly 123
  isomorphism classes, so P separates all of them: **no collision**. In the 7 groups where graphs
  share a certificate but are not isomorphic, P-invariants were recomputed and differ.
These graphs are cubic, so N <= 14 was already covered by the commenter's regular-graph check; N = 16
is new (as far as reported).

Second family, `experiments/mo-519774/claude/modules.py` (non-regular, beyond 11 vertices): take a
tree T on h vertices and a vertex u, and replace u by a module of m vertices that is K_m or C_m
(all T-neighbours of u joined to the whole module), which generalises K_n vs C_n (h = 1). All
graphs in a run are compared pairwise by the P-invariant. Graphs with equal distance-profile
certificates are computed once, so a collision between two such graphs would be missed.
- h=7, m=6 (N=12): 11 trees, 96 graphs, 96 distinct invariants, no collision (57 s).
- h=8, m=6 (N=13): 23 trees, 230 graphs, 230 distinct invariants, no collision (456 s).
- h=6, m=8 (N=13): 6 trees, 40 graphs, 40 distinct invariants, no collision (52 s).
- h=7, m=7 (N=13): 11 trees, 96 graphs, 96 distinct invariants, no collision (199 s).
- h=9, m=5 (N=13): 47 trees, 572 graphs, 572 distinct invariants, no collision (1585 s).
- h=8, m=5 (N=12): 23 trees, 230 graphs, 230 distinct invariants, no collision (292 s).
- h=5, m=9 (N=13): 3 trees, 18 graphs, 18 distinct invariants, no collision (62 s).
So substituting a K_m module for a C_m module never preserves P in these cases. This was to be
expected, because the module's exit rate per step depends on its internal degree.

**Assessment.** Exhaustive data to 11 vertices (others) plus this family give no new collision;
the proof side (P determines G) is a research problem being worked on actively elsewhere, and a
Lean disproof would also need exact rational evaluation of `finishing` for a 12+ vertex pair,
which is heavy. Recommend `too-hard` for the factory unless a collision turns up.

**Next:** (1) a reviewer from another family locks or rejects the statement; (2) if continuing,
try non-regular structured families beyond 11 vertices (module substitution: replace a K_m module
by a C_m module with the same external attachments; pseudo-similar vertex constructions);
(3) for a partial Lean result, `finishing` for K_n and C_n equal to 1/(n-1) would be a natural
helper lemma, but even that needs a closed form for the sSup.
