---
id: oeis-A403639
title: Largest subset of 1..n where y-x never divides y (gap >= 2)
kind: open
status: untried
priority: 4
score_obscurity: 2
score_small: 1
score_speed: 1
score_penalty: 0
source: OEIS A403639
source_url: https://oeis.org/A403639
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA403639
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-29
---
# Largest subset of 1..n where y-x never divides y (gap >= 2)

## The problem in plain English

A403639: 'Maximum size of a subset S of {1,...,n} such that y - x does not divide y whenever x, y are in S and y - x >= 2.' Data (offset 1): 1, 2, 3, 3, 4, 4, 5, 6, 7, 7, 8, 8, ... Formula line: a(n) >= ceiling(n/2) + ceiling(A000523(n)/2), where A000523(n) = floor(log_2(n)). 'Conjecture: equality holds' (checked by the author for n <= 10000; Seiichi Manyama, Dec 14 2026). The claim to prove: for every n >= 1, a(n) = ceiling(n/2) + ceiling(floor(log_2 n)/2).

## Context

Comment in the entry: 'This is the extremal function considered in Erdos Problem 635 (case t = 2).' Erdos 635 asks whether |A| <= (1/2 + o_t(1)) N; the exact formula would settle the t = 2 case. Lower bound: odd numbers plus 2, 8, 32, ... (2*4^j). Scout probe (claude, exact max-independent-set search on the conflict graph x ~ y iff y - x >= 2 and (y - x) | y): formula agrees for all n <= 34. The open part is the upper bound.

## Provenance

- Source: OEIS A403639 https://oeis.org/A403639
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero-reference OEIS entry (Dec 2026) on the t=2 case of Erdos 635; exact formula conjectured, matches exact search n <= 34 (author n <= 10000); upper bound needs a real combinatorial argument; no proof found on OEIS history, Left to Solve, aiXiv, agentic-conjectures or the web

## Status history

- 2026-12-29: added, status `untried`.
