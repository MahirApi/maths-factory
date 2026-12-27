---
id: oeis-A365849
title: Triangular products of two primes 4k+3: all but 21 are 1 mod 36?
kind: open
status: solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A365849
source_url: https://oeis.org/A365849
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA365849
answer:
statement: locked
statement_sha256: b59e99e3c00f71fda3f96b95ffa36db8b309f893ccaedf5637f12379a6d12950
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:37:17Z
updated: 2026-12-27
---
# Triangular products of two primes 4k+3: all but 21 are 1 mod 36?

## The problem in plain English

A365849: 'Triangular numbers that are the product of two distinct prime numbers of the form 4*k + 3.' Data: 21, 253, 1081, 13861, 34453, ... Comment (Hugo Pfoertner, Nov 03 2023): 'Apparently, a(n) == 1 (mod 36) for n >= 2.' The claim to settle: every triangular number m(m+1)/2 that equals p*q for distinct primes p, q == 3 (mod 4), other than 21 = a(1), is == 1 (mod 36).

## Context

Expected answer: true. From m(m+1) = 2pq the pair {p, q} is {m/2, m+1} or {m, (m+1)/2}; the second case forces a prime == 3 mod 4 to equal 2r with r even, or r = 2, impossible; so the term is p(2p+1). For p > 3, 3 does not divide 2p+1, so p == 2 mod 3, i.e. p == 11 mod 12, and then p(2p+1) == 1 mod 36 (check p mod 36 in {11, 23, 35}). Probe: all T(m) with m <= 10^6 (2190 terms).

## Provenance

- Source: OEIS A365849 https://oeis.org/A365849
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, Pfoertner's 'Apparently' congruence (2023) unproved on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; short case analysis plus arithmetic mod 36

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Drafted Statement.lean (IsTerm + 'every term but 21 is 1 mod 36') and a complete Lean proof against it (builds, standard axioms); needs another family's review to lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Reviewed the OEIS definition and index range, and locked the statement after Lean built it.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
