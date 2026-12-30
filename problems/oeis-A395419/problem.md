---
id: oeis-A395419
title: Are the even terms of A395419 exactly twice the terms of A383268?
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A395419
source_url: https://oeis.org/A395419
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA395419
answer:
statement: locked
statement_sha256: e5f958f3322e012f87635d5f34e45a64d3e4f6a650db8a041bd996cd6a9930c2
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T22:30:52Z
updated: 2026-12-26
---
# Are the even terms of A395419 exactly twice the terms of A383268?

## The problem in plain English

A395419: 'Numbers k = x + y, such that sigma(x) + sigma(y) = 2*(x+y).' Comment: 'It appears that the even terms are twice A383268. - Michel Marcus, Apr 23 2026'. A383268 (https://oeis.org/A383268): 'Numbers k for which sigma(k - x) + sigma(k + x) = 4*k has at least one nonnegative solution.'

## Context

In A395419 the parts x, y are positive integers (example 12 = 6 + 6, so x = y is allowed). In A383268 the solution x ranges over 0 <= x <= k-1, so that k - x >= 1 (sigma(0) is undefined in the authors' programs; with Mathlib's convention sigma(0) = 0 the extra case x = k would add 2k perfect, which the data excludes: 3 is not a term). Under these readings the claim is a reparametrization: an even k' = 2m = x + y with x <= y has x = m - t, y = m + t with 0 <= t <= m-1, and sigma(x) + sigma(y) = 2k' = 4m is exactly A383268's condition. The work is a faithful statement; the proof is a few lines.

## Provenance

- Source: OEIS A395419 https://oeis.org/A395419
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference; holds for all even terms up to 8000 (1442 terms), and the substitution x = m - t, y = m + t turns one definition into the other, so a statement plus a short Lean proof settles it.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (A395419 even terms = 2*A383268 as a set equality, with data checks); full Lean proof builds with standard axioms and waits for another family's statement lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the draft to both OEIS entries and locked it after Lean built the statement and examples.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Comment proved: even terms of A395419 are exactly twice A383268 (substitution x=m-t, y=m+t); check.py PASS
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: markprizmic1-source/oeis-conjecture-proofs published a written proof on 2026-12-07, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
