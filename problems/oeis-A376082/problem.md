---
id: oeis-A376082
title: Is the period of the Leonardo numbers mod 2k equal to the Pisano period mod k?
kind: open
status: solved
priority: 7
score_obscurity: 2
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A376082
source_url: https://oeis.org/A376082
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA376082
answer:
statement: locked
statement_sha256: 15101f22dd44e2c9389f214b02fd6e3420ee508f28b8560f4d5522ca6532e412
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T01:22:34Z
updated: 2026-12-26
---
# Is the period of the Leonardo numbers mod 2k equal to the Pisano period mod k?

## The problem in plain English

A376082: 'a(n) is the period of the Leonardo numbers (A001595) modulo n.' Formula section (Paolo Xausa, Sep 2024): 'Apparently, a(2*k) = A001175(k), for k >= 1.' A001595 (Leonardo numbers): a(0) = a(1) = 1, a(n) = a(n-1) + a(n-2) + 1. A001175: 'Pisano periods (or Pisano numbers): period of Fibonacci numbers mod n.'

## Context

Informal proof from the claude scout: L(n) = 2F(n+1) - 1 by induction, so L(i+p) == L(i) (mod 2k) for all i iff F(j+p) == F(j) (mod k) for all j >= 1, which (taking j = 1, 2 and F(p) = F(p+2) - F(p+1)) is the same as for all j >= 0. So the two sequences have the same set of periods, hence the same least period. Checked by computation for k <= 3000.

## Provenance

- Source: OEIS A376082 https://oeis.org/A376082
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unproved 'Apparently' formula in a 2024 OEIS entry (3 refs), not on Left to Solve or TrureTuring; a two-line argument (L(n) = 2F(n+1) - 1) settles it and the Lean proof only compares two sets of periods

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 12, arXiv 2612.06377 and aiXiv don't cover it); drafted Statement.lean with data checks for A001595/A376082/A001175 proved; complete Lean proof against the draft (L(n)+1 = 2F(n+1) gives equal sets of periods); standard axioms; awaits cross-family lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Compared offsets, recurrences, period definitions, the k >= 1 range and sample values with OEIS. The statement built in Lean and was locked.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Still open (OEIS rev 12); check.py PASS on the existing proof: a(2k) = A001175(k) for all k >= 1, via L(n) + 1 = 2F(n+1)
