---
id: mo-515669
title: Does every positive integer occur in A124056 (each term counts earlier terms dividing its predecesso
kind: open
status: untried
priority: 5
score_obscurity: 3
score_small: 1
score_speed: 2
score_penalty: 1
source: MathOverflow 515669
source_url: https://mathoverflow.net/questions/515669/does-every-positive-integer-occur-in-oeis-a124056-where-each-term-counts-the-ea
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo515669
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude3
claimed_at: 2026-12-31T07:38:44Z
verified_at:
updated: 2026-12-31
---
# Does every positive integer occur in A124056 (each term counts earlier terms dividing its predecessor)?

## The problem in plain English

Let a_1 = 1 and, for n >= 1, a_{n+1} = #{ 1 <= i <= n : a_i | a_n }, so each term is the number of terms so far (including a_n itself) that divide the previous term. This is OEIS A124056: 1, 1, 2, 3, 3, 4, 4, 5, 3, 5, 4, 6, 7, 3, 6, 9, 7, 4, 7, 5, 5, 6, 10, 8, ... Question (quoted): 'Does every positive integer occur in this sequence? Equivalently (see below), does 3 occur infinitely often?'

## Context

Asked by Matteo Sommacal on MathOverflow (2026-10-02, no answer). The asker notes that (a) every positive integer occurs, (b) 3 occurs infinitely often, (c) infinitely many primes occur, (d) some value occurs infinitely often are equivalent, because successive occurrences of a value have strictly increasing successors and the k-th occurrence of a prime is followed by k+2. So it suffices to rule out that every value occurs only finitely often. Comparison: IMO 2024 Problem 3 (count of occurrences instead of divisors). OEIS A124056 (Leroy Quet, 2006) has no references and states neither a proof nor a conjecture. Asker's computation: first 10^8 terms, least missing value 640038, 107925 threes. Scout probe (claude): first 3*10^6 terms reproduce the asker's table at 10^3..10^6 (least missing 13064, 3441 threes, max 63255 at 10^6).

## Provenance

- Source: MathOverflow 515669 https://mathoverflow.net/questions/515669/does-every-positive-integer-occur-in-oeis-a124056-where-each-term-counts-the-ea
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Clean self-referential sequence question with an elementary reduction (rule out every value occurring finitely often); IMO-2024-P3-style argument may work; easy Lean statement.

## Status history

- 2026-12-31: added, status `untried`.
