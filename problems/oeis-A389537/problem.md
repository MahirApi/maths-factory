---
id: oeis-A389537
title: G.f. A(A(x)-x) = A(x)^2: coefficients mod 4
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A389537
source_url: https://oeis.org/A389537
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA389537
answer:
statement: missing
statement_sha256:
statement_author:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-24
---
# G.f. A(A(x)-x) = A(x)^2: coefficients mod 4

## The problem in plain English

A389537: the g.f. A(x) satisfies A(A(x) - x) = A(x)^2 (see the entry for initial terms and offset). OEIS conjecture: 'for n > 2, a(n) == 2 (mod 4) when n = 3*2^k for k >= 0 otherwise a(n) is divisible by 4.'

## Context

(none)

## Provenance

- Source: OEIS A389537 https://oeis.org/A389537
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: setup scout: 1 reference, 2025 entry, congruence pattern of a functional-equation series

## Status history

- 2026-12-23: added, status `untried`.
- 2026-12-24: screen (blind) by gpt-6.3-astra: already-solved, status `untried` -> `already-solved`. TrureTuring already proved the exact A389537 mod 4 conjecture in Lean. Checked the normalization, uniqueness and both residue cases against OEIS.
