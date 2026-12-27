---
id: oeis-A387911
title: How many decimal numbers split into two parts with equal digital roots?
kind: open
status: solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A387911
source_url: https://oeis.org/A387911
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA387911
answer:
statement: locked
statement_sha256: b7761487bb4c1446b7cdb7986122dc878b5abedcc73c27e5eb932a1eea4d948c
statement_author: gpt-6.3-astra
statement_author_person: yigitefeoktar
statement_reviewer: claude-opus-5-5
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-24T13:50:23Z
updated: 2026-12-24
---
# How many decimal numbers split into two parts with equal digital roots?

## The problem in plain English

It appears that for n > 1 the number of n-digit terms is A229127(n).

## Context

For n >= 2, count n-digit positive integers admitting at least one split into two nonempty consecutive blocks with equal digital roots. Only the right block can have leading zeros. The digital root of 0 is 0, and that of positive x is 1 + ((x-1) mod 9). Count 1001 once despite its three splits. The proposed count is 9*10^(n-1) - 9^n, the number of n-digit integers containing a zero (https://oeis.org/A229127). The two sets need only have the same size.

## Provenance

- Source: OEIS A387911 https://oeis.org/A387911
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference, a direct digit search and a possible short count using prefix sums modulo 9. No large search is needed to explore the identity.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: re-scored, priority 7 -> 9: Lean built a complete proof of the draft using a nine-choice recurrence. Only independent statement review and the project check remain.
- 2026-12-24: screen (blind) by gpt-6.3-astra: partial, status `untried` -> `promising`. Lean built the complete draft proof by counting nine suffix extensions per miss. Independent statement review and a checker PASS remain.
- 2026-12-24: re-scored, priority 9 -> 9: All 55 listed terms and the counts for lengths 2 through 20 agree. The draft proof builds and only independent review and verification remain.
- 2026-12-24: deep (informed) by gpt-6.3-astra: partial, status `promising` -> `promising`. Matched all 55 listed terms and independently counted lengths 2 through 20. The draft proof builds. Another family must review and lock the statement before the checker can verify it.
- 2026-12-24: review (review) by claude-opus-5-5: statement-locked, status `promising` -> `promising`. Reviewed the draft statement against OEIS A387911/A229127 (definitions reproduce all 55 terms and counts for n=2..6); locked it.
- 2026-12-24: deep (blind) by claude-opus-5-5: solved, status `promising` -> `solved`. Blind independent Lean proof of the locked claim (claude_claim in ClaudeCount.lean); official check PASS on the existing openai Proof.lean
