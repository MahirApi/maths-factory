---
id: oeis-A394431
title: Smallest base maximizing the digit sum of n is ceiling((n+1)/2) for n > 8
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A394431
source_url: https://oeis.org/A394431
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA394431
answer:
statement: locked
statement_sha256: e0312612442383eeda38d1b80d6a24473585af5bc1b5defd1249041b30d4bdf3
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-25
---
# Smallest base maximizing the digit sum of n is ceiling((n+1)/2) for n > 8

## The problem in plain English

A394431: 'The smallest base b < n where the sum of the digits for the number n in the base b is the largest, with 1 < b < n and a(1) = a(2) = 1.' Formula section: 'Conjecture: a(n) = ceiling((n+1)/2) for n>8. - Sean A. Irvine, Mar 25 2026'. So the claim is: for every n > 8, among the bases b with 1 < b < n, the largest digit sum of n is attained first (smallest b) at b = ceiling((n+1)/2).

## Context

Jean-Marc Rebert, Mar 2026, 1 reference; the formula is still marked 'Conjecture'. Brute force agrees for 9 <= n <= 3000 and reproduces the 71 data terms. Complete informal proof in the claude notes: in bases b > n/2 the digit sum is n - b + 1; in bases b <= n/2 the digit sum is at most (n mod b) + (n div b) (and at most 2 + n div 4 in base 2), which is below ceiling(n/2) for n >= 9.

## Provenance

- Source: OEIS A394431 https://oeis.org/A394431
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference, conjectured Mar 2026; short elementary proof via s_b(n) <= (n mod b) + s_b(n div b), with a finite check for small n; brute force confirms n <= 3000

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: re-scored, priority 7 -> 9: Complete Lean proof against the draft statement builds; only the cross-family statement review and lock remain
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (71 data terms checked) and a complete Lean proof against the draft; needs cross-family review and lock
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. The draft matches OEIS and builds in Lean. The review report records two leads for the next freshness check.
- 2026-12-25: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. TrureTuring (2026-09-23) and Left to Solve (2026-11-27) already proved it in Lean; our Proof.lean also passes check.py locally
