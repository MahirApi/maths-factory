---
id: oeis-A362334
title: Is phi(2n) + phi(2n+2) never larger than phi(2n-1) + phi(2n+1)? (A362334)
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A362334
source_url: https://oeis.org/A362334
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA362334
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-26
---
# Is phi(2n) + phi(2n+2) never larger than phi(2n-1) + phi(2n+1)? (A362334)

## The problem in plain English

A362334: 'a(n) = A000010(n) + A000010(n+2), where A000010 is the Euler phi-function.' Data: 3, 3, 6, 4, 10, 6, 12, 8, 16, 8, 22, ... (offset 1). Comment (Alexandre Herrera, Apr 2023): 'Conjecture: a(2*n) <= a(2*n-1) and a(2*n) < a(2*n+1).' Claim: for every n >= 1, phi(2n) + phi(2n+2) <= phi(2n-1) + phi(2n+1) and phi(2n) + phi(2n+2) < phi(2n+1) + phi(2n+3).

## Context

Holds for n < 1.5*10^7 (sieve), but false in general: the claude probe constructs, by the Chinese remainder theorem, N = 26619416115831391421890939462887402456740574508 (47 digits) with 2N-1 divisible by 15 primes from 5..113 and 2N+1 by 3 and 13 more primes up to 109, while N and N+1 have no prime factor below 113 other than 937 | N. Exact integer bounds (trial division to 10^4, phi of the smooth part, phi(c) >= c*(1-1/10001)^(t-1) for a cofactor c < 10001^t with no prime factor <= 10^4) give a(2N) >= 0.9984*2N > 0.9569*2N >= a(2N-1). A Lean disproof needs only phi bounds from Nat.totient_eq_mul_prod_factors (upper bound from known prime factors, lower bound from 'no prime factor <= 10^4' via gcd with 10^4!), all on explicit 47-digit numbers.

## Provenance

- Source: OEIS A362334 https://oeis.org/A362334
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references; the probe found an explicit 47-digit counterexample with a rigorous integer-arithmetic check, so a Lean disproof is a bounded amount of work.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: re-scored, priority 8 -> 9: explicit 47-digit counterexample with a complete Lean disproof (ClaudeDisproof.lean builds); only the draft statement's review and lock remain
- 2026-12-26: scout by claude-opus-5-5: status `untried` -> `already-solved`. Disproved on Left to Solve before this scout added it: PR #68161 (merged 2026-11-29, witness n = 95115423529155146975568222527593), review https://github.com/lefttosolve2/open-math-agents/issues/184757. Our own Lean disproof (different, CRT-built witness) is in MathsFactory/OeisA362334/ClaudeDisproof.lean; the draft statement does not need a review.
