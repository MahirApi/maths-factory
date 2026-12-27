---
id: oeis-A343752
title: A343752: a(n) = n exactly at the triangular numbers?
kind: open
status: solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A343752
source_url: https://oeis.org/A343752
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA343752
answer:
statement: locked
statement_sha256: d5e2799f9fff372b4039e3fafb8754b0b1d2a61b221cd0666c667446dc3ad24c
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:34:09Z
updated: 2026-12-27
---
# A343752: a(n) = n exactly at the triangular numbers?

## The problem in plain English

A343752 is defined by a(1) = 1; for n > 1, a(n) = n if a(n-1) is divisible by n, otherwise a(n) = a(n-1)+n. Data: 1, 3, 3, 7, 12, 6, 13, 21, 30, 10, ... Formula on the page (Remy Sigrist, May 16 2021): 'Apparently, a(n) = n iff n belongs to A000217.' (A000217: the triangular numbers k(k+1)/2.) The claim to settle: for every n >= 1, a(n) = n if and only if n is triangular.

## Context

Expected answer: true. Informal proof: if a(T) = T for T = T(k) = k(k+1)/2, then for 1 <= j <= k+1 the value a(T+j-1) is j*T + j(j-1)/2 as long as no reset happens; modulo T+j this is -j(j+1)/2, and 0 < j(j+1)/2 < T+j for j <= k, so no reset happens before n = T(k+1), where a(n-1) = k*T(k+1) is divisible by n. Induction on k. Probe: claim and the closed form hold for n <= 10^7.

## Provenance

- Source: OEIS A343752 https://oeis.org/A343752
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, an 'Apparently' formula from 2021 with no proof on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch, aiXiv or GitHub code search; a short induction settles it and the Lean proof is elementary arithmetic.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 19); statement drafted (58 + 16 data terms by decide +kernel); full Lean proof that a(n) = n exactly at triangular n builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the recurrence, offsets, claim and all 74 example values to OEIS. Lean built the statement and the review lock was recorded.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
