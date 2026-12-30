---
id: oeis-A378145
title: Two Catalan identities for the Riordan triangle (1 + x*C(x), x*C(x))
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A378145
source_url: https://oeis.org/A378145
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA378145
answer:
statement: locked
statement_sha256: 151acbf99c878884e7a801df12f7c351fe49951e4bd2f772d5abea6bf6a5759c
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T21:45:40Z
updated: 2026-12-26
---
# Two Catalan identities for the Riordan triangle (1 + x*C(x), x*C(x))

## The problem in plain English

Riordan triangle (1 + x * C(x), x * C(x)), where C(x) is g.f. of A000108. Conjecture: Sum_{i=0..n-k} binomial(i+m-1, i) * T(n, i+k) = T(n+m, m+k) for m > 0. Conjecture: Sum_{k=0..n} (1 + floor(k/2)) * T(n, k) = A000108(n+1).

## Context

Offset 0, 0 <= k <= n: T(n,k) = [x^n] (1 + x*C(x)) * (x*C(x))^k, with C(x) = Sum_j Catalan(j) x^j. Rows begin 1; 1,1; 1,2,1; 2,4,3,1; 5,10,8,4,1. The entry also gives T(n,k) = binomial(2n-k,n)*(n*(3k+1) - 2k(k+1))/((2n-k)(2n-k-1)) for 0 <= k < n and T(n,n) = 1, and the bivariate g.f. (1 + x*C(x))/(1 - y*x*C(x)). The first conjecture is for all n >= 0, 0 <= k <= n and m >= 1. A faithful statement defines T from the Riordan (power series) definition, or from the explicit formula with example checks against the data.

## Provenance

- Source: OEIS A378145 https://oeis.org/A378145
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, no proof found; both identities hold for n + m <= 120 and each has a two-line generating-function argument, so the work is the Lean power-series bookkeeping.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: re-scored, priority 7 -> 8: Full Lean proof of both conjectures builds against the draft statement; only review, lock and check.py remain
- 2026-12-24: screen (blind) by claude-opus-5-5: partial, status `untried` -> `promising`. Drafted Statement.lean; full Lean proof of both conjectures builds against the draft (check.py awaits review/lock)
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Compared both identities with OEIS and locked the draft after its Lean build passed.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. check.py PASS: both A378145 conjectures (binomial-weighted column sums; Catalan(n+1) row sums) verified in Lean
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: Left to Solve had a Lean proof by 2026-12-19, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
