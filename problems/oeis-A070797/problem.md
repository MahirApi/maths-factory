---
id: oeis-A070797
title: Reverse and Add! trajectory joins 108's: are the first differences always multiples of 9?
kind: open
status: solved
priority: 8
score_obscurity: 2
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A070797
source_url: https://oeis.org/A070797
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA070797
answer:
statement: locked
statement_sha256: 5327d07006f795d008b979ae6a0bd87c60ac9c2f9d7f1a6cda41009adff75468
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T20:39:21Z
updated: 2026-12-26
---
# Reverse and Add! trajectory joins 108's: are the first differences always multiples of 9?

## The problem in plain English

A070797: 'Integers n such that the Reverse and Add! trajectory of n joins the trajectory of 108.' Data: 108, 126, 144, 153, 162, 171, 180, 189, 207, 225, ... Example: 'The trajectory of 909 is part of the trajectory of 108; the trajectory of 126 joins the trajectory of 108 at 4069593 after 12 steps.' Comment (Robert Price, Oct 2019): 'It appears that the first differences of this sequence are always a multiple of 9.' With R(x) = x + (x with its decimal digits reversed), n is a term iff R^i(n) = R^j(108) for some i, j >= 0. The claim to settle: any two terms differ by a multiple of 9 (equivalently, as 108 is a term, every term is divisible by 9).

## Context

Expected answer: true. Reversal keeps the digits, so reverse(x) == x (mod 9) and R(x) == 2x (mod 9). If R^i(n) = R^j(108) then 2^i n == 2^j * 108 == 0 (mod 9), and 2 is invertible mod 9, so 9 | n. The sibling A070798 (trajectory of 111) carries the same kind of remark ('multiple of 3') and falls to the same argument (111 == 3 mod 9 gives 3 | n). Probe: R(x) == 2x (mod 9) for x < 10^6; terms below 2000 found by iteration.

## Provenance

- Source: OEIS A070797 https://oeis.org/A070797
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Two references; Robert Price's 'It appears' (2019) unproved on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list, aiXiv or GitHub code search; a one-line mod-9 invariant settles it (quick Lean target)

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 11); Statement.lean drafted (51 data terms with meeting indices, entry's example, by decide +kernel); complete Lean proof via the mod-9 invariant R(x) = 2x (mod 9) builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definition, offset, example, and first-difference claim. Lean built the statement and the lock was recorded.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
