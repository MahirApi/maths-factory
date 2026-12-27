---
id: oeis-A399793
title: Largest bad subsets of {1..n}: does the mod-8 formula hold from n = 13?
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A399793
source_url: https://oeis.org/A399793
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA399793
answer:
statement: locked
statement_sha256: 7000fa8f000a9a675b0f38f9e1351260312209392c2ac7e60b9b7cb44f99823b
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-25
---
# Largest bad subsets of {1..n}: does the mod-8 formula hold from n = 13?

## The problem in plain English

A set S of positive integers is called good if there exists a function f: S -> {-1,1} satisfying |Sum_{x in S} x*f(x)| <= 1; otherwise it is bad. a(n) is the largest size of a bad subset of {1, ..., n} (offset 2). The entry's formula section says: 'a(n) >= floor(n/2) if n == 2, 3, 4, 5 (mod 8); a(n) >= floor(n/2) - 1 if n == 0, 1, 6, 7 (mod 8). The equality is achieved when n >= 564. Conjecture: The equality is achieved when n >= 13.'

## Context

The bound n >= 564 is proved in Bingyuan Wang's note (linked from the entry); the source problem is 2021 China National High School Mathematics League, Second Round, Problem 4. The entry's own data (a(2..31)) already disagrees with the conjecture at n = 13..17: a(13) = 7 but floor(13/2) = 6. A brute-force check confirms a(13) = 7 with the bad set {1, 2, 9, 10, 11, 12, 13}, so the conjecture as printed is false. Equality holds for 18 <= n <= 31 (data; brute force here to n = 22), so the evidently intended statement is 'for n >= 18', which is still open and is a finite range (18..563) but far too large for direct search.

## Provenance

- Source: OEIS A399793 https://oeis.org/A399793
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references; the printed conjecture is refuted by a 7-element bad subset of {1..13}, checkable in Lean over 128 sign choices.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: re-scored, priority 9 -> 9: unchanged: the printed claim is settled by the n=13 counterexample with a building Lean disproof; only the statement review is missing (corrected n>=18 version checked to 62, needs a real argument for 63..563)
- 2026-12-25: screen (blind) by claude-opus-5-5: partial, status `untried` -> `promising`. Printed conjecture (n>=13) is false at n=13; Lean disproof builds and waits only for another family to lock Statement.lean. Exact search: formula holds for 18<=n<=62; near-maximal bad sets are all-even; Wang's 564 comes from one bucketing estimate.
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. The draft matches the OEIS conjecture for all n >= 13. Lean built the statement and the lock was recorded.
- 2026-12-25: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. Printed conjecture (n>=13) already refuted in Lean on Left to Solve (2026-11-29, same witness {1,2,9..13}); our check.py PASS is an independent second disproof
