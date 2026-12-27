---
id: oeis-A329725
title: A329725: is a(10n+1) - a(10n-1) always 1?
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A329725
source_url: https://oeis.org/A329725
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA329725
answer:
statement: missing
statement_sha256:
statement_author:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-26
---
# A329725: is a(10n+1) - a(10n-1) always 1?

## The problem in plain English

A329725: 'a(1)=0, a(n) = n - (product of nonzero digits of n) - a(n-1).' Data: 0, 0, 0, 0, 0, 0, 0, 0, 0, 9, 1, 9, 1, 9, 1, 9, 1, 9, 1, 17, 2, 16, ... (offset 1, signed). Comment: 'a(10n+1)-a(10n-1)=1 for all positive integer n (conjectured).' (Joshua Oliver, Nov 2019). Claim: for every n >= 1, a(10n+1) - a(10n-1) = 1.

## Context

Unrolling the recurrence twice gives a(10n+1) - a(10n-1) = 1 - P(10n+1) + P(10n), where P is the product of the nonzero digits; appending a digit 0 or 1 does not change P, so P(10n+1) = P(10n) = P(n). Complete informal proof in the claude notes. Checked by computation for 10n+1 <= 10^6+1. The Lean work is the statement (a : N -> Z by recursion, P via Nat.digits) and the two digit lemmas.

## Provenance

- Source: OEIS A329725 https://oeis.org/A329725
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, open since 2019, a two-line proof (append a 0 or 1 digit) that Lean should check quickly: a fast, clean win.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: already-solved, status `untried` -> `already-solved`. Already proved in Lean on Left to Solve (open-math-agents PR #21997, merged 2026-11-28; faithful statement, trivial two-step unfolding); added direct gh check of Left to Solve Lean files to scout checklist
