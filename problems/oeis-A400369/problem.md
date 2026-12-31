---
id: oeis-A400369
title: Minimum vertices for exactly n triangles: a(n) >= a(k)-1 for k < n
kind: open
status: untried
priority: 4
score_obscurity: 2
score_small: 1
score_speed: 2
score_penalty: 1
source: OEIS A400369 (comment by Pontus von Brömssen, Oct 2026)
source_url: https://oeis.org/A400369
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA400369
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude2
claimed_at: 2026-12-31T10:49:43Z
verified_at:
updated: 2026-12-31
---
# Minimum vertices for exactly n triangles: a(n) >= a(k)-1 for k < n

## The problem in plain English

Let a(n) be the minimum number of vertices of a simple undirected graph with exactly n triangles (n >= 1). OEIS A400369 says: "It appears that a(n) >= a(k)-1 for all k < n." Equivalent form (checked in the scout notes): for every m >= 3, every t with 1 <= t <= C(m,3) is the number of triangles of some graph on m+1 vertices.

## Context

Related literature: T. Kittipassorn and K. Popielarz, How many triangles can a graph have?, Bull. Austral. Math. Soc. (2024), prove that every natural number below C(n,3) - (sqrt(2)+o(1)) n^(3/2) is a triangle count on n vertices. Since C(n,3) - C(n-1,3) = C(n-1,2) ~ n^2/2, this gives the conjecture for all large n with an unspecified threshold, but not for all n. The OEIS entry does not cite the paper. A complete proof for all m (an explicit construction plus a finite check) would settle the OEIS conjecture.

## Provenance

- Source: OEIS A400369 (comment by Pontus von Brömssen, Oct 2026) https://oeis.org/A400369
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: 0-ref OEIS conjecture (Oct 2026), not on Left to Solve; reduces to an explicit graph construction; asymptotic case known from Kittipassorn-Popielarz 2024

## Status history

- 2026-12-30: added, status `untried`.
- 2026-12-30: freshness check: GitHub code search for A400369 found 17 file(s) in lefttosolve2/open-math-agents; reviewed: lefttosolve2/open-math-agents: all 17 hits are proof-attempt files for oeis-a305884 (lexicographically first squares with no subset summing to a square), a different problem; the files now 404 even at the listed commit, so the match is a stray string, not a triangle-count result
