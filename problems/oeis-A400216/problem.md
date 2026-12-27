---
id: oeis-A400216
title: Generating functions for the vertex coordinates of a Boerdijk-Coxeter helix
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A400216 (with A400217, A400218)
source_url: https://oeis.org/A400216
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA400216
answer:
statement: locked
statement_sha256: 5ddda433a92925cd9c944945fb8d20ca123a58b1c3b9f585e9a6cd633bdde5c8
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-25
---
# Generating functions for the vertex coordinates of a Boerdijk-Coxeter helix

## The problem in plain English

A400216 (and A400217, A400218): 'Scaled x-coordinates (resp. y-, z-coordinates) of the vertices of a Boerdijk-Coxeter helix starting at a tetrahedron with vertices (-1,-1,-1), (1, -1, 1), (-1, 1, 1), and (1, 1, -1).' 'Each coordinate is scaled by a factor of k, where k = 1 if n <= 3, otherwise k = 3^(n-3).' Conjectured g.f.s: A400216: '(54*x^6 - 84*x^5 - 66*x^4 + 23*x^3 + 9*x^2 + x - 1)/((3*x - 1)^2 * (9*x^2 + 4*x + 1)) (conjectured)'; A400217: '(-54*x^6 + 84*x^5 - 90*x^4 + 15*x^3 + 3*x^2 + 3*x - 1)/((3*x - 1)^2*(9*x^2 + 4*x + 1)) (conjectured)'; A400218: '(18*x^5 + 26*x^4 - 24*x^3 - 5*x^2 + 1)/(27*x^3 + 3*x^2 - x - 1) (conjectured)'.

## Context

The entries' examples list the first vertices in the order (-1,-1,-1), (-1,1,1), (1,-1,1), (1,1,-1), (5/3,5/3,5/3), (31/9,1/9,1/9), ...; this matches the standard tetrahelix rule v(n+4) = reflection of v(n) in the plane through v(n+1), v(n+2), v(n+3) (consecutive tetrahedra share a face). 'There are 24 possible choices ... one for each symmetry of the tetrahedron'; the example order fixes the choice. All three entries are by Peter Kagey, Sep 2026. A natural single Lean claim is the conjunction of the three g.f. identities (or the equivalent linear recurrences with initial terms).

## Provenance

- Source: OEIS A400216 (with A400217, A400218) https://oeis.org/A400216
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Recent entries with no proof; the reflection rule reproduces all data, the three g.f.s hold for n < 400, and every step is one rational screw motion S(p) = Mp + t (M orthogonal, det 1), which gives a short inductive proof over Q.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: re-scored, priority 8 -> 9: Full Lean proof of all three g.f.s already builds (standard axioms); only the cross-family statement review remains
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (3 g.f.s as A*D=N in Q[[X]], with example and data checks) and a complete Lean proof via a rational screw motion (builds, standard axioms); check.py waits only for another family to lock the statement
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. The draft matches all three OEIS entries. Lean built the statement and the review lock was recorded.
- 2026-12-25: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. Left to Solve proved all three g.f.s in Lean on 2026-11-28 (centroid shortcut definition); our literal-reflection proof passes check.py locally; 9 more queued problems have Left to Solve proof files
