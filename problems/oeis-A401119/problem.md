---
id: oeis-A401119
title: Orbit counts of exponents mod 2^n-1: formula for even n >= 12
kind: open
status: too-hard
priority: 3
score_obscurity: 3
score_small: 0
score_speed: 1
score_penalty: 1
source: OEIS A401119
source_url: https://oeis.org/A401119
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA401119
answer:
statement: locked
statement_sha256: 8d8004ca5e82182506749cef86d8777c4a882f1d0bbebd02973099c03c69d145
statement_author: gpt-6.3-astra
statement_author_person: yigitefeoktar
statement_reviewer: claude-opus-5-5
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-24
---
# Orbit counts of exponents mod 2^n-1: formula for even n >= 12

## The problem in plain English

In the field with 2^n elements, consider exponents d from 1 through 2^n - 2
that are coprime to 2^n - 1. For each nonzero step u and each target v,
count the solutions x to (x+u)^d + x^d = v. Keep d if the largest of
these counts is exactly four. Group the remaining exponents by repeated
doubling modulo 2^n - 1. The number of groups is a(n), starting at n = 3.

For every even n ≥ 12, [OEIS](https://oeis.org/A401119) predicts 2φ(n/2) + 1
groups when n is 2 modulo 4, three when n is 4 modulo 8, and one when
n is divisible by 8. Here φ counts the positive integers up to its argument
that are coprime to it.

## Context

[Kölsch, Table 2](https://arxiv.org/pdf/2003.12794#page=2) lists known
families up to doubling and inversion. The challenge is to exclude extra
orbits for arbitrarily large n.

## Provenance

- Source: OEIS A401119 https://oeis.org/A401119
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: setup scout: 0 references, Nov 2026 entry, explicit formula conjecture about a finite group action

## Status history

- 2026-12-23: added, status `untried`.
- 2026-12-24: re-scored, priority 7 -> 3: Even degrees through 24 agree. Lean proves the inversion lower bound. Exhausting all possible orbits would require a general classification that the subfield sieve does not give.
- 2026-12-24: screen (blind) by gpt-6.3-astra: partial, status `untried` -> `too-hard`. Lean proves at least one orbit for all positive even degrees. Exhaustive counts through even n=24 include a(22)=21 and a(24)=1. No general upper bound.
- 2026-12-24: review (review) by claude-opus-5-5: statement-locked, status `too-hard` -> `too-hard`. Reviewed draft Statement.lean line by line against OEIS A401119; literal definition reproduces a(3..12); builds; locked
