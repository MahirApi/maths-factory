---
id: oeis-A384531
title: Is A384531(n) the sum of gcd(i,n)*gcd(i+1,n) over i = 1..n?
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A384531
source_url: https://oeis.org/A384531
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA384531
answer:
statement: missing
statement_sha256:
statement_author:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-25
---
# Is A384531(n) the sum of gcd(i,n)*gcd(i+1,n) over i = 1..n?

## The problem in plain English

A384531: 'Multiplicative sequence a(n) with a(p^e) = ((2*e+1) * p - 2*e) * p^(e-1) for prime p and e >= 0.' Formula section (Werner Schulte, Jun 2025): 'Conjecture: a(n) = Sum_{i=1..n} gcd(i, n) * gcd(i+1, n).' So the claim is: for every n >= 1, Sum_{i=1..n} gcd(i,n)*gcd(i+1,n) = Product over p^e || n of ((2e+1)p - 2e) p^(e-1).

## Context

Werner Schulte, created Jun 2025, 1 reference; the formula line still says 'Conjecture', but the entry's LINKS section has David Radcliffe, 'Notes on two arithmetical functions' (https://oeis.org/A384531/a384531.pdf, June 1, 2025), which proves the identity (multiplicativity + prime powers). So it is already solved. Checked for n <= 4000. Complete informal proof in the claude notes: gcd(i,n)*gcd(i+1,n) = gcd(i(i+1),n) because gcd(i,i+1) = 1; the sum over i mod n is multiplicative in n by the Chinese remainder theorem; at p^e at most one of i, i+1 is divisible by p, so the summand is gcd(i,p^e) + gcd(i+1,p^e) - 1 and the sum is 2P(p^e) - p^e with Pillai's P(p^e) = p^(e-1)((e+1)p - e).

## Provenance

- Source: OEIS A384531 https://oeis.org/A384531
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference, open since 2025; true for n <= 4000; a standard proof (coprime gcd product, CRT multiplicativity, Pillai at prime powers) exists, so the work is a faithful Statement.lean and an elementary but non-trivial Lean proof.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: screen (blind) by claude-opus-5-5: already-solved, status `untried` -> `already-solved`. Freshness check: OEIS LINKS has David Radcliffe's PDF (Jun 1 2025, https://oeis.org/A384531/a384531.pdf) with a complete proof (multiplicativity + prime powers via Pillai); no Lean work done
