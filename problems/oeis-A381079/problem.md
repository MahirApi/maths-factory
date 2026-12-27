---
id: oeis-A381079
title: Partitions whose greatest multiplicity equals the sum of distinct parts: only four zeros?
kind: open
status: solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A381079
source_url: https://oeis.org/A381079
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA381079
answer:
statement: locked
statement_sha256: 35326c17f2a22edca397ed50c8f8ab7b52aea204dc4f3a93d162287fcb85e169
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:41:59Z
updated: 2026-12-27
---
# Partitions whose greatest multiplicity equals the sum of distinct parts: only four zeros?

## The problem in plain English

A381079: 'Number of integer partitions of n whose greatest multiplicity is equal to their sum of distinct parts.' Offset 0; data 0, 1, 0, 0, 1, 1, 0, 3, 1, 3, 1, 2, 0, 7, 2, 6, 7, 11, 3, 19, ... Comment (Gus Wiseman, Mar 2025): 'Are there only 4 zeros?' The zeros for n >= 1 in the data are n = 2, 3, 6, 12 (a(0) = 0 is listed too, a convention for the empty partition). The question: is a(n) > 0 for every n >= 1 other than 2, 3, 6, 12? Example from the entry: (3,2,2,1,1,1,1,1,1) has greatest multiplicity 6 and distinct parts 3+2+1 = 6, so it counts for n = 13.

## Context

Expected answer: yes. For n >= 16 the partition with one part k = (n-7) div 3, part 2 repeated k+3 times and part 1 repeated j = n-3k-6 (1 <= j <= 3) times works: greatest multiplicity k+3 = 1+2+k. Small n by explicit witnesses, and n = 2, 3, 6, 12 by exhaustion (at most 77 partitions). Claude notes have the full argument and a probe.

## Provenance

- Source: OEIS A381079 https://oeis.org/A381079
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, open question by the author (Wiseman, 2025) with no answer on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's LeanOpenProblems list or aiXiv; one explicit construction per n settles it and the finite part is a small exhaustive check.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: re-scored, priority 8 -> 8: Screen confirmed the scout's scores: an explicit family for n >= 16 plus a verified enumeration for the zeros gave a complete Lean proof in one round; only the statement review remains
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 11); statement drafted (entry's table + a(0..20) checked by decide +kernel via a verified enumeration); full Lean proof builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS partition-count definition and four positive zero indices. Lean built the statement and the review locked it.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
