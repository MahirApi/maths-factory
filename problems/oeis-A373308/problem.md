---
id: oeis-A373308
title: Cube of the signed Thue-Morse series (A373308) modulo 3
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A373308
source_url: https://oeis.org/A373308
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA373308
answer:
statement: missing
statement_sha256:
statement_author:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-26
---
# Cube of the signed Thue-Morse series (A373308) modulo 3

## The problem in plain English

A373308: 'Expansion of Product_{n>=0} (1 - x^(2^n))^3.' Data: 1, -3, 0, 8, -9, 3, 8, -24, 15, 19, -24, 0, 17, -27, 0, 64, ... (offset 0). Comments (Paul D. Hanna, Jun 2024): 'Conjecture: a(3*n) == A001285(n) (mod 3) for n >= 0, where A001285 is the Thue-Morse sequence: [1, 2, 2, 1, 2, 1, 1, 2, ...].' and 'Conjecture: a(3*n+1) and a(3*n+2) are divisible by 3 for n >= 0.' Claim (these two conjectures together): for every n >= 0, a(3n) == A001285(n) (mod 3), 3 | a(3n+1) and 3 | a(3n+2). A001285(n) = 1 + (number of 1's in the binary expansion of n mod 2).

## Context

Mod 3, (1-y)^3 = 1 - y^3, so the product is congruent to Product (1 - x^(3*2^k)) = TM(x^3), where TM(x) = Product (1 - x^(2^k)) = Sum (-1)^(binary weight of n) x^n; and -1 == 2 (mod 3) matches A001285. Complete informal proof in the claude notes; checked for n < 2*10^6 (with the product recomputed directly for n < 2000). The entry's third conjecture (a(n) = 0 iff n = 3*A000695(k) - 1, k >= 1) also holds for n < 2*10^6 but needs a real argument; it is recorded in the notes as a follow-up, not part of this claim.

## Provenance

- Source: OEIS A373308 https://oeis.org/A373308
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, two 2024 conjectures that follow from the Frobenius identity (1-y)^3 = 1-y^3 mod 3; Lean needs a finite-product encoding and the Thue-Morse expansion of prod (1 - x^(2^k)).

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: already-solved, status `untried` -> `already-solved`. Already proved in Lean on Left to Solve (lefttosolve2/open-math-agents proofs/oeis-a373308.lean, 2026-11-27, all 3 conjectures); recompiled locally (one induction-case rename); also TrureTuring proof of conj 2
