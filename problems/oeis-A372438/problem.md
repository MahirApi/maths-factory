---
id: oeis-A372438
title: Least binary index = greatest prime index: any squarefree term > 6?
kind: open
status: solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A372438
source_url: https://oeis.org/A372438
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA372438
answer:
statement: locked
statement_sha256: 847744af07fa3f27234eabcf336418a509a1189d5846f4988f54b90aac6b8666
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:38:24Z
updated: 2026-12-27
---
# Least binary index = greatest prime index: any squarefree term > 6?

## The problem in plain English

A372438: 'Least binary index equals greatest prime index.' A binary index of n is a position of a 1 in its reversed binary expansion (least one = A001511(n) = 1 + 2-adic valuation), and the greatest prime index is A061395(n) = pi(largest prime factor of n). Formula on the page: A001511(a(n)) = A061395(a(n)). Data: 6, 18, 20, 54, 56, 60, 100, ... Comment (Gus Wiseman, May 2024): 'Are there any squarefree terms > 6?' The claim to settle: every squarefree n with A001511(n) = A061395(n) equals 6 (so the answer is no).

## Context

Expected answer: no. For squarefree n the 2-adic valuation is 0 or 1, so the least binary index is 1 or 2; the greatest prime index must then be 1 or 2, i.e. the largest prime factor is 2 or 3, leaving n in {2, 3, 6}; only 6 qualifies. Probe: all 617 terms up to 10^6, only squarefree one is 6.

## Provenance

- Source: OEIS A372438 https://oeis.org/A372438
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, author's open question (Wiseman, 2024) with no answer on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; a three-line case analysis answers it, so it is a quick Lean exercise once the statement is reviewed.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: re-scored, priority 8 -> 9: Screen (claude): complete Lean proof of the draft statement builds with standard axioms; only another family's review/lock and check.py remain
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (data checks to 300 by decide) and a complete Lean proof that no squarefree term exceeds 6 (builds, standard axioms); waiting on another family's review/lock, then check.py
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Compared the draft with OEIS A372438 and confirmed the indices, cutoff, and examples. Lean compiled the statement and the review locked it. Proof verification is next.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
