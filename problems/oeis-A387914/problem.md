---
id: oeis-A387914
title: Is a(n) = 3*C(2n+4,n+3)/(n+4) - (n+2)(n+3)/2 - 1 divisible by n+1 when n+1 >= 5 is prime?
kind: open
status: already-solved
priority: 6
score_obscurity: 2
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A387914
source_url: https://oeis.org/A387914
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA387914
answer:
statement: locked
statement_sha256: 3b6cb059cb333775826ee7b8c0001d1ec83849c6d1fe085a21dca808d3b3c81e
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T00:34:40Z
updated: 2026-12-26
---
# Is a(n) = 3*C(2n+4,n+3)/(n+4) - (n+2)(n+3)/2 - 1 divisible by n+1 when n+1 >= 5 is prime?

## The problem in plain English

A387914: 'a(n) = 3*binomial(2*n+4,n+3)/(n+4) - (n+2)*(n+3)/2 - 1.' (offset 1; F. Chapoton, Sep 12 2025). Comment: 'When n+1 >= 5 is prime, a(n) seems to be divisible by n+1.' So the conjecture is that p divides a(p-1) for every prime p >= 5.

## Context

The claude scout checked all primes p <= 4000 and found a short proof by Lucas's theorem: binomial(2p+2, p+2) == binomial(2,1)*binomial(2,2) = 2 (mod p), so 3*binomial/(p+3) == 2 and (p+1)(p+2)/2 == 1 (mod p), giving a(p-1) == 2 - 1 - 1 = 0. Mathlib has Lucas's theorem (Mathlib.Combinatorics.Choose.Lucas).

## Provenance

- Source: OEIS A387914 https://oeis.org/A387914
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unproved divisibility observation from Sep 2025 (3 refs); a three-line Lucas-theorem argument proves it; Lean needs Lucas's theorem and modular arithmetic

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: re-scored, priority 6 -> 6: Complete Lean proof (Lucas + choose_succ_right_eq) builds against the draft; only the cross-family statement lock is missing
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (a(1..7) checked by decide) and a complete Lean proof against the draft (3C/(n+4) = C(2n+4,n+3) - C(2n+4,n+4), Lucas gives 2 and 0 mod p); standard axioms; awaits cross-family lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS formula and prime range, confirmed both divisions are exact, and locked the draft after Lean built all seven examples.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Still open; check.py PASS on the locked statement: p | a(p-1) for every prime p >= 5 via Nat.choose_succ_right_eq and Lucas's theorem
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: markprizmic1-source/oeis-conjecture-proofs published a written proof on 2026-12-07, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
