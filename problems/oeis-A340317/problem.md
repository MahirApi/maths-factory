---
id: oeis-A340317
title: Is the primorial of n divisible by n exactly when n is squarefree (A340317)?
kind: open
status: solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A340317
source_url: https://oeis.org/A340317
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA340317
answer:
statement: locked
statement_sha256: 68b3478ac5f38c7c36eb3ac9c8f0bd31c04518df110e6d934e305e81f72ec167
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T04:33:15Z
updated: 2026-12-26
---
# Is the primorial of n divisible by n exactly when n is squarefree (A340317)?

## The problem in plain English

A340317: '(Product of primes <= n) read modulo n.' Comment: 'It looks like the n's, where a(n) is nonzero, are in A013929 and the n's, where a(n) = 0, are squarefree numbers (A005117).' The claim: for every positive integer n, a(n) = 0 if and only if n is squarefree (A013929 = numbers that are not squarefree).

## Context

Claude scout probe: true. A squarefree n is the product of its prime factors, all <= n, so it divides the primorial; a divisor of the primorial (a product of distinct primes) is squarefree. Checked for n <= 5000.

## Provenance

- Source: OEIS A340317 https://oeis.org/A340317
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: OEIS 'It looks like' claim from 2021 (0 refs), no Left to Solve page; immediate from squarefree factorization, Mathlib has primorial and Squarefree

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 24); drafted Statement.lean (a n = primorial n % n, both halves of the comment literally, first 25 terms checked by decide); complete Lean proof against the draft (primorial squarefree + Squarefree.dvd_primorial); awaits cross-family lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS A340317 formula, starting index, and squarefree comment. Lean built the statement and examples, and the statement was locked.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Freshness ok (OEIS rev 24 still 'It looks like'); locked statement unchanged, so the screen-session proof applies; check.py PASS: a(n)=n# mod n is 0 iff n squarefree
