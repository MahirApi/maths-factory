---
id: oeis-A384337
title: Is any k with k | m^3+1 and m | k^3+1 for some m > k divisible by 4?
kind: open
status: solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A384337
source_url: https://oeis.org/A384337
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA384337
answer:
statement: locked
statement_sha256: dee055c5f697df00eca76b017f8d13f6bfc0a74c11063b7e29e6ec3147e467d4
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:43:40Z
updated: 2026-12-27
---
# Is any k with k | m^3+1 and m | k^3+1 for some m > k divisible by 4?

## The problem in plain English

A384337: 'Numbers k such that there exists m > k with k | m^3 + 1 and m | k^3 + 1.' Comment (Robert Israel, entry author, 2025): 'Are there any terms divisible by 4?' The question: is there a positive integer k divisible by 4 for which some integer m > k satisfies k | m^3 + 1 and m | k^3 + 1?

## Context

No term of the 950-term b-file (up to 56088989) and no term up to 30000 (claude probe, which also lists all partners m) is divisible by 4 or congruent to 7 mod 8. The claude scout notes give a short Jacobi-symbol proof that the answer is no: if 4 | k then 2^e || k with e >= 2 forces m == -1 (mod 2^e), m | k^3+1 gives (-k/m) = 1 so (k/m) = -1, while k | m^3+1 gives (-m/u) = 1 for the odd part u of k, and quadratic reciprocity then gives (u/m) = 1 and (2^e/m) = 1, so (k/m) = 1, a contradiction. The same argument rules out k == 7 (mod 8). Mathlib has the Jacobi symbol with quadratic reciprocity (jacobiSym).

## Provenance

- Source: OEIS A384337 https://oeis.org/A384337
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered OEIS question (2025, 0 refs); a short quadratic-reciprocity argument (informal, in notes) answers it no, and Mathlib has jacobiSym with reciprocity

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: re-scored, priority 7 -> 9: Full Lean proof (Jacobi symbol + reciprocity) builds against the draft statement; only the cross-family statement review remains
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Drafted Statement.lean (no term of A384337 is divisible by 4) and a complete Jacobi-symbol/reciprocity Lean proof that builds with standard axioms; check.py waits only on another family's statement lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definition and divisibility question, checked examples, and built and locked the Lean statement.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
