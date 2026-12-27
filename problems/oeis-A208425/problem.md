---
id: oeis-A208425
title: Expansion of $\sum_{n \ge 0} \frac{(3n)!}{n!^3} \frac{x^{2n}}{(1-x)^{3n+1}}$
kind: open
status: untried
priority: 3
score_obscurity: 2
score_small: 1
score_speed: 1
score_penalty: 1
source: OEIS A208425
source_url: https://oeis.org/A208425
upstream: formal-conjectures FormalConjectures/OEIS/208425.lean @ 74ceaac
upstream_theorem: conjecture_2
lean_module: MathsFactory.OeisA208425
answer:
statement: missing
statement_sha256:
statement_author:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-23
---
# Expansion of $\sum_{n \ge 0} \frac{(3n)!}{n!^3} \frac{x^{2n}}{(1-x)^{3n+1}}$

## The problem in plain English

Conjecture (ii), part 1: For any prime $p \equiv 1 \pmod{3}$, we have $\sum_{k=0}^{p-1} a(k) \equiv \binom{2(p-1)/3}{(p-1)/3} \pmod{p^2}$. - _Zhi-Wei Sun_, Nov 12 2016

## Context from the upstream file

# Expansion of $\sum_{n \ge 0} \frac{(3n)!}{n!^3} \frac{x^{2n}}{(1-x)^{3n+1}}$

The sequence $a(n)$ given by the expansion of
$\sum_{n \ge 0} \frac{(3n)!}{n!^3} \frac{x^{2n}}{(1-x)^{3n+1}}$, which satisfies
$$a(n) = \sum_{k=0}^n \binom{n}{k} \binom{n-k}{k} \binom{n+k}{k}.$$

*References:*
- [A208425](https://oeis.org/A208425)

## Provenance

- Upstream statement: `OEIS/208425.lean`, theorem `conjecture_2` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Imported 2026-12-23: Zhi-Wei Sun congruence mod p^2

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 2 -> 3: Zhi-Wei Sun congruence: such congruences often need heavy machinery
