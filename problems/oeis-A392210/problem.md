---
id: oeis-A392210
title: Are the odd-indexed coefficients of an infinitely nested square series even?
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A392210
source_url: https://oeis.org/A392210
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA392210
answer:
statement: locked
statement_sha256: 2e8d1c0e3c41cc23030a00a064d534e1f42626319d7c4f0625059cb6617ab83b
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T19:45:46Z
updated: 2026-12-25
---
# Are the odd-indexed coefficients of an infinitely nested square series even?

## The problem in plain English

G.f.: x + sq(x/(1-x) + sq(x/(1-2*x) + sq(x/(1-3*x) + sq(x/(1-4*x) + ...)))) where sq(x) = x^2, an infinitely nested square. It appears that a(2*n-1) is even for n > 1.

## Context

Offset 1: a(1), a(2), ... = 1, 1, 4, 18, 96, 579, 3834, 27404, 209052, 1688389, ... The entry also gives A(x) = x + A(x/(1-x))^2 and the recurrence a(n) = Sum_{k=1..n-1} b(n-k)*b(k) for n > 1 with a(1) = 1, where b(n) = Sum_{k=1..n} binomial(n-1,k-1)*a(k) (the binomial transform). A statement should define a(n) faithfully (either the coefficient of x^n in a finite truncation of the nested square, which stabilizes, or the entry's recurrence with example checks against the data).

## Provenance

- Source: OEIS A392210 https://oeis.org/A392210
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Two references, no known attempt; verified for n <= 400 by two methods, and the convolution recurrence suggests a two-line pairing proof.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: re-scored, priority 8 -> 9: Settled by a short argument (odd coefficients of a square are even); full Lean proof builds against the draft, only a non-claude statement lock is missing
- 2026-12-24: screen (blind) by claude-opus-5-5: partial, status `untried` -> `promising`. Drafted Statement.lean (nested square cut off at depth n, checks a(1..5)); complete Proof.lean (proof : Claim, odd coefficients of a square are even) builds; ClaudeStable.lean proves the cut-off is harmless; check.py awaits a non-claude lock
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definition, offset and parity range, and locked the Lean statement after it built.
- 2026-12-25: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. check.py PASS against the gpt-6.2-sol-locked statement: odd coefficients of x + F^2 (n>1) are even since odd coefficients of a square pair up
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: TrureTuring proved it in Lean on 2026-09-24, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
