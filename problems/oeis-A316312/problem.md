---
id: oeis-A316312
title: If k is in A316312 (k divides the digit sum of 1..k-1), is 100k in A316312?
kind: open
status: solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A316312
source_url: https://oeis.org/A316312
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA316312
answer:
statement: locked
statement_sha256: 40597756f8b367dd91c77058a0cb89facbccc859f92be153e8b0cc0f0499a309
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T05:30:37Z
updated: 2026-12-26
---
# If k is in A316312 (k divides the digit sum of 1..k-1), is 100k in A316312?

## The problem in plain English

A316312: 'Numbers k such that the sum of the digits of the numbers 1, 2, 3, ... up to (k - 1) is divisible by k.' Comment: 'Is it true that if k is a term then 100 * k is a term?' The question: for every positive integer k, if k divides the sum of the decimal digit sums of 1, ..., k-1, does 100k divide the sum of the decimal digit sums of 1, ..., 100k-1?

## Context

Claude scout probe: yes. With S(k) = sum of digit sums of 0..k-1, S(100k) = 100 S(k) + 900 k, because the numbers below 100k are 100q + r (q < k, r < 100) with digit sum ds(q) + ds(r), and S(100) = 900. So 100k | S(100k) iff k | S(k): k is a term iff 100k is. Checked for k <= 20000.

## Provenance

- Source: OEIS A316312 https://oeis.org/A316312
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered OEIS question from 2018 (1 ref); a two-line digit-sum identity answers it yes

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Drafted statement; Lean proof of 'k term iff 100k term' builds (T(100k)=100T(k)+900k), awaiting statement review
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Lean built the statement and examples. Locked the draft after checking it against OEIS A316312.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Lean-verified: k is a term of A316312 iff 100k is (S(100k)=100S(k)+900k); answers the OEIS comment yes
