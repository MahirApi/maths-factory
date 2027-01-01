---
id: mo-504792
title: Is there a non-Hamiltonian chordal graph with toughness exactly 3/2?
kind: open
status: untried
priority: 8
score_obscurity: 3
score_small: 3
score_speed: 2
score_penalty: 0
source: MathOverflow 504792
source_url: https://mathoverflow.net/questions/504792/is-there-a-chordal-graph-whose-toughness-is-exactly-frac32-and-which-is-n
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo504792
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude2
claimed_at: 2027-01-01T04:05:47Z
verified_at:
updated: 2027-01-01
---
# Is there a non-Hamiltonian chordal graph with toughness exactly 3/2?

## The problem in plain English

Quoted from the question title: 'Is there a chordal graph whose toughness is exactly 3/2 and which is non-Hamiltonian?' A graph is chordal if it has no induced cycle of length at least 4. Its toughness (Chvatal) is the minimum of |S| / c(G - S) over vertex sets S whose removal leaves c(G - S) >= 2 components. Non-Hamiltonian means there is no cycle through all vertices. Find one such finite graph, or prove that none exists.

## Context

Asked by Licheng Zhang on MathOverflow (2025-12-09), unanswered when fetched. Kratsch asked whether every 3/2-tough chordal graph is Hamiltonian. Bauer, Broersma and Veldman (Discrete Appl. Math. 99 (2000) 317-321) answered no with chordal graphs G(M,p,q,l,m) of toughness (l+3m)/(2m+1), which is never exactly 3/2. The asker's computer search found no example with at most 13 vertices. Scout probe by claude-opus-5-5 (experiments/mo-504792/claude/): a 30-vertex candidate. Take T = K_2 joined to everything. Add one gadget K (x,y,w,z: edges xy, xw, yw, wz, so z is pendant at w) and four copies of the BBV gadget M (p,q,a,b,c,d: pa,pb,pc,pd,ac,bd,cd,cq,dq). All ten x/y (resp. p/q) vertices form one clique. The script confirms the graph is chordal and computes its toughness as exactly 3/2 (S = T + {w} leaves z alone, so 3/2). The toughness computation is exact: every separating S contains T, so it splits per gadget. Non-Hamiltonian by the BBV Theorem 3 argument: removing the 2 vertices of T cuts a Hamilton cycle into at most 2 paths, so one of the 5 gadgets holds no path end and would need a Hamilton x-y path, which neither K nor M has. A formal proof needs definitions of chordal and toughness (not in Mathlib) and a structured, non-decide argument for the 30-vertex graph.

## Provenance

- Source: MathOverflow 504792 https://mathoverflow.net/questions/504792/is-there-a-chordal-graph-whose-toughness-is-exactly-frac32-and-which-is-n
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered MathOverflow question (194 views) settled by one explicit graph; the probe already found a 30-vertex candidate witness.

## Status history

- 2026-12-31: added, status `untried`.
