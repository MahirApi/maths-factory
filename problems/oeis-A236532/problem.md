---
id: oeis-A236532
title: floor(mn/(m+n)) = n-1 first at m = A103505(n)?
kind: open
status: solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A236532
source_url: https://oeis.org/A236532
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA236532
answer:
statement: locked
statement_sha256: ad9de3e43c963d511b392257537f8a48f60818d0f77539cf89925929acc4cc93
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:25:18Z
updated: 2026-12-27
---
# floor(mn/(m+n)) = n-1 first at m = A103505(n)?

## The problem in plain English

A236532: 'Triangle T(n,k) read by rows: T(n,k) = floor(n*k/(n+k)), with 1 <= k <= n.' Comment (Michel Marcus, Feb 25 2020): 'It appears that the least m such that T(m, n) = n-1 is given by A103505(n) for n>= 1.' (A103505: 'Denominator in expansion of (1-x)*log(1-x).', data 1, 1, 2, 6, 12, 20, ... from n = 0.) The claim to settle: for every n >= 1, the least m (with 1 <= n <= m, so that T(m, n) is an entry) such that floor(m*n/(m+n)) = n - 1 equals A103505(n).

## Context

Expected answer: true. (1-x)log(1-x) = -x + sum_{n>=2} x^n/(n(n-1)), so A103505(1) = 1 and A103505(n) = n(n-1) for n >= 2. Always m*n/(m+n) < n, and floor(m*n/(m+n)) >= n-1 iff m*n >= (n-1)(m+n) iff m >= n(n-1); for n = 1 every m works and the least is 1; for n >= 2, m = n(n-1) >= n. Probe: n <= 10^5 (binary search), n <= 300 (linear search).

## Provenance

- Source: OEIS A236532 https://oeis.org/A236532
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference, Marcus's 'It appears' remark (2020) unproved on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; a one-line inequality, the Lean work is defining A103505 faithfully

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 23); statement drafted (88 + 51 data terms by decide +kernel, power-series definition of A103505); full Lean proof builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Compared the triangle, least-row condition, and coefficient denominators with both OEIS entries. Lean built the statement and examples, and the statement is locked.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
