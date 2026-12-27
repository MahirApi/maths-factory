---
id: oeis-A401850
title: Are all terms of A401850 (origin-centred equilateral triangles in Z^3) divisible by 8?
kind: open
status: solved
priority: 6
score_obscurity: 3
score_small: 1
score_speed: 2
score_penalty: 0
source: OEIS A401850
source_url: https://oeis.org/A401850
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA401850
answer:
statement: locked
statement_sha256: 0b54394a6b1f35abe9dae9e44f7f31b521b0038b22d47bb102f9de20e44bf194
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T02:10:54Z
updated: 2026-12-26
---
# Are all terms of A401850 (origin-centred equilateral triangles in Z^3) divisible by 8?

## The problem in plain English

A401850: 'Number of sets {u, v, w} of vectors in Z^3 with u + v + w = 0 and |u|^2 = |v|^2 = |w|^2 = 2*n.' (offset 1). Comment (Mahmoud Elgamal, entry created Dec 25 2026): 'Empirically, all terms are divisible by 8 (verified for n <= 250).' The entry's other two statements (a(n) > 0 iff n is in A003136; a(n) = 4*A004016(n)/3 for squarefree n) are not part of this problem.

## Context

Informal proof from the claude scout: the 8 coordinate sign changes diag(+-1, +-1, +-1) act on these sets and the action is free. A sign change g != 1 fixing a set permutes u, v, w with order <= 2. If it fixes all three, they lie in a coordinate plane (or line), but an equilateral triangle u, v with |u|^2 = |v|^2 = 2n, u.v = -n in Z^2 would make det(u, v)^2 = 3n^2 a square. If it swaps u, v and fixes w, then with I = the coordinates g negates, 3 * sum_{i not in I} u_i^2 = sum_{i in I} u_i^2, and a^2 + b^2 = 3c^2 has only the zero solution (descent mod 3), forcing u = 0. So every orbit has 8 sets. Checked by computation (no set fixed by a sign change) for n <= 1000.

## Provenance

- Source: OEIS A401850 https://oeis.org/A401850
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Empirical claim in a brand-new OEIS entry (Dec 25 2026, 0 refs), not on Left to Solve or TrureTuring; a free action of the 8 sign changes proves it, and Mathlib's orbit-stabilizer counting should carry the Lean proof

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 16); drafted Statement.lean (literal set of finsets {u,v,w}, ncard, plus finiteness) with decide +kernel checks of the first 12 terms; complete Lean proof against the draft (the 8 sign changes act freely: descent for x^2+y^2=3z^2 rules out fixed sets); standard axioms; awaits cross-family lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Confirmed the OEIS definition, offset, and divisibility claim for A401850. The Lean statement built and is locked. The existing proof awaits verification against the lock.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Still open (OEIS rev 16); check.py PASS: the 8 sign changes act freely, so 8 divides every term; results write-up added
