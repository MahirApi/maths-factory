---
id: oeis-A338198
title: Explicit inverse of a Jacobsthal-type triangle
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A338198
source_url: https://oeis.org/A338198
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA338198
answer:
statement: locked
statement_sha256: d2be6622ed677eb675b5ca04c25502f9d84179ca5cda2bbe9b16f5867ee41d8e
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-25
---
# Explicit inverse of a Jacobsthal-type triangle

## The problem in plain English

Triangle read by rows, T(n,k) = ((k+1)*2^(n-k)-(k-2)*(-1)^(n-k))/3 for 0 <= k <= n. Formula section: 'Conjecture: Let M(n,k) be the matrix inverse of T(n,k), seen as a matrix. Then M(i,j) = 0 if j < 0 or j > i, M(n,n) = 1 for n >= 0, M(n,n-1) = 1-n for n > 0, and M(n,k) = (-1)^(n-k) * (k^2-2) * (n-2)! / k! for 0 <= k <= n-2.'

## Context

Werner Schulte, Oct 2020; offset 0; T is unit lower triangular (T(n,n) = 1), so its inverse exists over the integers and is unique. A Lean statement can say: for every N, the inverse of the N x N matrix (T i j) is (M i j), or equivalently M * T = 1 for the truncations.

## Provenance

- Source: OEIS A338198 https://oeis.org/A338198
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, open since 2020; the inverse matches for n < 80 and M*T = I reduces to two telescoping sums (F(j) = (-1)^j j(2-j)2^j/j!, G(j) = -(j+1)j/j!), so a short induction proof over Q exists.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean and a complete Lean proof of Schulte's inverse formula (builds, standard axioms); check.py waits only for another family to lock the statement
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Built and locked the draft after comparison with OEIS. The source lookup surfaced a Lean-checked proof reported by Left to Solve (https://lefttosolve.com/p/oeis-a338198) for supervisor follow-up.
- 2026-12-25: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. Left to Solve merged an equivalent Lean proof on 2026-11-28, before we added the problem; our own proof also passes check.py (second independent proof, not new)
