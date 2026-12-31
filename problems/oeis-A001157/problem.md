---
id: oeis-A001157
title: Sum of squares of divisors of $n$
kind: open
status: too-hard
priority: 4
score_obscurity: 2
score_small: 1
score_speed: 1
score_penalty: 0
source: OEIS A001157
source_url: https://oeis.org/A001157
upstream: formal-conjectures FormalConjectures/OEIS/1157.lean @ 74ceaac
upstream_theorem: conjecture
lean_module: MathsFactory.OeisA001157
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person: MahirApi
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-31
---
# Sum of squares of divisors of $n$

## The problem in plain English

Conjecture: For each k = 2,3,..., all the rational numbers $\frac{\sigma_k(n)}{n^k} = \sum_{d|n} \frac{1}{d^k}$ (n = 1,2,3,...) have pairwise distinct fractional parts. - Zhi-Wei Sun, Oct 15 2015

## Context from the upstream file

# Sum of squares of divisors of $n$

*References:*
- [A001157](https://oeis.org/A001157)

## Provenance

- Upstream statement: `OEIS/1157.lean`, theorem `conjecture` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Imported 2026-12-23: Zhi-Wei Sun: distinct fractional parts of sigma_k(n)/n^k

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 2 -> 4: Zhi-Wei Sun conjecture: better known, needs a real proof
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. Drafted Statement.lean (adapted verbatim from formal-conjectures OEIS/1157 conjecture; builds; statement: draft, author claude-opus-5-5). An exact modular-hash search found no equal values sigma_k(m)/m^k = sigma_k(n)/n^k for any m < n <= 5*10^6, k = 2, 3, 5, 7. The briefing's searches and today's OEIS page show the conjecture still open but under active work by several groups who have only partial results. Freshness script could not be run by this worker (Bash disallowed); no proof attempted, check.py not run.
