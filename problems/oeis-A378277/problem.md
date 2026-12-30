---
id: oeis-A378277
title: Alternating row sums of a Fibonacci harmonic triangle
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A378277
source_url: https://oeis.org/A378277
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA378277
answer:
statement: locked
statement_sha256: bf8f7dfc48f9c7625fb32264db27c155d5ccb345bfe8ebd1f3fe63f2660c0f6a
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T22:04:10Z
updated: 2026-12-26
---
# Alternating row sums of a Fibonacci harmonic triangle

## The problem in plain English

Denominators in a harmonic triangle, based on products of Fibonacci numbers. The harmonic triangle uses the terms of this sequence as denominators, numerators = 1. Conjecture: Alt. row sums of the harmonic triangle are Fibonacci(n-2) / Fibonacci(n+1), where Fibonacci(-1) = 1.

## Context

Offset 1, 1 <= k <= n: T(n,k) = Fibonacci(k)*Fibonacci(k+2) for 1 <= k < n and T(n,n) = Fibonacci(n)*Fibonacci(n+1); the harmonic triangle has entries 1/T(n,k). The entry does not define 'alt.'; the sign that works is the standard one, Sum_{k=1..n} (-1)^(k+1) / T(n,k) (checked n <= 300). The signs (-1)^k and (-1)^(n-k) fail (for example at n = 3 and n = 4). For n = 1 the value is Fibonacci(-1)/Fibonacci(2) = 1.

## Provenance

- Source: OEIS A378277 https://oeis.org/A378277
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, no proof found; holds for n <= 300 and an induction step reduces to the Fibonacci identity F(n-1)F(n+1) - F(n-2)F(n+2) = 2(-1)^n.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: screen (blind) by claude-opus-5-5: partial, status `untried` -> `promising`. Drafted Statement.lean (alt. sign (-1)^(k+1), Fibonacci(-1)=1 via fibExt); complete Proof.lean (proof : Claim, Cassini + telescoping induction) builds; check.py awaits a non-claude lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS formula and row bounds, confirmed the first row fixes the starting sign, and built and locked the Lean statement.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. check.py PASS with the existing Cassini + telescoping proof against the locked statement; OEIS still lists it as a conjecture
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: TrureTuring proved it in Lean on 2026-09-08; Left to Solve also has a proof, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
