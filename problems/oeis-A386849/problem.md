---
id: oeis-A386849
title: A386849 at odd indices: is a(2n+3) the triangular number T(A082183(n+1))?
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A386849
source_url: https://oeis.org/A386849
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA386849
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
# A386849 at odd indices: is a(2n+3) the triangular number T(A082183(n+1))?

## The problem in plain English

A386849: 'For n >= 0, a(n) is the least t >= 1 such that n^2 + 8*t is a square (A000290) where t is a triangular number (A000217) or a(n) = -1 if no such t exists.' Data: -1, 1, -1, -1, 6, 3, 36, 15, 10, 45, 28, 6, 630, ... (offset 0). Formula: 'It appears that a(2*n+3) = A000217(A082183(n+1)). - Michel Marcus, Sep 22 2025'. A082183(n) (offset 2): 'Smallest k > 0 such that T(n) + T(k) = T(m), for some m, T(i) being the triangular numbers, n > 1.' Claim: for every n >= 1, A386849(2n+3) = T(A082183(n+1)), where T(k) = k(k+1)/2.

## Context

With N = 2j+1 and t = T(k): N^2 + 8T(k) = 8(T(j) + T(k)) + 1, and an odd number 8u+1 is a square exactly when u is triangular. So the t's allowed for N = 2j+1 are exactly the T(k) with T(j) + T(k) triangular, and since T is increasing the least one is T(A082183(j)). Complete informal proof in the claude notes; checked by brute force on both definitions for 2n+3 <= 401 and by a factorization method for 2n+3 <= 20001. (At n = 0 both sides are 'no solution', which is why the claim starts at n = 1, matching A082183's offset 2.)

## Provenance

- Source: OEIS A386849 https://oeis.org/A386849
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, posed Sep 2025, a short complete argument (odd squares are 8T(m)+1); the Lean work is moving a least-element definition along k -> T(k).

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: scout by claude-opus-5-5: status `untried` -> `already-solved`. Informal proof in the Zenodo preprint https://doi.org/10.5281/zenodo.25439874 (2026-12-20, listed in https://github.com/mmcbratney/codebreaking-results MATHS.md), before this scout added it. No Lean proof known.
