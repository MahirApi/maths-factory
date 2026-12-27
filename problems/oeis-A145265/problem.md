---
id: oeis-A145265
title: A145265: are the n with a tail sum of floor(n/j) equal to n exactly 0,1,4,5,8,15 mod 18?
kind: open
status: solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A145265
source_url: https://oeis.org/A145265
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA145265
answer:
statement: locked
statement_sha256: 2daf6b6ae43a7714f34a0a9d977fdabeb2c0f9cf53f1b4e00e0a87cc27aae4ff
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:18:51Z
updated: 2026-12-27
---
# A145265: are the n with a tail sum of floor(n/j) equal to n exactly 0,1,4,5,8,15 mod 18?

## The problem in plain English

A145265: 'A positive integer n is included if there exists a positive integer m such that Sum_{k>=0} floor(n/(m+k)) = n.' Data: 1, 4, 5, 8, 15, 18, 19, 22, 23, 26, 33, 36, ... Comment (Leroy Quet, Oct 31 2008): 'Does this sequence contain all of those and only those, positive integers that are congruent to 0, 1, 4, 5, 8, 15 (mod 18)?' (Bryce Herdt, Nov 2008: 'It appears that the terms are precisely those congruent to 0, 1, 4, 5, 8, or 15 modulo 18.' The complement A145266 asks the matching question for the other twelve classes.) The claim to settle: for every n >= 1, such an m exists if and only if n mod 18 is in {0, 1, 4, 5, 8, 15}.

## Context

Expected answer: yes. T(m) = Sum_{j=m..n} floor(n/j) strictly decreases in m. With n = 6q + r, n - T(floor(n/3)+1) = 2*floor(n/3) - floor(n/2) = q + delta_r, delta = 0, 0, -1, 1, 0, 0 for r = 0..5; this is >= 1 and <= 3*(floor(n/3) - floor(n/4)) for n >= 24, so the crossing of n lies in the block where floor(n/j) = 3, where T steps by 3. Hence n is hit iff 3 | q + delta_r, which is exactly n mod 18 in {0, 1, 4, 5, 8, 15}; n < 24 by direct check. Probe: n <= 2*10^6.

## Provenance

- Source: OEIS A145265 https://oeis.org/A145265
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, Leroy Quet's 2008 question (also asked on rec.puzzles, no proof given) still open on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch, aiXiv or in GitHub proof repos (sequencelib/oeis-atp only hold synthesized programs); an elementary block-sum argument settles it.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 11); statement drafted (data checked by decide +kernel); full Lean proof that the terms are exactly n = 0,1,4,5,8,15 mod 18 builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Draft matches the OEIS definition and all six residue classes; Lean built the statement and examples, and the statement was locked.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
