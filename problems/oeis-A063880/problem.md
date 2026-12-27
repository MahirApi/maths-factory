---
id: oeis-A063880
title: Conjectures associated with A063880
kind: open
status: too-hard
priority: 4
score_obscurity: 3
score_small: 1
score_speed: 1
score_penalty: 1
source: OEIS A063880
source_url: https://oeis.org/A063880
upstream: formal-conjectures FormalConjectures/OEIS/63880.lean @ 74ceaac
upstream_theorem: mod_216_of_a
lean_module: MathsFactory.OeisA063880
answer:
statement: locked
statement_sha256: 0ab0e05de253c56f12532ccb3e4bc107bcc0771cd6e0fd67729de54e6beff3e3
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.3-astra
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-24
---
# Conjectures associated with A063880

## The problem in plain English

All members of the sequence satisfy $n \equiv 108 \pmod{216}$.

## Context from the upstream file

# Conjectures associated with A063880

A063880 lists numbers $n$ such that $\sigma(n) = 2 \cdot \text{usigma}(n)$, where $\sigma(n)$ is the
sum of all divisors and $\text{usigma}(n)$ is the sum of unitary divisors.

Equivalently, these are numbers whose unitary and non-unitary divisors have equal sum.

The conjectures state that all members satisfy $n \equiv 108 \pmod{216}$, and that all
primitive terms (those whose proper divisors aren't in the sequence) are powerful numbers,
with $108$ being the only primitive term.

*References:*
- [A063880](https://oeis.org/A063880)

## Provenance

- Upstream statement: `OEIS/63880.lean`, theorem `mod_216_of_a` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Imported 2026-12-23: elementary divisibility claim; computable

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 3 -> 7: explicit divisibility claim, computable, obscure entry
- 2026-12-24: re-scored, priority 7 -> 4: Screen by claude: search complete to m' <= 1e24 (beyond Eldar's 1e18) finds only 108; cases with <= 3 primes mostly settled by hand; 4+ prime case has infinite exponent families needing exponential-Diophantine arguments, so a proof needs a genuine new idea; similar searches done before
- 2026-12-24: screen (blind) by claude-opus-5-5: partial, status `untried` -> `too-hard`. Draft statement written. Exact search finds only 108 for all powerful m = m'*P^E with m' <= 1e24 (P^E unbounded). Hand proofs, checked exactly: <=2 primes gives only 108, odd 3-prime impossible, 2^a 3^b s^c impossible. Family 2^a q^b s^c has no solution for a <= 28. 4+ primes needs new ideas.
- 2026-12-24: review (review) by gpt-6.3-astra: statement-locked, status `too-hard` -> `too-hard`. Checked the positive domain, divisor sums and remainder against OEIS A063880 and mod_216_of_a. Lean built the unchanged statement and the lock succeeded.
