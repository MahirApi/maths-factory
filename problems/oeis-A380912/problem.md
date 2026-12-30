---
id: oeis-A380912
title: Is the Two-Catalan triangle A380912 made of the even rows of A089942?
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 1
source: OEIS A380912
source_url: https://oeis.org/A380912
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA380912
answer:
statement: locked
statement_sha256: aa7f3d6bfc6776347502900bf65bedf621caaf7b6cda7e47615de6f64e4d5eb2
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T02:26:11Z
updated: 2026-12-26
---
# Is the Two-Catalan triangle A380912 made of the even rows of A089942?

## The problem in plain English

A380912: 'Two-Catalan Triangle read by rows, for n>=0 and k>=0.' Formula: 'T(n,k) = A027907(2*n,k) - A027907(2*n,k+1).' The PARI program reads T(n, k) = t(2*n, 2*n+k) - t(2*n, 2*n+k+1), t(n, k) = polcoef((1 + x + x^2)^n, k), for 0 <= k <= 2n. Comment (Michel Marcus, Feb 2025): 'It appears that this triangle is made of the even rows of A089942.' A089942 (Deleham's comment): 'Triangle T(n,k), 0 <= k <= n, defined by: T(0,0)=1, T(n,k)=0 if k < 0 or if k > n, T(n,0) = T(n-1,1), T(n,k) = T(n-1,k-1) + T(n-1,k) + T(n-1,k+1) for k >= 1.' So the claim is A089942(2n, k) = t(2n, 2n+k) - t(2n, 2n+k+1) for 0 <= k <= 2n.

## Context

Informal proof from the claude scout: by induction on n, A089942(n,k) = t(n,n+k) - t(n,n+k+1) for 0 <= k <= n. The step for k >= 1 is the trinomial recurrence t(n+1,j) = t(n,j-2) + t(n,j-1) + t(n,j); for k = 0 it also uses the symmetry t(n,n-1) = t(n,n+1). Even rows give the claim. Checked by computation for n <= 400. Penalty 1: the identity follows from the column e.g.f. exp(x)*(I_k(2x) - I_{k+1}(2x)) already in A089942.

## Provenance

- Source: OEIS A380912 https://oeis.org/A380912
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unproved 'It appears' comment in a 2025 OEIS entry (0 refs), not on Left to Solve or TrureTuring; a short induction on the trinomial recurrence proves it and Lean's Polynomial.coeff handles the trinomial coefficients

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Statement drafted (PARI def of A380912, Deleham recurrence for A089942); full Lean proof against the draft builds; helper proves recurrence = name definition; needs non-claude review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Reviewed row bounds, coefficient indexing, and recurrence against OEIS and locked the statement.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Still open (OEIS rev 7); check.py PASS on the existing proof against the locked statement: A380912 is the even rows of A089942
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: markprizmic1-source/oeis-conjecture-proofs published a written proof on 2026-12-07, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
