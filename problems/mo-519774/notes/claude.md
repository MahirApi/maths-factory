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
