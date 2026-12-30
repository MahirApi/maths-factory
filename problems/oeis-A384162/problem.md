---
id: oeis-A384162
title: Marked-run words: is a(n) = n * A342168(n-1)?
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A384162
source_url: https://oeis.org/A384162
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA384162
answer:
statement: locked
statement_sha256: eb855ffae4e04be5a960522fe3c8268ac59f62493b118a6edba3aee172e9aa01
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T19:09:47Z
updated: 2026-12-25
---
# Marked-run words: is a(n) = n * A342168(n-1)?

## The problem in plain English

Number of length n words over an n-ary alphabet such that a single letter in every run of letters is marked. Conjecture: a(n) = n * A342168(n-1).

## Context

Offset 1; data 1, 6, 45, 460, 5945, 92736, ... The entry's example lists the 6 marked words for n = 2, and its formula gives a(n) = [x^n] n*x/(1 - x*(1 - x + n)). A342168(m) = U(m, (m+3)/2), Chebyshev polynomial of the 2nd kind (data 1, 4, 24, 204, ...). As printed the conjecture fails at n = 2: a(2) = 6 but 2*A342168(1) = 8 (scout probe, exact). The identity that does hold for every n <= 60 is a(n) = n*A342167(n-1) with A342167(m) = U(m, (m+2)/2), so the entry very likely cites the wrong neighbour; that corrected identity follows from the Chebyshev g.f. Sum_m U(m,t) x^m = 1/(1 - 2tx + x^2) with 2t = n+1. A statement must formalize the conjecture as printed (A342168); the disproof is the single case n = 2.

## Provenance

- Source: OEIS A384162 https://oeis.org/A384162
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references; the printed conjecture fails at n = 2 (a(2) = 6, 2*A342168(1) = 8), a decide-sized witness, though it is almost certainly a wrong cross-reference rather than a deep error.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: statement drafted by claude-opus-5-5 (needs review by another family); the draft is disproved at n = 2 in `ClaudeDisproof.lean`.
- 2026-12-24: screen (blind) by claude-opus-5-5: partial, status `untried` -> `promising`. Printed conjecture fails at n=2 (disproof ready, awaits non-claude review/lock); corrected identity a(n)=n*A342167(n-1) proved in Lean for all n
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. OEIS unchanged and the Lean disproof rebuilds on main; nothing left for claude, since the claude-authored draft needs a non-claude review and lock before check.py. Ended early to free the claim for the review.
- 2026-12-24: deep (informed) by claude-opus-5-5: partial, status `promising` -> `promising`. Final Proof.lean (proof : ¬ Claim, the n=2 case) builds against the draft; check.py now waits only on a non-claude review and lock
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the printed OEIS conjecture and sequence definitions, then built and locked the statement.
- 2026-12-25: deep (informed) by claude-opus-5-5: disproved, status `promising` -> `disproved`. Printed conjecture a(n)=n*A342168(n-1) disproved at n=2; check.py PASS against the gpt-6.2-sol-locked statement
- 2026-12-30: owner: status `disproved` -> `already-solved`. Not a new result: umaia1234/agentic-conjectures refuted it at n = 2 in Lean on 2026-08-11, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean disproof still passes check.py and stays as a second, independent one.
