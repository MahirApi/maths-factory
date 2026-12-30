---
id: oeis-A230032
title: Is every n with phi(sigma(n)) + sigma(phi(n)) < n divisible by 6?
kind: open
status: already-solved
priority: 8
score_obscurity: 2
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A230032
source_url: https://oeis.org/A230032
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA230032
answer:
statement: locked
statement_sha256: d2c7113beb991e21aa521d588f0ec28ed9c3ffbedfc295f012f5045350d5dbc9
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T03:56:32Z
updated: 2026-12-26
---
# Is every n with phi(sigma(n)) + sigma(phi(n)) < n divisible by 6?

## The problem in plain English

A230032: 'Numbers n such that phi(sigma(n)) + sigma(phi(n)) < n.' Comment (Farideh Firoozbakht, Oct 2013): 'Let ps(n) be number of terms of the sequence up to n, it seems that ps(n) ~ n/100000. Is it true that 6 divides each term of the sequence?' The question: does every positive integer n with phi(sigma(n)) + sigma(phi(n)) < n satisfy 6 | n? (phi = Euler's totient A000010, sigma = sum of divisors A000203.)

## Context

All 1000 terms in Donovan Johnson's b-file (up to 98489154) are divisible by 6, and M. F. Hasler's theorem in the entry describes the terms 6p with p a safe prime. The claude scout probe found the witness n = 1202761558 = 2*601380779 (p = 601380779 a safe prime, p+1 = 2^2*3*5*7*11*13*17*19*31): phi(sigma(n)) + sigma(phi(n)) = 298598400 + 902071170 = 1200669570 < n, and n == 4 (mod 6). So the answer is no.

## Provenance

- Source: OEIS A230032 https://oeis.org/A230032
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered OEIS question from 2013 (2 refs); one explicit n = 2p (p a safe prime with p+1 divisible by 2..19 and 31) answers it no

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: scout probe by claude-opus-5-5 found the witness n = 1202761558 = 2*601380779 (p safe prime, p+1 = 2^2*3*5*7*11*13*17*19*31; phi(sigma(n)) + sigma(phi(n)) = 1200669570 < n, n == 4 mod 6); drafted Statement.lean and a Lean proof of `¬ Claim` against the draft (builds; primality via Mathlib's `primality` Lucas certificates). Status `untried` -> `promising`; needs cross-family review and lock.
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS question and verified the Lean statement build. The full proof check is next.
- 2026-12-26: deep (blind) by claude-opus-5-5: disproved, status `promising` -> `disproved`. Lean-verified counterexample n=1202761558=2*601380779 (not divisible by 3): not every A230032 term is a multiple of 6
- 2026-12-30: owner: status `disproved` -> `already-solved`. Not a new result: wray-lee disproved it in Lean on 2026-11-29 (counterexample 3569485918), before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean disproof still passes check.py and stays as a second, independent one.
