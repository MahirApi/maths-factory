---
id: oeis-A395426
title: Counting rectangular Braille patterns up to translation
kind: open
status: solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A395426
source_url: https://oeis.org/A395426
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA395426
answer:
statement: locked
statement_sha256: a3991d8fc67288c68833c0d3bd443bdbe58c6694a9f22e52f676b653745e34f4
statement_author: gpt-6.3-astra
statement_author_person: yigitefeoktar
statement_reviewer: claude-opus-5-5
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-24T21:23:16Z
updated: 2026-12-25
---
# Counting rectangular Braille patterns up to translation

## The problem in plain English

It appears that T(n,k) = 2^(n*k) - 2^(n*(k-1)) - 2^((n-1)*k) + 2^((n-1)*(k-1)) + 1.

## Context

For integers n >= k >= 1, T(n,k) counts subsets of an n by k dot grid up to a common translation of all dots. Count the empty pattern once. There is no wraparound. Rotations and reflections are not extra identifications. The first rows are [2], [3, 11], [5, 45, 401]. Use integer arithmetic for the displayed expression, or move both negative terms to the left.

## Provenance

- Source: OEIS A395426 https://oeis.org/A395426
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: The entry has zero references. A unique representative of each nonempty class should reduce the formula to counting subsets that touch two edges.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: review (review) by claude-opus-5-5: statement-locked, status `untried` -> `untried`. Reviewed and locked gpt-6.3-astra's Statement.lean for A395426 (translation classes of n x k Braille patterns); Python model of the definition matches OEIS terms
- 2026-12-25: screen (blind) by claude-opus-5-5: solved, status `untried` -> `solved`. Proved the conjectured formula in Lean: unique representative touching row 0 and column 0 per class, then inclusion-exclusion; check.py PASS
