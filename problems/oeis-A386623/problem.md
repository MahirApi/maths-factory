---
id: oeis-A386623
title: Is there a k other than 1 and 1925 with k - A224787(k) = 1?
kind: open
status: solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A386623
source_url: https://oeis.org/A386623
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA386623
answer:
statement: locked
statement_sha256: ab654625c36feccac76ea7fef19fc166d4a4e96d7b5bd982531b6da7ff53021b
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T19:47:51Z
updated: 2026-12-25
---
# Is there a k other than 1 and 1925 with k - A224787(k) = 1?

## The problem in plain English

A386623 lists the numbers k such that k - A224787(k) is a square, where A224787(k) is the 'Sum of cubes of prime factors of n (counted with multiplicity).' Comment in A386623: 'a(1) = 1 and a(7) = 1925 have k - A224787(k) = 1.  Are there any others? - Will Gosnell and Robert Israel, Aug 01 2025'. So the question is: is there a positive integer k, other than 1 and 1925, such that k minus the sum of the cubes of its prime factors (counted with multiplicity) equals 1?

## Context

Will Gosnell and Robert Israel, Jul-Aug 2025, 3 references; the question is unanswered on the OEIS page (last edited Aug 2025). Israel's b-file stops at a(2511) = 804548394. The scout probe (experiments/oeis-A386623/claude/search.py) writes k = m*P with P prime, so P*(m - P^2) = 1 + s(m) and P is a root of a cubic; it found k = 8025266717 = 13*383*827*1949, with 8025266717 - (13^3 + 383^3 + 827^3 + 1949^3) = 1. The same number is a term of A185960 (equal to the sum of the cubes of its first 5 divisors 1, 13, 383, 827, 1949), but nobody has linked it to this question.

## Provenance

- Source: OEIS A386623 https://oeis.org/A386623
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Open yes/no question from an OEIS comment (Aug 2025); a cubic-root search found the witness 8025266717 = 13*383*827*1949, checkable in Lean with norm_num primality

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: scout probe by claude-opus-5-5 found the witness k = 8025266717 = 13*383*827*1949 (k - A224787(k) = 1); drafted Statement.lean and a Lean proof of `Claim` against the draft. Status `untried` -> `promising`; needs cross-family review and lock.
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS question and sequence definition, built the Lean statement, and locked it for proof verification.
- 2026-12-25: deep (blind) by claude-opus-5-5: solved, status `promising` -> `solved`. Answered yes: k = 8025266717 = 13*383*827*1949 has k - A224787(k) = 1; check.py PASS
