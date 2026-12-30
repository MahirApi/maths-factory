---
id: oeis-A374318
title: Backward add-or-subtract walk ends in 0, 1 or 2
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A374318
source_url: https://oeis.org/A374318
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA374318
answer:
statement: locked
statement_sha256: 46093bd1fb54dba928ebc871273822ddc7b036f97ce70905dfc3e7970466bdc6
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:41:09Z
updated: 2026-12-27
---
# Backward add-or-subtract walk ends in 0, 1 or 2

## The problem in plain English

A374318: 'For any n > 0, let b_n(n+1) = 0, and for k = 1..n, if b_n(k+1) >= k then b_n(k) = b_n(k+1) - k otherwise b_n(k) = b_n(k+1) + k; a(n) = b_n(1).' (a(0) = 0; offset 0.) So start at 0 and go through k = n, n-1, ..., 1: subtract k if the current value is at least k, otherwise add k. Data: 0, 1, 1, 0, 2, 1, 1, 2, 0, 1, 1, 2, 0, ... Comment: 'Apparently, the sequence only contains 0's, 1's and 2's.' Formula: 'Empirically, a(n) = 1 iff n belongs to A042963' (A042963 = numbers congruent to 1 or 2 mod 4).

## Context

Both observations follow from one invariant: b_n(k) <= 2k - 1 for 2 <= k <= n (downward induction), which gives b_n(1) <= 2; and b_n(1) has the parity of n(n+1)/2, which is odd exactly when n == 1 or 2 mod 4. Claude notes have the argument; probe checks n <= 4000.

## Provenance

- Source: OEIS A374318 https://oeis.org/A374318
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references; two empirical claims (a variant of A008344, created July 2024) still marked 'Apparently'/'Empirically'; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; a two-line invariant plus parity settles both, and the Lean side is a simple recursion.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 8); statement drafted (fold encoding of b_n, all 87 data terms by decide +kernel); full Lean proof of both observations builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Both claims and the sequence definition match OEIS A374318 and A042963. Lean built the statement and examples, and the draft was locked.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: Aaditya Sharma (AAdityaisme/open-math-problem) proved both claims in Lean, published 2026-12-24, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
