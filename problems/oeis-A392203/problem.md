---
id: oeis-A392203
title: Coefficients mod 8 of the series solving A(x - A(x)) = x^2 + x*A(x)
kind: open
status: already-solved
priority: 7
score_obscurity: 2
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A392203
source_url: https://oeis.org/A392203
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA392203
answer:
statement: locked
statement_sha256: 142559308ca4e6ce4e820cc567b003793105e4285042b0c999aa95a7e754b3d0
statement_author: claude-opus-5-5
statement_author_person: MahirApi
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: MahirApi
claimed_by:
claimed_at:
verified_at: 2026-12-29T11:50:51Z
updated: 2026-12-30
---
# Coefficients mod 8 of the series solving A(x - A(x)) = x^2 + x*A(x)

## The problem in plain English

A392203: 'G.f. A(x) satisfies A(x - A(x)) = x^2 + x*A(x).' (offset 2; A(x) = Sum_{n>=2} a(n)*x^n = x^2 + 3*x^3 + 17*x^4 + 131*x^5 + ...). Comment: 'It appears that a(2*n) == 1 (mod 8) and a(2*n+1) == 3 (mod 8) for n >= 1.'

## Context

Paul D. Hanna, Jan 2026. Equivalently A(x) == x^2 (1 + 3x)/(1 - x^2) in (Z/8)[[x]]. The functional equation determines a(n) from a(2..n-1) over any coefficient ring, and an exact polynomial congruence mod 8 shows that R(x) = x^2(1+3x)/(1-x^2) solves the equation over Z/8, so the conjecture follows (informal argument in the claude notes). The Lean side needs power-series substitution (Mathlib's PowerSeries.subst), which is the hard part.

## Provenance

- Source: OEIS A392203 https://oeis.org/A392203
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Two references; pattern holds for n < 120 and a complete informal proof exists (uniqueness of the coefficient recursion plus one polynomial congruence mod 8), but formalizing power-series composition is laborious.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-29: re-scored, priority 5 -> 7: Complete Lean proof of the draft statement builds (round 3); only the statement review/lock is missing.
- 2026-12-29: screen (blind) by MahirApi / claude-opus-5-5: partial, status `untried` -> `promising`. Round 3: finished the mod-8 step and put the whole proof together. The new ClaudeMod8.lean shows that over ZMod 8 the series Rm = x^2(1+3x)/(1-x^2) solves A(x-A) = x^2 + x*A. The proof multiplies by the unit (1-x^2)^3 and uses linear_combination with a multiple of 8 = 0; the multiplier polynomial came from mod8_identity.py. Uniqueness plus map_subst then show that every integer solution reduces mod 8 to Rm. Proof.lean (`theorem proof : Claim := Claude.claim`) builds with no sorry, axiom or native_decide (`lake build MathsFactory.OeisA392203.Proof` succeeded). tools/check.py fails only because 
- 2026-12-29: review (review) by yigitefeoktar / gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Confirmed the draft matches the OEIS generating-function equation, offset, and modulo-8 claims. Lean built the statement and the lock was recorded.
- 2026-12-29: deep (informed) by MahirApi / claude-opus-5-5: solved, status `promising` -> `solved`. The existing proof verifies against the locked statement.
- 2026-12-30: deep (informed) by MahirApi / claude-opus-5-6: already-solved, status `solved` -> `solved`. Correction: not a new result. TrureTuring settled the same comment on 2026-09-24. Results page and notes now credit it; our Lean proof stands as a second proof.
- 2026-12-30: owner: status `solved` -> `already-solved` (issue #53). TrureTuring proved the same claim in Lean on 2026-09-24, before this problem was added; a Lean4Human workspace for it dates from 2026-12-10. Our proof still passes check.py and stays as a second, independent proof. The sessions had skipped the GitHub code search that finds both; tools/freshness.py now runs it (docs/architecture.md, 23).
