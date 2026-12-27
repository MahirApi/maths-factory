---
id: oeis-A309252
title: A309252 greedy sequence: steps of +3 except at n = 1 and n = 7*2^k - 3
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A309252
source_url: https://oeis.org/A309252
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA309252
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
# A309252 greedy sequence: steps of +3 except at n = 1 and n = 7*2^k - 3

## The problem in plain English

A309252: 'a(n) is the least number not in the sequence so far and whose absolute difference from a(n-1) is not in the sequence so far, with a(1) = 1 and a(2) = 2.' Data: 1, 2, 5, 8, 4, 7, 10, 13, 16, 19, 22, 11, 14, 17, ... (offset 1). Formula: 'It appears that a(n+1) = a(n) + 3 unless n = 1 or 7 * 2^k - 3 for some k >= 0. - Robert Israel, Dec 31 2025'. Claim: for every n >= 1 that is neither 1 nor of the form 7*2^k - 3 (k >= 0), a(n+1) = a(n) + 3.

## Context

Structure (checked by brute force for n <= 50000): with s_k = 7*2^k - 3, a(s_k + 1) = s_k and then a rises by 3 up to a(s_{k+1}) = 2*s_{k+1}; the values of block k are the residue class 2^k mod 3, multiples of 3 never occur, and each residue class is used as one contiguous run from its smallest member. A complete informal proof by induction on this invariant is in the claude notes (at value v the only candidates below v+3 are a multiple of 3, rejected because the difference is a used number of the same class or 1 or 2, and the next number of the other class, accepted exactly when v = 2*s_{k+1}). Lean: the greedy definition needs a well-founded 'least m' recursion; the proof is then an induction carrying the explicit description of the used set.

## Provenance

- Source: OEIS A309252 https://oeis.org/A309252
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, posed Dec 2025, holds for n <= 50000, and a complete elementary induction exists; the main Lean cost is a faithful definition of the greedy sequence.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: already-solved, status `untried` -> `already-solved`. Already proved in Lean on GitHub (elwan-l1/oeis-a309252, AAdityaisme/open-math-problem, 2026-12-24); elwan proof compiled locally; added gh code search to scout checklist
