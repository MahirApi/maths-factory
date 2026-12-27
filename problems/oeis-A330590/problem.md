---
id: oeis-A330590
title: How many m divide x^n - x for every integer x?
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A330590
source_url: https://oeis.org/A330590
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA330590
answer:
statement: locked
statement_sha256: 7983f2a9a61eff8efd65e8bfd334154a10e6e4f93e5021b6b5c25c5a8904723c
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-26
---
# How many m divide x^n - x for every integer x?

## The problem in plain English

Triangle read by rows: T(n,k) is the number of positive integers m dividing x^n - x^k for all integers x, 0 < k < n (offset 2). Formula section: 'Conjecture: T(n,1) = 2^A067513(n-1).' Here A067513(m) is the number of divisors d of m such that d+1 is prime.

## Context

Peter Kagey, Dec 2019; the conjecture has stood unchanged since. It should follow from the classical characterization (Fermat / Korselt-type): m divides x^n - x for all integers x iff m is squarefree and (p-1) | (n-1) for every prime p | m (n >= 2). Then the valid m are the products of subsets of the primes p with (p-1) | (n-1), and these primes correspond to the divisors d = p-1 of n-1 with d+1 prime. The characterization is textbook material (used for Carmichael numbers); the count is not stated anywhere I found, so the OEIS conjecture is open but likely easy.

## Provenance

- Source: OEIS A330590 https://oeis.org/A330590
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference, open since 2019; holds for 2 <= n <= 400; a short classical argument (Fermat plus a primitive root mod p, and p^2 never divides p^n - p) proves it, and every step has Mathlib support.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (T(n,k) as Set.ncard, A067513 literal, data and example checks) and a complete Lean proof via divisors of the product of primes p with (p-1)|(n-1) (builds, standard axioms); check.py waits only for another family to lock the statement
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched both OEIS entries, built the Lean statement, and recorded its lock.
- 2026-12-26: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. Left to Solve proved it in Lean on 2026-11-28 (same statement, PR 23263), and it follows from A027760's gcd characterization; our independent proof passes check.py locally
