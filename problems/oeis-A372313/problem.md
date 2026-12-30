---
id: oeis-A372313
title: Rows of A372313 that start at 33 mod 100 stay at 33 mod 100
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A372313
source_url: https://oeis.org/A372313
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA372313
answer:
statement: locked
statement_sha256: e05dd9d01c6e4738497805fdc7b519198cbbd69d260fbdf9da65377867f8ca68
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T19:03:10Z
updated: 2026-12-25
---
# Rows of A372313 that start at 33 mod 100 stay at 33 mod 100

## The problem in plain English

A372313: 'Table read by antidiagonals: A(n,1) = 2n-1, and for k > 1, A(n,k) = A372289(A(n,k-1)+A(n,1)).' Here A372289(m) = m*2^e + (4^e - 1)/3, where e is the 2-adic valuation of m. Comment (Ali Sada, 2024): 'Conjecture: if A(n,1) is congruent to 33 (mod 100), then all terms on the n-th row are congruent to 33 (mod 100).' So the claim is: for every n >= 1 with 2n-1 == 33 (mod 100) and every k >= 1, A(n,k) == 33 (mod 100).

## Context

Ali Sada, entry created May 2024, 0 references; the conjecture is the only comment and is still unresolved in the entry. Checked for all 1000 rows n <= 50000 with n == 17 (mod 50) and columns k <= 200. Complete informal proof in the claude notes: if x == c == 33 (mod 100) then x + c == 66 (mod 100), so x + c == 2 (mod 4), its 2-adic valuation is 1, and A372289(x + c) = 2(x + c) + 1 == 133 == 33 (mod 100); induction on k. 33 is the only residue mod 100 with this property.

## Provenance

- Source: OEIS A372313 https://oeis.org/A372313
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, open since 2024; true for 1000 rows x 200 columns; a two-line induction (x + c == 2 mod 4, so A372289 doubles and adds 1) proves it, and the Lean proof needs only the 2-adic valuation of a number == 2 mod 4.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: re-scored, priority 8 -> 9: Complete Lean proof already builds (one induction, valuation of a 2 mod 4 number); only the statement lock is missing
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (55 data terms by decide +kernel) and a complete Lean proof (sum is 2 mod 4, so A372289 doubles and adds 1); waits for a statement lock
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS recurrence, index ranges, and conjecture. The Lean statement built and was locked.
- 2026-12-25: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. check.py PASS on locked statement; noted 2024 informal remarks (Ryde, Scheuerle) in OEIS edit history; also proved Ryde's general-modulus version in ClaudeGeneral.lean
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: Left to Solve had a Lean proof by 2026-12-14, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
