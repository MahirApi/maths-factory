---
id: oeis-A329885
title: A329885: does max exponent mod lambda(n) differ from max exponent only at nine n?
kind: open
status: solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A329885
source_url: https://oeis.org/A329885
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA329885
answer:
statement: locked
statement_sha256: f839e0811a18f02db0fd049e0354e7abeef63d618df5098ac71cb0eb3ff8a245
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:28:15Z
updated: 2026-12-27
---
# A329885: does max exponent mod lambda(n) differ from max exponent only at nine n?

## The problem in plain English

A329885: 'a(n) = A051903(n) mod A002322(n), where A051903 gives the maximal prime exponent of n, and A002322 is Carmichael's lambda (also known as psi).' Offset 1. Comment (Antti Karttunen, Dec 2019): 'This differs from A051903 at n = 2, 4, 8, 12, 16, 24, 48, 80, 240. Are there any other such n? (None other found <= 201326592.)' The claim to settle: for n >= 1, A051903(n) mod lambda(n) differs from A051903(n) if and only if n is one of 2, 4, 8, 12, 16, 24, 48, 80, 240 (so the answer is no).

## Context

Expected answer: no other n. They differ iff E >= lambda(n), E = A051903(n). If E is attained at an odd prime p, lambda(p^E) = p^(E-1)(p-1) > E divides lambda(n), impossible; so E is attained only at 2, and lambda(2^E) <= E forces E <= 4. Every odd prime power q^f || n has lambda(q^f) | lambda(n) <= 4, so q^f is 3 or 5. That leaves n = 2^E * m with m | 15, and checking lambda(n) <= E gives exactly the nine values. Mathlib has ArithmeticFunction.carmichael with the prime-power formulas. Probe: n <= 3*10^6.

## Provenance

- Source: OEIS A329885 https://oeis.org/A329885
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, author's open question (Karttunen, 2019) with no answer on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch, aiXiv or in GitHub proof repos; a short case analysis settles it and Mathlib already has the Carmichael function.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 13); statement drafted (A051903 data checked by simp, Mathlib carmichael); full Lean proof that only the nine listed n differ builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definitions, offset and nine exceptions. The Lean statement built and was locked.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
