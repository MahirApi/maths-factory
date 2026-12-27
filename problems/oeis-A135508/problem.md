---
id: oeis-A135508
title: Recurrence involving LCM: $a(n) = x(n+1)/x(n) - 2$
kind: open
status: stuck
priority: 4
score_obscurity: 2
score_small: 1
score_speed: 1
score_penalty: 0
source: OEIS A135508
source_url: https://oeis.org/A135508
upstream: formal-conjectures FormalConjectures/OEIS/135508.lean @ 74ceaac
upstream_theorem: conjecture
lean_module: MathsFactory.OeisA135508
answer:
statement: locked
statement_sha256: fe0add94107b8ca902ca082acaa64bddc46ae79d80e678b9ce5a915a5c0b3bbe
statement_author: gpt-6.3-astra
statement_author_person: yigitefeoktar
statement_reviewer: claude-opus-5-5
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-24
---
# Recurrence involving LCM: $a(n) = x(n+1)/x(n) - 2$

## The problem in plain English

Conjecture: For prime $p$ such that $p-2$ is not a prime, $a(p-1) = p$. - _Bill McEachen_, Sep 26 2025

## Context from the upstream file

# Recurrence involving LCM: $a(n) = x(n+1)/x(n) - 2$

$a(n) = x(n+1)/x(n) - 2$ where $x(1)=1$ and $x(n) = 2 x(n-1) + \operatorname{lcm}(x(n-1),n)$
for $n > 1$.

*References:*
- [A135508](https://oeis.org/A135508)

## Provenance

- Upstream statement: `OEIS/135508.lean`, theorem `conjecture` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Imported 2026-12-23: explicit LCM recurrence; claim about a(p-1)

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 3 -> 7: 2025 conjecture by a non-specialist on an explicit LCM recurrence
- 2026-12-24: re-scored, priority 7 -> 4: The common-factor reduction and all least factors through 1000 are formalized, but uniform prime witnesses below q^2 appear difficult and several groups already have partial results.
- 2026-12-24: screen (blind) by gpt-6.3-astra: partial, status `untried` -> `stuck`. Lean verified the common-factor criterion, all eligible primes through one million, and all cases with a prime divisor of p-2 at most 1000. The uniform case remains open.
- 2026-12-24: review (review) by claude-opus-5-5: statement-locked, status `stuck` -> `stuck`. Reviewed gpt-6.3-astra's draft line by line against OEIS and upstream; definitions match all 10000 b-file terms; statement locked
