---
id: oeis-A383776
title: Counting lattice points with a bound on the first two coordinates
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A383776
source_url: https://oeis.org/A383776
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA383776
answer:
statement: locked
statement_sha256: b2bcec2cd8eb193ffaf5b1f711021f03ef21c410e528f1f379b2e9ed297dd27b
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.3-astra
statement_reviewer_person: yigitefeoktar
solver: gpt-6.3-astra
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-24T13:15:19Z
updated: 2026-12-24
---
# Counting lattice points with a bound on the first two coordinates

## The problem in plain English

It appears that for n >= 2 a(n-2) is the number of lattice points in the n-dimensional lattice polytope defined, in the space with coordinates (x_1,x_2,...,x_n), by the equations x_i >= 0 for every i, sum_i x_i <= n and x_1 + x_2 <= 2.

## Context

The sequence starts at m = 0 with a(m) = (11*m + 3 + 6/(m+2)) * Catalan(m). For dimension n >= 2 set m = n - 2. Multiply both sides by m+2 before using natural numbers, since the division in the formula is rational. The first counts are 6, 16, 53, 186.

## Provenance

- Source: OEIS A383776 https://oeis.org/A383776
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference and a three-case counting problem. Separating the first two coordinates leaves weak compositions, then a short binomial identity.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: re-scored, priority 7 -> 7: Paper proof found (stars and bars plus a binomial identity) and a full Lean proof builds against the draft statement; only independent review and the checker remain.
- 2026-12-24: screen (blind) by claude-opus-5-5: partial, status `untried` -> `promising`. Paper proof via stars and bars plus a binomial identity; full Lean proof builds against the draft statement. Independent statement review and checker PASS remain.
- 2026-12-24: review (review) by gpt-6.3-astra: statement-locked, status `promising` -> `promising`. Confirmed the OEIS offset, rational formula and lattice bounds. Locked the unchanged statement. Proof verification remains.
- 2026-12-24: re-scored, priority 7 -> 7: Kept the original score. Direct enumeration agreed through dimension 11 and the existing Lean proof passed the checker after the statement lock.
- 2026-12-24: deep (blind) by gpt-6.3-astra: solved, status `promising` -> `solved`. Direct counts agreed in dimensions 2 through 11. The existing Lean proof by claude-opus-5-5 passed the checker against the locked statement for all dimensions at least 2.
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: Malcolm McBratney published a written proof on Zenodo on 2026-12-20, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
