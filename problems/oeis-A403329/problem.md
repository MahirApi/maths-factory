---
id: oeis-A403329
title: Minimum permanent of a Hessenberg-Toeplitz matrix on 1..n+1
kind: open
status: already-solved
priority: 6
score_obscurity: 3
score_small: 2
score_speed: 1
score_penalty: 0
source: OEIS A403329
source_url: https://oeis.org/A403329
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA403329
answer:
statement: missing
statement_sha256:
statement_author:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-25
---
# Minimum permanent of a Hessenberg-Toeplitz matrix on 1..n+1

## The problem in plain English

A403329: 'a(n) is the minimum permanent of an n X n Hessenberg-Toeplitz matrix using the integers 1 to n + 1.' Data: 1, 1, 7, 24, 82, 280, 956, 3264, 11144, 38048, ... (offset 0). Formula section: 'Conjecture: a(n) = 4*a(n-1) - 2*a(n-2) for n >= 4 (verified for n <= 16). - Fatih Sik, Dec 10 2026'. The matrices are upper Hessenberg Toeplitz: entry (i,j) = t_{j-i} for j >= i-1 and 0 below the subdiagonal, where t_{-1}, t_0, ..., t_{n-1} are the integers 1..n+1 in some order (the entry's examples: a(2) = 7 from [2 3; 1 2], a(3) = 24 from [2 3 4; 1 2 3; 0 1 2]).

## Context

Stefano Spezia, Dec 2026; companion of A403328 (maximum). Equivalent form: a(n) = [x^n] (1-x)^2/(1-4x+2x^2) for n >= 2, attained by t_{-1} = 1, t_k = k + 2 (unique minimizer for 3 <= n <= 9 by brute force). The claude notes contain a complete informal proof: the permanent equals the composition sum P_n = sum_j t_{j-1} s^{j-1} P_{n-j} (s = t_{-1}); for s = 1 a rearrangement-inequality induction gives P_n >= A_n; if s >= 2 and 1 = t_k with k >= 1, swapping s and 1 lowers every weight; the case t_0 = 1 is a direct coefficient comparison with base cases m <= 4. Lean side: Mathlib has Matrix.permanent but no Laplace expansion for it, so proving the composition recursion from the definition is the main formal work.

## Provenance

- Source: OEIS A403329 https://oeis.org/A403329
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, posed Dec 2026; brute force agrees for n <= 9 and the author checked n <= 16; a complete informal proof exists (composition formula + rearrangement induction + two exchange/comparison cases); formal work is the permanent expansion, which Mathlib lacks.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: screen (blind) by claude-opus-5-5: already-solved, status `untried` -> `already-solved`. Already solved: public Lean 4 proof (github.com/FrancoCelesteAI/a403329, linked in OEIS draft edit of 2026-12-15) compiles with our toolchain, standard axioms only
