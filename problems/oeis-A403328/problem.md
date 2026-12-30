---
id: oeis-A403328
title: Maximum permanent of a Hessenberg-Toeplitz matrix on 1..n+1
kind: open
status: already-solved
priority: 5
score_obscurity: 3
score_small: 1
score_speed: 1
score_penalty: 0
source: OEIS A403328
source_url: https://oeis.org/A403328
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA403328
answer:
statement: missing
statement_sha256:
statement_author:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-30
---
# Maximum permanent of a Hessenberg-Toeplitz matrix on 1..n+1

## The problem in plain English

A403328: 'a(n) is the maximum permanent of an n X n Hessenberg-Toeplitz matrix using the integers 1 to n + 1.' Data: 1, 1, 11, 121, 2053, 46981, 1347343, 46313751, ... (offset 0). Comment: 'Conjecture: a(n) = A403267(n) for n >= 7 (verified for 7 <= n <= 15). - Fatih Sik, Dec 10 2026'. A403267(n) is 'the permanent of an n X n upper Hessenberg-Toeplitz matrix whose first row consists of n, n-1, ..., 1 and whose first column consists of n, n+1, 0, ..., 0', i.e. subdiagonal n+1 and first row n, n-1, ..., 1. Matrices as in A403329: entry (i,j) = t_{j-i} for j >= i-1, 0 below the subdiagonal, with t_{-1}, ..., t_{n-1} the integers 1..n+1 in some order (example: a(2) = 11 from [3 2; 1 3]).

## Context

Companion of oeis-A403329 (minimum), same matrices and the same composition formula per = P_n = sum_j t_{j-1} s^{j-1} P_{n-j}, s = t_{-1}; the Lean infrastructure (permanent expansion) would serve both. Brute force for n <= 9: maximizers are s = n, t_0 = n+1, then n-1, ..., 1 for 3 <= n <= 6, and s = n+1 with t decreasing for n = 7, 8, 9; for every fixed s the best order of the first row is decreasing. Proof lead in the claude notes: rearrangement induction for fixed s, then a comparison between s = n+1 and s = n, which is where the threshold n >= 7 comes from.

## Provenance

- Source: OEIS A403328 https://oeis.org/A403328
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, posed Dec 2026, brute force agrees for 7 <= n <= 9 (author: n <= 15); shares the composition formula and Lean infrastructure with oeis-A403329, but needs a genuine comparison argument with a threshold at n = 7.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-30: screen (blind) by MahirApi / claude-opus-5-5: already-solved, status `untried` -> `already-solved`. The claim was already proved before this problem was added (2026-12-25). The claim: for n >= 7, A403328(n) = A403267(n), i.e. the maximum is at subdiagonal n+1 with first row n, n-1, ..., 1. Proofs: McBratney on Zenodo, doi:10.5281/zenodo.25092095, v0.5 dated 12 Dec 2026 (seen only through the paper-search summary, PDF not read). Bunel Horriere on Zenodo, doi:10.5281/zenodo.25107722, 11 Dec 2026, with a Lean 4 proof in github.com/isaack31/oeis-lean-proofs. I read that Lean source through WebFetch summaries: theorem maximumPermanent (n >= 7) says the A403267 matrix is admissible and has the lar
