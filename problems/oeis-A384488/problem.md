---
id: oeis-A384488
title: Are all odd terms of A384488 (k with a divisor d, d - k/d prime) of the form 4m^2 - 1?
kind: open
status: solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A384488
source_url: https://oeis.org/A384488
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA384488
answer:
statement: locked
statement_sha256: 6012d323217830f41df2232a9616a6db44bcbb095f95058df31219e4908eed2d
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T05:03:54Z
updated: 2026-12-26
---
# Are all odd terms of A384488 (k with a divisor d, d - k/d prime) of the form 4m^2 - 1?

## The problem in plain English

A384488: 'Numbers k having a divisor d such that d - k/d is prime.' Comment: 'Presumably, all odd terms are in A000466.' (A000466: a(n) = 4*n^2 - 1.) The claim: every odd positive integer k that has a divisor d with d - k/d prime is of the form 4m^2 - 1.

## Context

Claude scout probe: true. For odd k, d and k/d are odd, so the prime d - k/d is even, hence 2; with e = k/d odd, e = 2m - 1, k = e(e + 2) = 4m^2 - 1. Conversely every 4m^2 - 1 (m >= 1) is a term (d = 2m + 1). Checked for k <= 2*10^5.

## Provenance

- Source: OEIS A384488 https://oeis.org/A384488
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: OEIS 'Presumably' claim from 2025 (1 ref), no Left to Solve page; a parity argument proves it, Lean needs only divisibility and omega/nlinarith

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 29 'Presumably'); statement drafted (odd terms of A384488 are 4n^2-1) with data checks; parity proof builds in Lean, awaiting review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. The draft matches both OEIS entries. Lean built the statement and the review locked it for proof verification.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Still open (OEIS rev 29 'Presumably'); locked statement + parity proof: check.py PASS, odd terms of A384488 are 4n^2-1; results/oeis-A384488.md
