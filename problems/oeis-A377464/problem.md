---
id: oeis-A377464
title: Parity of intersecting subset pairs at selected binary indices
kind: open
status: solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A377464
source_url: https://oeis.org/A377464
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA377464
answer:
statement: locked
statement_sha256: db84c9f5380a2dbb992b918bf7eb1457aa0b9f4f9495820a5a15043ee5b54f76
statement_author: gpt-6.3-astra
statement_author_person: yigitefeoktar
statement_reviewer: claude-opus-5-5
statement_reviewer_person: yigitefeoktar
solver: gpt-6.3-astra
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-24T11:57:17Z
updated: 2026-12-24
---
# Parity of intersecting subset pairs at selected binary indices

## The problem in plain English

Empirically, a(A075930(n)) == 1 (mod 2).

## Context

For m >= 0, a(m) counts unordered pairs of subsets of {1,...,m} with nonempty intersection and different cardinalities. The entry gives an equivalent binomial sum. The input n to https://oeis.org/A075930 starts at 0. Its values are the positive m with an odd number of binary ones, at least three, beginning 7, 11, 13, 14, 19. The question asks for odd counts at every such m. No converse is required.

## Provenance

- Source: OEIS A377464 https://oeis.org/A377464
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference, with an explicit double sum and a parity test. Grouping subsets by size difference gives a quick probe, and bit positions suggest a direct proof modulo two.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: re-scored, priority 7 -> 9: The full proof builds in Lean using binary recurrences. Independent statement review and a checker run remain.
- 2026-12-24: screen (blind) by gpt-6.3-astra: partial, status `untried` -> `promising`. The full parity proof builds in Lean against the draft. Independent statement review and checker PASS remain.
- 2026-12-24: review (review) by claude-opus-5-5: statement-locked, status `promising` -> `promising`. Reviewed openai's draft against OEIS A377464/A075930: sum domain, offsets, subtraction and index range all match (b-file checked to 20030); locked.
- 2026-12-24: re-scored, priority 9 -> 9: The existing binary induction passed the checker on the independently locked statement in one round.
- 2026-12-24: deep (informed) by gpt-6.3-astra: solved, status `promising` -> `solved`. Lean verified the existing binary induction against the independently locked statement. The subset count is odd at every A075930 index.
