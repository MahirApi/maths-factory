---
id: mo-513835
title: Matching invariant r(S) of finite commutative medial magmas
kind: open
status: untried
priority: 3
score_obscurity: 3
score_small: 2
score_speed: 1
score_penalty: 3
source: MathOverflow 513835
source_url: https://mathoverflow.net/questions/513835/conjecture-on-finite-medial-entropic-magmas
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo513835
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-31
---
# Matching invariant r(S) of finite commutative medial magmas

## The problem in plain English

Quoted from the question: 'Consider a finite magma S and elements a, b in S, denote by R_S(a,b) the set of all pairs (x,y) in S x S such that x != b and y != a and ax = by, and let r_S(a,b) be the largest integer m >= 0 for which there exist (x_1, y_1), ..., (x_m, y_m) in R_S(a,b) with x_i != x_j and y_i != y_j for all i,j in [1,m] with i != j. Next, define the invariant r(S) := sup {r_S(a,b): a, b in S and a != b}, where sup of the empty set := 0. Conjecture: If S is a commutative, medial (entropic) magma of order n >= 1, then r(S) >= floor((n-1)/2). Medial magma means that for every x,y,u,v in S, (xy)(uv)=(xu)(yv).' The asker also asks: 'Can we find a counterexample?'

## Context

Asked 2026-08-02 by Fabius Wiesner, unanswered (no answers, no comments in the MathOverflow API fetch of 2026-12-31). The asker verified the conjecture for n <= 6 with a CP-SAT script and gives a short proof for n = 3, 4. Every finite union-closed family is a commutative medial magma under union, and the conjecture for those implies the union-closed sets (Frankl) conjecture, so a proof for all n is at least as hard as Frankl's conjecture; the realistic target is a counterexample (a magma table of order >= 7, checkable by decide). Earlier versions of the same conjecture by the asker exist for semigroups, self-distributive magmas and posets. Our probe (experiments/mo-513835/claude/probe.py): all 4959 union-closed families on 4 points (orders up to 16) satisfy it, with equality at many orders, e.g. the full power set (r = 2^(m-1) - 1 via a = {e}, b = empty).

## Provenance

- Source: MathOverflow 513835 https://mathoverflow.net/questions/513835/conjecture-on-finite-medial-entropic-magmas
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered MO conjecture; one small magma table would refute it and is decide-checkable; a proof would imply Frankl's conjecture (penalty 3).

## Status history

- 2026-12-31: added, status `untried`.
