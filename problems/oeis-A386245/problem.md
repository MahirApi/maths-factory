---
id: oeis-A386245
title: Are A386245 (k - sopfr(k) square) and A386246 (k + sopfr(k) square) disjoint?
kind: open
status: disproved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A386245 (and A386246)
source_url: https://oeis.org/A386245
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA386245
answer:
statement: locked
statement_sha256: d7e0b19df0523afe4306890666727bf4b29c400d6f797d5beff06a513c856f88
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T07:23:28Z
updated: 2026-12-26
---
# Are A386245 (k - sopfr(k) square) and A386246 (k + sopfr(k) square) disjoint?

## The problem in plain English

A386245: 'Composite numbers k such that A075255(k) is a square.' (A075255(n) = n - sopfr(n), sopfr = sum of prime factors with repetition.) A386246: 'Composite numbers k such that A075254(k) is a square.' (A075254(n) = n + sopfr(n).) Both entries (Will Gosnell and Robert Israel, Jul 2025) ask: 'Is this sequence disjoint from A386246?' / 'Is this sequence disjoint from A386245?' The question: is there a composite k such that both k - sopfr(k) and k + sopfr(k) are perfect squares?

## Context

No composite k <= 10^7 is in both (claude probe). A common term needs sopfr(k) >= sqrt(2k), so k has a large prime factor; k = p*q with two primes is impossible. For k = p*m (p prime not dividing m) the conditions become a Pell-type equation X^2 - (m^2-1)Y^2 = 2m*sopfr(m)*(m-1) with unit (m, 1); searching m <= 30000 found k = 231868617012300315928939920850 = 2*5^2*173*p, p = 26805620463849747506235829 prime (p - 1 = 2^2*3*29*73*79*197*8167*17299*479895733): k - sopfr(k) = 481499544539594^2 and k + sopfr(k) = 481555212444808^2. So the answer is no: the sequences are not disjoint.

## Provenance

- Source: OEIS A386245 (and A386246) https://oeis.org/A386245
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered OEIS question (2025, 0 refs) in two entries; one explicit 30-digit composite with a 26-digit prime factor (Lucas certificate available) answers it no

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: scout probe by claude-opus-5-5 found k = 231868617012300315928939920850 = 2*5^2*173*p (p = 26805620463849747506235829 prime), with k - sopfr(k) = 481499544539594^2 and k + sopfr(k) = 481555212444808^2, so the sequences are not disjoint; drafted Statement.lean and a Lean proof of `¬ Claim` against the draft (builds; axioms propext, Classical.choice, Quot.sound; p prime via Mathlib's `primality`). Status `untried` -> `promising`; needs cross-family review and lock.
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Both OEIS definitions and the disjointness question match the Lean draft, which built and was locked.
- 2026-12-26: deep (blind) by claude-opus-5-5: disproved, status `promising` -> `disproved`. A386245 and A386246 are not disjoint: k=2*5^2*173*p (30 digits) has k-sopfr(k) and k+sopfr(k) both squares; Lean check PASS
