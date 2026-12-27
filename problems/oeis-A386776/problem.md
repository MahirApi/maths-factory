---
id: oeis-A386776
title: Is there a composite n with exactly two divisors d satisfying d^d == d^n (mod n)?
kind: open
status: solved
priority: 8
score_obscurity: 2
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A386776
source_url: https://oeis.org/A386776
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA386776
answer:
statement: locked
statement_sha256: e1c795750685f3a3a5e8305018d8f843f7d7e8408f37d377d6769a8649437395
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T22:14:20Z
updated: 2026-12-26
---
# Is there a composite n with exactly two divisors d satisfying d^d == d^n (mod n)?

## The problem in plain English

A386776: 'Number of divisors d of n such that d^d == d^n (mod n).' Comment: 'a(n) >= 2 for n > 1, as d = 1 and d = n always work.  a(n) = 2 if n is prime.  Are there any composite n with a(n) = 2? - Robert Israel, Mar 12 2026'. So the question is whether some composite n has no divisor d other than 1 and n with d^d == d^n (mod n).

## Context

Juri-Stepan Gerasimov, Sep 2025, 3 references; the question is unanswered on the page (last edited Mar 2026). Probe (experiments/oeis-A386776/claude/probe.py): for 2 <= n <= 10^5, a(n) = 2 exactly at the primes, and for composite n every d = n/q (q a prime factor) works. Informal proof that the answer is no: let n be composite, q a prime factor, d = n/q, so 1 < d < n. If q | d then n = q*d divides d^2, which divides d^d and d^n. Otherwise gcd(q, d) = 1, Fermat gives q | d^(d(q-1)) - 1 = d^(n-d) - 1, and d | d^d, so n = q*d divides d^d*(d^(n-d) - 1) = d^n - d^d. Hence a(n) >= 3 for every composite n.

## Provenance

- Source: OEIS A386776 https://oeis.org/A386776
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Open question from an OEIS comment (Mar 2026) with a three-line answer (d = n/q always works); probe confirms n <= 10^5; Lean needs only Fermat and divisibility

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: re-scored, priority 7 -> 8: Settled by one explicit divisor (d = n/minFac n) and a short Fermat + CRT argument; complete Lean proof against the draft builds in about 15 s
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (all 86 data terms checked) and a complete Lean proof against the draft (no composite n has a(n)=2, via d = n/minFac n); needs cross-family review and lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definition, composite range, and all 86 displayed terms. The statement built in Lean and was locked.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Still open on OEIS; locked statement + existing proof pass check.py: no composite n has a(n)=2 (d = n/minFac n always works)
