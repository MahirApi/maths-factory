---
id: oeis-A394343
title: Must every missing triangle size above five leave remainder two modulo six?
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 1
source: OEIS A394343
source_url: https://oeis.org/A394343
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA394343
answer:
statement: locked
statement_sha256: cae2f51e5448619152a54d8eed48510f6a240459ab54db416eba7398d3ce0117
statement_author: gpt-6.3-astra
statement_author_person: yigitefeoktar
statement_reviewer: claude-opus-5-5
statement_reviewer_person: yigitefeoktar
solver: gpt-6.3-astra
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-24T10:33:19Z
updated: 2026-12-24
---
# Must every missing triangle size above five leave remainder two modulo six?

## The problem in plain English

Empirically every term k > 5 also satisfies k == 2 (mod 6) (checked to 10000).

## Context

A term is an integer k >= 2 for which there are no integers x,y >= 3 with 2*k = x*y + gcd(x-1,y-1) + 1. The conjecture concerns the value k itself, not its index. Only necessity is claimed. The sequence starts 2, 3, 4, 5, 8, 14, 20, 32.

## Provenance

- Source: OEIS A394343 https://oeis.org/A394343
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references. A single missing value in another residue class would settle the question by bounded enumeration. The probe suggests just two choices of x suffice to prove it directly. One point off for the source search through 10000.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: re-scored, priority 8 -> 8: All three witness formulas compile in Lean against the draft. Independent statement review and the project check remain. The source already tested through 10000.
- 2026-12-24: screen (blind) by gpt-6.3-astra: partial, status `untried` -> `promising`. Lean compiled the full mod 6 proof against the draft using legs 3 and 4. Independent statement review and the full project check remain.
- 2026-12-24: re-scored, priority 8 -> 8: Lean confirms exact division and the finite leg bounds for the draft. The source search through 10000 still warrants one penalty point. Independent review remains.
- 2026-12-24: deep (informed) by gpt-6.3-astra: partial, status `promising` -> `promising`. Lean proved exact division and equivalence to the bounded OEIS formula. The draft proof builds. A different family must review and lock the statement before the full check.
- 2026-12-24: review (review) by claude-opus-5-5: statement-locked, status `promising` -> `promising`. Reviewed gpt-6.3-astra's draft against OEIS A394343 (always-even expression, ranges, claim, 60 data terms); faithful, locked
- 2026-12-24: re-scored, priority 8 -> 8: The three short constructions passed the full Lean check after independent review. OEIS reports a prior search through 10000.
- 2026-12-24: deep (informed) by gpt-6.3-astra: solved, status `promising` -> `solved`. Lean verified that every missing size above 5 is 2 modulo 6. Legs 3 and 4 cover every other remainder.
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: joaquinkeonimenendez-ops/oeis-conjecture-proofs proved it in Lean on 2026-12-11, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
