---
id: oeis-A100800
title: Conjectures associated with A100800
kind: open
status: already-solved
priority: 6
score_obscurity: 3
score_small: 1
score_speed: 2
score_penalty: 0
source: OEIS A100800
source_url: https://oeis.org/A100800
upstream: formal-conjectures FormalConjectures/OEIS/100800.lean @ 74ceaac
upstream_theorem: conjecture
lean_module: MathsFactory.OeisA100800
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
# Conjectures associated with A100800

## The problem in plain English

A100800 Conjecture: No term is zero.

## Context from the upstream file

# Conjectures associated with A100800

Let $f(n) = n + \text{sum of the digits of } n$. If $f(n)$ is multiple of $n$ then $a(n)= f(n)$
else $a(n) = f(f(f(n)))\dots$ until one gets a multiple of $n$; $a(n) = 0$ if no such number
exists.

*References:*
- [A100800](https://oeis.org/A100800)

## Provenance

- Upstream statement: `OEIS/100800.lean`, theorem `conjecture` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Imported 2026-12-23: explicit sequence; no zero terms

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 2 -> 6: obscure; claim is about all n so not settled by one case unless false
- 2026-12-24: screen (blind) by gpt-6.3-astra: already-solved, status `untried` -> `already-solved`. Freshness check found the exact A100800 theorem proved by @waspflannel and Lean-checked by Left to Solve on 2026-11-28 (PR 21453).
