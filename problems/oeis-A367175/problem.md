---
id: oeis-A367175
title: Which k have sigma(k) - 2*sopf(k) dividing sigma(k)?
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 3
score_speed: 2
score_penalty: 0
source: OEIS A367175
source_url: https://oeis.org/A367175
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA367175
answer:
statement: locked
statement_sha256: 8a36b4598d640c47f5bb8287bec785038fff5afa111f298667bbe33dfd65982c
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-25
---
# Which k have sigma(k) - 2*sopf(k) dividing sigma(k)?

## The problem in plain English

A367175: 'a(n) = Sum_{d|n} (-1)^[d is prime] * d, where [] denotes the Iverson bracket.' Formula section (Peter Luschny, Nov 2023): 'Conjecture: {k: a(k) divides sigma(k)} = {1, 2, 3, 6, 14, 15, 35}.' Equivalently a(k) = sigma(k) - 2*sopf(k), where sopf(k) = A008472(k) is the sum of the distinct primes dividing k, and the claim is that a(k) | sigma(k) holds exactly for these seven k (a(2) = -1 and a(3) = -2 are negative; divisibility is in the integers).

## Context

Peter Luschny, Nov 2023, 2 references; the entry still says 'Conjecture'. Checked for k <= 10^6: exactly the seven listed k, and a(k) is never 0. Complete informal proof in the claude notes: if a(k) > 0 and sigma(k) = m*a(k) with m >= 2, then sigma(k) <= 4*sopf(k), which forces k to be a prime, 4, 2q, 3q (q prime) or 35, and each family is solved by a divisibility check; a(k) < 0 only for primes p, where (p-1) | (p+1) gives p = 2, 3.

## Provenance

- Source: OEIS A367175 https://oeis.org/A367175
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Two references, open since 2023; a short elementary argument reduces it to explicit families (prime, 4, 2q, 3q, 35); no exception for k <= 10^6

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: re-scored, priority 7 -> 8: Complete Lean proof against the draft statement builds (Proof.lean); only a cross-family review/lock is missing
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (62 data terms checked) and a complete Lean proof that builds (sigma(k)<=4*sopf(k) forces prime, 4, 2q, 3q, 35); awaits cross-family review/lock
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched OEIS A367175 and A000203, built the Lean statement and examples, and locked the draft for proof verification.
- 2026-12-25: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. Left to Solve proved the conjecture in Lean on 2026-11-28 (equivalent statement, PR 38137); our independent proof passes check.py locally
