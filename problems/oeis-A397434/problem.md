---
id: oeis-A397434
title: ANF monomial counts of majority functions: a(n) = a(n+1) iff n = 2 mod 4
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A397434
source_url: https://oeis.org/A397434
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA397434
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
# ANF monomial counts of majority functions: a(n) = a(n+1) iff n = 2 mod 4

## The problem in plain English

a(n) is the number of monomials in the algebraic normal form (Zhegalkin polynomial over GF(2)) of the Boolean function that is 1 iff at least ceiling(n/2) of its n variables are 1. OEIS conjecture: 'a(n) = a(n+1) if and only if n == 2 (mod 4). Verified for n <= 998.'

## Context

Comments already prove a(2^k+1) = 2^(2^k) - 1 via Lucas's theorem, so a Lucas-theorem description of the ANF coefficients is available.

## Provenance

- Source: OEIS A397434 https://oeis.org/A397434
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: setup scout: 1 reference, Aug 2026 entry, binomial-parity structure suggests a clean proof

## Status history

- 2026-12-23: added, status `untried`.
- 2026-12-24: screen (blind) by gpt-6.3-astra: already-solved, status `untried` -> `already-solved`. Existing Lean proof covers all positive indices. Matched the published coefficient formula to the OEIS program.
