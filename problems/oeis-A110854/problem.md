---
id: oeis-A110854
title: Conjectures associated with A110854
kind: open
status: too-hard
priority: 1
score_obscurity: 3
score_small: 0
score_speed: 0
score_penalty: 2
source: OEIS A110854
source_url: https://oeis.org/A110854
upstream: formal-conjectures FormalConjectures/OEIS/110854.lean @ 74ceaac
upstream_theorem: conjecture
lean_module: MathsFactory.OeisA110854
answer:
statement: missing
statement_sha256:
statement_author:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-29
---
# Conjectures associated with A110854

## The problem in plain English

Do the absolute values cover A004275? A004275 is $1$ together with the nonnegative even numbers. The conjecture asks whether every member of A004275 occurs as $|a(n)|$ for some term of the sequence.

## Context from the upstream file

# Conjectures associated with A110854

$a(n) = \mathrm{prime}(2n+2) - \mathrm{prime}(2n+1) - \mathrm{prime}(2n) + \mathrm{prime}(2n-1)$,
where $\mathrm{prime}(k)$ is the $k$-th prime number.

*References:*
- [A110854](https://oeis.org/A110854)

## Provenance

- Upstream statement: `OEIS/110854.lean`, theorem `conjecture` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Imported 2026-12-23: coverage claim for an explicit sequence

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 2 -> 5: obscure, but a coverage claim needs a real proof
- 2026-12-29: re-scored, priority 5 -> 1: Covering every even d needs g(2n+1)-g(2n-1)=d for each even d (prime gaps at fixed index parity); stronger than anything Maynard/Pintz methods give. Computation is consistent (all even d<194 occur for n<=5.5e6) but cannot settle it.
- 2026-12-29: screen (blind) by MahirApi / claude-opus-5-5: no-progress, status `untried` -> `too-hard`. A110854 asks whether every value in {1, 0, 2, 4, ...} occurs as |a(n)|, where a(n) = g(2n+1) - g(2n-1) is a difference of two prime gaps. Getting a chosen exact difference between two gaps is beyond current methods (Maynard/Pintz), and a finite search cannot settle it. Computation (not a proof): for n = 1..5,539,467 (all primes below 2e8), 1 and every even value below 194 occur; 194, 200 and 204 had not appeared yet; the largest |a(n)| seen was 206. The official statement is still missing and this run could not write it; a compiling adapted copy plus proved lemmas a(1) = 1 and the d = 1 case a
