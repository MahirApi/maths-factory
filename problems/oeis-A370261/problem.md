---
id: oeis-A370261
title: Is sqrt((T(2n,2n+1) - 1)/((n+1)(2n)^3)) always an integer?
kind: open
status: already-solved
priority: 6
score_obscurity: 2
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A370261
source_url: https://oeis.org/A370261
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA370261
answer:
statement: locked
statement_sha256: 67c460453dae8c94c6036881ac3f9676833dc570348dda41e979e8db7eeec321
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-26
---
# Is sqrt((T(2n,2n+1) - 1)/((n+1)(2n)^3)) always an integer?

## The problem in plain English

A370261: 'a(n) = sqrt(A370259(2*n)/(n+1)) for n >= 1.' Comment (Peter Bala, Mar 2024): 'The sequence is conjectured to be integral.' Formula: 'a(n) = sqrt( (T(2*n, 2*n+1) - 1)/((n+1)*(2*n)^3) ), where T(n, x) is the n-th Chebyshev polynomial of the first kind.' A370259(n) = (T(n,n+1) - 1)/n^3, whose comment says 'a(2*n) = (n + 1) * a square'. So the claim is: for every n >= 1, (T(2n, 2n+1) - 1)/((n+1)(2n)^3) is the square of an integer.

## Context

Peter Bala, Mar 2024, 4 references. The odd-index companion A370260 was confirmed integral by Bala (Apr 2024) with an explicit sum; A370261 is still 'conjectured to be integral'. Checked for n <= 400 (exact integers). Complete informal proof in the claude notes: T(2n,x) - 1 = 2(T(n,x)^2 - 1) = 2(x^2-1)U(n-1,x)^2, so with x = 2n+1 the quotient is (U(n-1,2n+1)/n)^2, and n divides U(n-1,2n+1) because U(n-1,x) == U(n-1,1) = n modulo x - 1 = 2n.

## Provenance

- Source: OEIS A370261 https://oeis.org/A370261
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Open since 2024 (4 references); true for n <= 400; a short Chebyshev argument (T(2n)-1 = 2(x^2-1)U(n-1)^2 and U(n-1,1) = n) proves it, and Mathlib has Chebyshev T and U with the needed identities.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (real-valued, literal; 7 data checks) and a complete Lean proof via T(2n)-1 = 2(x^2-1)U(n-1)^2 and n | U(n-1,2n+1), standard axioms; waits for a statement lock by another family
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS formulas and offset, built the Lean statement, and locked it. The local proof check is next.
- 2026-12-26: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. check.py PASS, but Left to Solve proved the same claim in Lean on 2026-11-27 (PR 9728), before we added it; already-solved
