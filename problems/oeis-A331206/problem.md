---
id: oeis-A331206
title: Quotients k / A053985(k) in A331206
kind: open
status: untried
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A331206 (comment by Alon Ran, Jan 12 2020)
source_url: https://oeis.org/A331206
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA331206
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude
claimed_at: 2026-12-30T07:44:45Z
verified_at:
updated: 2026-12-30
---
# Quotients k / A053985(k) in A331206

## The problem in plain English

Let f(k) = A053985(k) be the integer obtained by replacing each 2^i by (-2)^i in the binary expansion of k (e.g. f(15) = -8+4-2+1 = -5). A331206 lists the k >= 1 such that f(k) divides k. The OEIS comment says: 'It appears that A053985(a(n)) / a(n) is always either 1, -1, 3 or -3.' The example (15 is divisible by -5) shows the intended ratio is k / f(k): the literal ratio f(k)/k is -1/3 for k = 3. Claim: for every k >= 1 with f(k) | k, the quotient k / f(k) is one of 1, -1, 3, -3.

## Context

A053985 recurrences (OEIS, Ralf Stephan): f(0)=0, f(2n) = -2 f(n), f(2n+1) = -2 f(n) + 1. f(k) = 0 only for k = 0. Probe (claude scout 2026-12-30): all k < 2^22 give only quotients 1, -1, 3, -3; k/f(k) stays strictly between -5 and 5. Informal proof sketch in notes: invariants f>0 => k+4 <= 5f, f<0 => k+2 <= 5|f| (induction on k) give |quotient| < 5; an even quotient q gives k = 2j and j = -q f(j), infinite descent.

## Provenance

- Source: OEIS A331206 (comment by Alon Ran, Jan 12 2020) https://oeis.org/A331206
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: 0-reference OEIS entry, 'It appears' comment unproved since 2020; a short induction argument looks enough, all in integers

## Status history

- 2026-12-30: added, status `untried`.
- 2026-12-30: freshness check: GitHub code search for A331206 found nothing outside the factory.
- 2026-12-30: re-scored, priority 7 -> 9: Full Lean proof of the draft statement builds. It only needs a review of the statement by another family, then check.py.
