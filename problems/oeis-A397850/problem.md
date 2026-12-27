---
id: oeis-A397850
title: Tilings of 4 x n by straight trominoes and Z-tetrominoes exist for n >= 11
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A397850
source_url: https://oeis.org/A397850
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA397850
answer:
statement: missing
statement_sha256:
statement_author:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-23
---
# Tilings of 4 x n by straight trominoes and Z-tetrominoes exist for n >= 11

## The problem in plain English

A397850(n) is the number of tilings of a 4 X n rectangle using straight trominoes and Z-tetrominoes (rotations and reflections allowed, so both S and Z chiralities). OEIS comment: 'It appears that a(n) > 0 for all n >= 11. (Empirical observation.)'

## Context

Data (offset 1): 0,0,3,0,0,13,0,0,73,0,8,437,2,112,... Side-by-side concatenation of tilings plus a(3) > 0 suggests an induction from n = 11, 12, 13.

## Provenance

- Source: OEIS A397850 https://oeis.org/A397850
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: setup scout: 1 reference, 2026 entry, existence claim that one construction plus induction may settle

## Status history

- 2026-12-23: added, status `untried`.
- 2026-12-23: screen (blind) by gpt-6.3-astra: already-solved, status `untried` -> `already-solved`. Math Stack Exchange 5151663 gives the proof for all widths from 11 onward by adding strips of width 3. OEIS confirms the three starting cases.
