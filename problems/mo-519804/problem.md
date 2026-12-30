---
id: mo-519804
title: Triangle-free graphs: is domination number <= matching number - minimum degree + 2?
kind: open
status: already-solved
priority: 6
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 1
source: MathOverflow 519804
source_url: https://mathoverflow.net/questions/519804/domination-matching-and-minimum-degree-in-triangle-free-graphs-is-%ce%b3-%e2%89%a4-%ce%bd-%e2%88%92-%ce%b4
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo519804
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-30
---
# Triangle-free graphs: is domination number <= matching number - minimum degree + 2?

## The problem in plain English

Quoted from the question: "Let $G$ be a connected triangle-free graph on $n \ge 3$ vertices, with domination number $\gamma$, matching number $\nu$ and minimum degree $\delta$. Is it true that $$\gamma(G) \le \nu(G) - \delta(G) + 2 \;?$$" In plain words: in a connected graph with no triangles and at least 3 vertices, the smallest number of vertices whose closed neighbourhoods cover the graph is at most (size of a largest matching) minus (smallest degree) plus 2. A single counterexample graph would settle it negatively.

## Context

Asked on MathOverflow on 2026-12-17 by Sylvain Le Coassin (Laboratoire Holopsia); the inequality came from an automated conjecture generator, checked with help from Claude. No answer when fetched. The asker reports it holds for all 20,671,522 connected triangle-free graphs with at most 13 vertices, more than 130,000 random triangle-free graphs on 10 to 22 vertices, blow-ups of C5 and C7, Andrasfai graphs, Clebsch and Mycielski graphs; equality for K_{d,d}, C5, C5[2], C5[3], And(3), And(4). The well-known gamma <= nu (no isolated vertices) is the starting point. Asker's reduction: it suffices that for every vertex v, V minus N[v] can be dominated by at most nu - delta + 1 vertices. A minimal counterexample (fewest edges) can be assumed to have every edge incident to a vertex of degree exactly delta.

## Provenance

- Source: MathOverflow 519804 https://mathoverflow.net/questions/519804/domination-matching-and-minimum-degree-in-triangle-free-graphs-is-%ce%b3-%e2%89%a4-%ce%bd-%e2%88%92-%ce%b4
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Fresh unanswered MO graph inequality with many tight cases; one counterexample graph settles it, and our unequal blow-up probe (n<=20) finds 227 equality cases, so it is tight and may break in a structured family

## Status history

- 2026-12-30: added, status `untried`.
- 2026-12-30: screen (blind) by MahirApi / claude-opus-5-5: already-solved, status `untried` -> `already-solved`. Already solved: someone else proved γ ≤ ν − δ + 2 for connected triangle-free graphs on n ≥ 3 vertices in Lean on 24 Dec 2026. The project is https://github.com/Ranbaixin/lean-m519804-601f8c9a (commit a7341c7, proof credited to OpenAI Codex agents). I opened its Challenge.lean myself. The theorem MO519804.domination_matching states the full claim, γ + δ ≤ ν + 2, with exactly the MathOverflow hypotheses, using a minimum dominating set and a maximum matching. The same project also proves the asker's stronger prescribed-vertex reduction. In the extract of Solution.lean (about 800 lines) I saw no 
