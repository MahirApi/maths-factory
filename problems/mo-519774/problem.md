---
id: mo-519774
title: Does the Lovász-Winkler last-vertex matrix distinguish graphs?
kind: open
status: too-hard
priority: 3
score_obscurity: 2
score_small: 1
score_speed: 1
score_penalty: 1
source: MathOverflow 519774
source_url: https://mathoverflow.net/questions/519774/does-the-lov%c3%a1sz-winkler-random-walk-finishing-matrix-distinguish-graphs
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo519774
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person: MahirApi
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-31
---
# Does the Lovász-Winkler last-vertex matrix distinguish graphs?

## The problem in plain English

Let G be a finite connected simple graph on n >= 2 vertices. Define the matrix P_G = (p_xy), where p_xy is the probability that a simple random walk starting at x walks to y last (visits every other vertex before its first visit to y; p_xx = 0). Quoted: "The cycle C_n and the complete graph K_n give the same matrix: p_xy = 1/(n-1) whenever x != y (and 0 otherwise). An excellent paper of Lovász and Winkler proved that these are the only graphs with this uniform matrix. Question. Can any other pair of nonisomorphic graphs yield the same matrix?" Here 'same matrix' means equal up to a simultaneous relabelling of rows and columns (the asker confirmed this in a comment). Precise claim to settle: if G and H are non-isomorphic connected simple graphs on the same vertex count with P_G = P_H up to relabelling, then {G, H} = {C_n, K_n} (n >= 4). A counterexample is one explicit pair of graphs.

## Context

Asked 2026-12-17 by Philip Weiss, unanswered. Lovász-Winkler, 'A note on the last new vertex visited by a random walk', J. Graph Theory 17 (1993) 593-596, DOI 10.1002/jgt.3190170505, proved only C_n and K_n have the uniform matrix. Asker checked all connected graphs up to 9 vertices; a commenter (using an AI tool) reports up to 11 vertices and all regular graphs on 12-14 vertices, no other collision; he also notes the identity L P = P^T L (L the Laplacian) and a side conjecture Aut(P_G) = Aut(G) except for cycles (checked to 10 vertices). Another commenter suggests testing two n-cycles joined by a perfect matching. Our probe (experiments/mo-519774/claude/probe.py, exact fractions, 7 s) confirms: for n <= 6 the only collision is K_n vs C_n. Lean side is the hard part: the statement must define the last-vertex probabilities, e.g. via the subset-state linear recursion f(S,v) used in the probe.

## Provenance

- Source: MathOverflow 519774 https://mathoverflow.net/questions/519774/does-the-lov%c3%a1sz-winkler-random-walk-finishing-matrix-distinguish-graphs
- No upstream Lean statement at scouting time; since then formal-conjectures added
  FormalConjectures/Mathoverflow/519774.lean (`Mathoverflow519774.other_collision`, PR #12701,
  merged 2026-12-30). Statement.lean (draft, 2026-12-31) adapts it verbatim; a different model
  family reviews it.
- Why picked: One explicit pair of graphs would settle it; very new MO question with no answer; but small cases already searched to 11 vertices and the Lean definition of the probabilities is heavy.

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: statement drafted (claude-opus-5-5), adapted from formal-conjectures.
- 2026-12-31: re-scored, priority 5 -> 3: Exact question now formalised upstream (formal-conjectures PR #12701) and worked on actively elsewhere; no collision in exhaustive data to 11 vertices (others) nor in two structured families to 16 vertices (ours); proof side is a research problem and a Lean disproof needs exact finishing values on 12+ vertices
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. The question is still open. Formal-conjectures merged a Lean statement of it on 2026-12-30 (`Mathoverflow519774.other_collision`, PR #12701), which still ends in sorry. A separate lean4human thread calls the general question open as of the same day. I could not open the MathOverflow page itself, so a new answer there is not ruled out. I copied the upstream definitions (finishWithin, finishing) word for word and the Claim body into MathsFactory/Mo519774/Statement.lean. It builds with lake in 104 s, and problem.md now has statement: draft and statement_author: claude-opus-5-5. I left the upstrea
