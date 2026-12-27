---
id: oeis-A394710
title: Is 12 the only n with sum of tau over proper divisors equal to n?
kind: open
status: solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A394710
source_url: https://oeis.org/A394710
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA394710
answer:
statement: locked
statement_sha256: 4daec41e69b6c5ab2f7db48f7db33722dc1092be8e8fba75546d2b6897a42689
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:49:38Z
updated: 2026-12-27
---
# Is 12 the only n with sum of tau over proper divisors equal to n?

## The problem in plain English

A394710 lists 'Numbers k such that the sum of the number of divisors of its proper divisors including 1, each number of divisors to some power greater than zero, is equal to k itself.' Its comment: '12 seems to be the only number, for which the sum of d(divisors of n), number of divisors, is equal to the number itself.' The example makes the meaning explicit: the proper divisors of 12 are 1, 2, 3, 4, 6 and d(1)+d(2)+d(3)+d(4)+d(6) = 1+2+2+3+4 = 12. So the claim is: the only positive integer n with sum over d | n, d < n, of tau(d) equal to n is n = 12.

## Context

Expected answer: yes. F(n) = sum over d | n of tau(d) is multiplicative with F(p^e) = (e+1)(e+2)/2, so F(n)/n is the product of F(p^e)/p^e; these factors are at most 3/2 for p = 2 (e <= 2), 5/4 (e = 3), below 1 for e >= 4, at most 1 for p = 3, and at most 3/5 for p >= 5. Hence F(n) > n only for n in {2, 4, 6, 8, 12, 24}, and checking these leaves n = 12. Probe to 2*10^6 agrees.

## Provenance

- Source: OEIS A394710 https://oeis.org/A394710
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, 'seems to be' remark from May 2026 with no proof on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; a multiplicative bound reduces it to six cases, and Mathlib has the divisor-function multiplicativity the Lean proof needs.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; draft Statement.lean, and a full Lean proof of the claim builds against it (standard axioms); waits on another family's statement review
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS comment and example, built the Lean statement, and locked it for proof verification.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
