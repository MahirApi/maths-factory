---
id: mo-516850
title: Infinitely many n with a graph having exactly half its spanning subgraphs connected
kind: open
status: too-hard
priority: 6
score_obscurity: 3
score_small: 1
score_speed: 2
score_penalty: 0
source: MathOverflow 516850
source_url: https://mathoverflow.net/questions/516850/can-arbitrarily-large-graphs-have-exactly-half-their-spanning-subgraphs-connecte
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo516850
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
# Infinitely many n with a graph having exactly half its spanning subgraphs connected

## The problem in plain English

A spanning subgraph of a simple graph G is any subset of its edges, taken on the full vertex set; it is connected when the resulting graph on all n vertices is connected. A graph with m edges has 2^m spanning subgraphs, so 'exactly half connected' means the number C(G) of connected spanning subgraphs equals 2^(m-1). Question (one self-contained part): Are there infinitely many integers n for which some simple graph on n vertices has exactly half of its spanning subgraphs connected?

## Context

Asked by Philip Weiss on MathOverflow (2026-11-12, 168 views, unanswered when fetched). Examples given: n=1 (trivial), n=2 (single edge, 1 of 2), n=3 (triangle, 4 of 8); exhaustive search finds none for n=4,5,6; explicit constructions give examples at n=7 (prism + a vertex joined to 4 corners of one rectangular face, 4096 of 8192), n=8, n=9. The number of such graphs up to isomorphism for n=1..10 is 0,1,1,0,0,0,1,1,2,12. Probe (claude, experiments/mo-516850/claude/probe.py, subset recurrence for C(G)): triangle C=4=2^2; exhaustive labeled search reproduces counts 0,1,1,0,0,0 for n=1..6 (so none up to iso at n=4,5,6); the asker's n=7 construction gives C=4096=2^12 (half). Freshness: Crossref ('connected spanning subgraphs half number reliability') and arXiv ('connected spanning subgraphs half') API searches, and a web search, found no paper on graphs with exactly half their spanning subgraphs connected or C(G)=2^(m-1); OEIS has no match for 0,1,1,0,0,0,1,1,2,12.

## Provenance

- Source: MathOverflow 516850 https://mathoverflow.net/questions/516850/can-arbitrarily-large-graphs-have-exactly-half-their-spanning-subgraphs-connecte
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Fresh, obscure, precisely-stated MathOverflow question; probe reproduces the data; a single explicit construction (infinite family) would settle the existence direction.

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. Drafted Statement.lean (IsHalfConnected G: 2*#{H<=G connected} = #{H<=G}; Claim: set of n with such a graph on Fin n is infinite). It builds, and ClaudeExamples.lean proves sanity checks (K2 is half connected, the one-vertex graph is not). Computation: no circulant half graph for 4<=n<=13. Prism + apex on a square is half only at k=3, and no prism, Moebius ladder or full-apex prism (k=3..6) is half. Hand analysis: a 2-sum of half graphs is never half, and gadget substitutions lead to exponential Diophantine equations. Still open per Kao's note, formal-conjectures (merged 2026-12-30) and other 
