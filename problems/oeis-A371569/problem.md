---
id: oeis-A371569
title: A371569: single-period reducible primes always split
kind: open
status: untried
priority: 6
score_obscurity: 3
score_small: 2
score_speed: 1
score_penalty: 0
source: OEIS A371569
source_url: https://oeis.org/A371569
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA371569
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2027-01-02
---
# A371569: single-period reducible primes always split

## The problem in plain English

A371569 (Robert Israel, Mar 28 2024) lists the primes p such that, for every nonzero initial condition (x(0),...,x(4)) in [0..p-1]^5, the 5-step recurrence x(k) = x(k-1) + x(k-2) + x(k-3) + x(k-4) + x(k-5) (mod p) has the same (minimal) period, but the characteristic polynomial x^5 - x^4 - x^3 - x^2 - x - 1 is reducible mod p. The entry's comment: "In each of the first 2000 terms, x^5 - x^4 - x^3 - x^2 - x - 1 splits into linear factors (mod p). Are there any where it does not?" The problem: show that the answer is no, i.e. for every prime p with a single period for all nonzero initial conditions, if the polynomial is reducible mod p then it splits into linear factors mod p (or find a prime where it does not).

## Context

Entry from 2024 with 0 references; the question is still open on OEIS (history checked: no answer). The linked note by R. Israel (https://oeis.org/A371569/a371569.pdf) gives the criterion (single period iff the least k with C | z^k - 1 equals the least k with gcd(z^k - 1, C) nontrivial; C must be squarefree; K(f) = order of a root of f) but does not address the non-split case. Scout probe (experiments/oeis-A371569/claude/probe.py, about 50 s): brute force for p = 2, 3, 5, 7, and for all 7628 odd primes below 10^5 where C is reducible but not split, the structural facts behind the proof hold. Informal proof (notes/claude.md): with a single period T, every irreducible factor f of C has K(f) = T, where K(f) is the least k with f | z^k - 1. If C has a linear factor z - r, then T = ord(r) divides p - 1, so every irreducible factor divides z^(p-1) - 1, which splits over F_p; hence every factor is linear. Otherwise the only reducible shape of degree 5 is 2 + 3, and T divides both p^2 - 1 and p^3 - 1, hence p - 1, and the same contradiction follows. The Lean side needs minimal periods of the shift map and finite-field facts, which is real work.

## Provenance

- Source: OEIS A371569 https://oeis.org/A371569
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: 0 refs; the entry asks an open yes/no question that a short finite-field argument appears to answer (no such primes), so a Lean proof is the only missing piece

## Status history

- 2027-01-02: added, status `untried`.
- 2027-01-02: freshness check: the search of GitHub, unindexed proof repos and Zenodo for A371569 found nothing outside the factory.
