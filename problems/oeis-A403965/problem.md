---
id: oeis-A403965
title: Squarefreeness of primorial-weighted Bernoulli sums (B_1 = -1/2)
kind: open
status: untried
priority: 4
score_obscurity: 2
score_small: 2
score_speed: 1
score_penalty: 1
source: OEIS A403965 (Peter Luschny, Dec 20 2026)
source_url: https://oeis.org/A403965
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA403965
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-30
---
# Squarefreeness of primorial-weighted Bernoulli sums (B_1 = -1/2)

## The problem in plain English

Let n# be the primorial A034386(n) (product of the primes <= n) and B_k the Bernoulli numbers with B_1 = -1/2 (Bernoulli(k, 0)). OEIS A403965: a(n) = n# * Sum_{k=0..n-1} k# * Bernoulli(k, 0), an integer. OEIS formula line: 'Conjecture: a(n) is squarefree (n >= 1).'

## Context

Sister sequence A403966 uses Bernoulli(k, 1) (B_1 = +1/2), so A403966(n) = A403965(n) + n# for n >= 2. Its squarefreeness conjecture was refuted by Sarvesh Kapre (Zenodo 10.5281/zenodo.25661838, 2026-12-26): 1709^2 divides A403966(1589). OEIS also states gcd(a(n), n#) = 1, so a square factor p^2 needs p > n. formal-conjectures has an open issue (#12682) and an unmerged PR (#12683) for A403965, with no proof. Probe (experiments/oeis-A403965/claude/probe.py, reproduces 1709^2 | A403966(1589)): no p^2 with p <= 20000 divides A403965(n) for 1 <= n <= 4000.

## Provenance

- Source: OEIS A403965 (Peter Luschny, Dec 20 2026) https://oeis.org/A403965
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Very new OEIS conjecture whose sister conjecture fell to one explicit square factor; none found yet for A403965, heuristically rare.

## Status history

- 2026-12-30: added, status `untried`.
- 2026-12-30: freshness check: GitHub code search for A403965 found 3 file(s) in lefttosolve2/open-math-agents; reviewed: lefttosolve2/open-math-agents: the 3 hits are A305884 certificate files (proofs/oeis-a305884.R1...lean), where 403965 only appears inside hex data; nothing about A403965, Bernoulli numbers or squarefreeness.
