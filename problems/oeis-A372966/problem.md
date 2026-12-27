---
id: oeis-A372966
title: sigma_8(n^2)/sigma_4(n^2) is 1 mod 240
kind: open
status: solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A372966
source_url: https://oeis.org/A372966
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA372966
answer:
statement: locked
statement_sha256: d476b78038fda6ebb1671b2ab7af7f07d772032103972af84a6ec2cfefffd37f
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:39:46Z
updated: 2026-12-27
---
# sigma_8(n^2)/sigma_4(n^2) is 1 mod 240

## The problem in plain English

A372966: 'a(n) = sigma_8(n^2)/sigma_4(n^2).' Offset 1; data 1, 241, 6481, 61681, 390001, ... Comment (Hugo Pfoertner, May 20 2024): 'Apparently, a(n) == 1 (mod 240).' Formula on the page (Amiram Eldar, same day): multiplicative with a(p^e) = (p^(8e+4)+1)/(p^4+1). The claim: for every n >= 1, sigma_4(n^2) divides sigma_8(n^2) and the quotient is congruent to 1 mod 240.

## Context

Expected answer: yes. With x = p^4, a(p^e) = 1 - x + x^2 - ... + x^(2e), and x^2 == x (mod 240) for every prime p (240 = 16*3*5 divides p^4(p^4 - 1): for p >= 7 because lambda(240) = 4, and directly for p = 2, 3, 5), so a(p^e) == 1 - x + x - ... + x = 1. Multiplicativity finishes. Alternatively a(n) = sum over d | n of d^4 J_4(d) (Manyama, on the page) and every term with d > 1 is divisible by 240. Probe: n <= 3000.

## Provenance

- Source: OEIS A372966 https://oeis.org/A372966
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, 'Apparently' since 2024 with no proof on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; a one-line congruence on prime powers plus multiplicativity proves it; the Lean work is the sigma bookkeeping (Mathlib has sigma and its multiplicativity).

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 25); statement drafted (all 24 data terms by decide +kernel); full Lean proof builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. The draft matches the OEIS quotient, offset, congruence, and all 24 displayed terms. Lean built the statement and the lock was recorded.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
