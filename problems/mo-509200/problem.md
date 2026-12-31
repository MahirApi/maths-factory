---
id: mo-509200
title: Triangle with Schroeder's fourth problem numbers on the main diagonal
kind: open
status: already-solved
priority: 1
score_obscurity: 1
score_small: 2
score_speed: 1
score_penalty: 3
source: MathOverflow 509200
source_url: https://mathoverflow.net/questions/509200/triangle-with-schroeders-fourth-problem-on-the-main-diagonal
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo509200
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-31
---
# Triangle with Schroeder's fourth problem numbers on the main diagonal

## The problem in plain English

Quoted from the question: "Let a(n) be A000311, i.e., an integer sequence known as Schroeder's fourth problem; also series-reduced rooted trees with n labeled leaves; also number of total partitions of n. Here exponential generating function is A(x) such that exp(A(x)) = 2A(x) - x + 1. T(n,k) be an integer coefficients (represented as a triangle) defined for 1 <= k <= n such that T(n,k) = T(n-1,k) + (n-k+1)T(n,k-1) + (n-k)T(n-1,k-1), T(n,n) = T(n,n-1), T(n,1) = 1. I conjecture that a(n) = T(n,n)." In plain words: build a triangle row by row, starting each row with 1, filling the inside entries with the three-term rule, and ending each row by repeating its previous entry; the claim is that the last entry of row n equals A000311(n) (1, 1, 4, 26, 236, 2752, ...) for every n >= 1. The three-term rule is used for 2 <= k <= n-1 (for k = n-1 it uses the previous row's last entry T(n-1,n-1)), exactly as the PARI program in the question does.

## Context

Asked on MathOverflow on 2026-03-17 by user587997 (108 views, no answer, no comments when fetched). The asker gives a PARI program comparing the diagonal with series reversion of 1+2x-exp(x), and cites as motivation Peter Bala's link 'A triangle for calculating the Genocchi numbers' in OEIS A110501 (a scanned note, an analogous triangle for Genocchi numbers). The triangle itself (rows 1; 1,1; 1,4,4; 1,9,26,26; 1,16,92,236,236; ...) is not in the OEIS (searched rows, column 3 and the diagonal T(n,n-2)). Probe: T(n,n) = A000311(n) for all 1 <= n <= 400 (experiments/mo-509200/claude/check.py; A000311 computed from the egf equation exp(A) = 2A - x + 1 and cross-checked against exact series reversion up to n = 40). Column 2 is (n-1)^2.

## Provenance

- Source: MathOverflow 509200 https://mathoverflow.net/questions/509200/triangle-with-schroeders-fourth-problem-on-the-main-diagonal
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered low-view MathOverflow conjecture: an exact identity between an explicit integer triangle and A000311, true for n <= 400; a generating-function or combinatorial proof could settle it and both sides are easy to define in Lean.

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: re-scored, priority 7 -> 1: Direct corollary of Elvey Price-Sokal EJC 27(4) 2020 P4.6 Thm 1.1 at x=1 with the Schroder-path reading eq. (3.4); not new
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: already-solved, status `untried` -> `already-solved`. The claim is a direct corollary of Elvey Price and Sokal, "Phylogenetic trees, augmented perfect matchings, and a Thron-type continued fraction (T-fraction) for the Ward polynomials", Electron. J. Combin. 27(4) (2020) P4.6, doi:10.37236/9571, arXiv:2001.01468. Theorem 1.1 at x=1 gives the T-fraction with coefficients a_i=i, d_i=i-1, and eqs. (1.17)-(1.18) turn its egf into exp(A)=2A-x+1. Eq. (3.4) reads a T-fraction as a sum over weighted Schröder paths, and under that reading the asker's triangle recurrence is exactly the path recurrence when cell (n,k) is put at height n-k. So T(n,n)=W_{n-1}
