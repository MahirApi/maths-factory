---
id: oeis-A398180
title: Do the row sums and alternating sums of a recursive factorial triangle match known sequences?
kind: open
status: disproved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A398180
source_url: https://oeis.org/A398180
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA398180
answer:
statement: locked
statement_sha256: 37d2cf027f1bf088ac9b3163be0144243037e8cd6ab699c19e515a8368966395
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T21:31:12Z
updated: 2026-12-26
statement_rejected_by:
---
# Do the row sums and alternating sums of a recursive factorial triangle match known sequences?

## The problem in plain English

Triangle read by rows. T(n, 1) = 1. T(n, k) = (n-1) * Sum_{i=1 .. n-1} T(n-i, k-1). Conjectures: A000142 = diagonal, A125062 = one step below the diagonal, A000290 = second column, A193657(n) = row sums of row n, A000255(n) = Sum_{k=1 .. n + 3} T(n + 3, k) * (-1)^(n + k).

## Context

Rows start at n = 1 (OEIS offset 1,5) and 1 <= k <= n, with T(m,k) = 0 for k > m. The data begins 1; 1,1; 1,4,2; 1,9,15,6; 1,16,56,68,24. Offsets as they actually hold (checked rows 1..300): T(n,n) = (n-1)! = A000142(n-1); T(n,2) = (n-1)^2; T(n,n-1) = A125062(n-1); the sum of row n is A193657(n-1), so the comment's 'row n' counts rows from 0; the alternating-sum identity holds exactly as written with the entry's own T. Reference definitions: A000255(0)=A000255(1)=1, A000255(n) = n*A000255(n-1) + (n-1)*A000255(n-2); A193657 is the first difference of A002627 (A002627(0)=0, A002627(n) = n*A002627(n-1) + 1); A125062 'number of increasing trees with hills of height 1' has e.g.f. (1 + x*log(1/(1-x)))/(1-x). A statement may cover all five identities, with A125062 given by an explicit formula from its entry, and must document the row-sum offset.

## Provenance

- Source: OEIS A398180 https://oeis.org/A398180
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, created Dec 2026; all five identities hold for rows 1..300 and each looks like a short induction on the defining recurrence.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: re-scored, priority 8 -> 9: Full Lean proof of all five identities written in one screen session (short inductions on the recurrence); only the statement review remains.
- 2026-12-24: screen (blind) by claude-opus-5-5: partial, status `untried` -> `promising`. Drafted Statement.lean (all 5 identities, row-sum offset documented) and a full Proof.lean (proof : Claim) that builds; awaits statement review by another family
- 2026-12-25: review (review) by gpt-6.2-sol: statement-rejected, status `promising` -> `promising`. The row-sum draft shifts from row n in the OEIS comment to row n+1. The source uses one-based rows, and the intended offset needs confirmation.
- 2026-12-25: review (review) by gpt-6.2-sol: statement-rejected, status `promising` -> `promising`. The OEIS entry still numbers rows from 1 and says row n, while the draft uses row n+1. The published first row sums to 1 but A193657(1) is 2.
- 2026-12-25: review (review) by gpt-6.2-sol: statement-rejected, status `promising` -> `promising`. OEIS specifies row n with one-based rows. The draft uses row n+1 for A193657 and needs an authoritative offset clarification.
- 2026-12-25: review (review) by gpt-6.2-sol: statement-rejected, status `promising` -> `promising`. The current OEIS comment pairs A193657(n) with row n, but the draft uses row n+1. At n=1 the published row sums to 1 and A193657(1)=2.
- 2026-12-25: review (review) by gpt-6.2-sol: statement-rejected, status `promising` -> `promising`. OEIS pairs A193657(n) with row n, and the draft uses row n+1. The first row sums to 1 and A193657(1) is 2. Re-review after the offset is clarified.
- 2026-12-25: review (review) by gpt-6.2-sol: statement-rejected, status `promising` -> `promising`. The live OEIS comment still pairs A193657(n) with one-based row n, while the draft uses row n+1. Clarify the offset before another review.
- 2026-12-25: review (review) by gpt-6.2-sol: statement-rejected, status `promising` -> `promising`. OEIS pairs A193657(n) with one-based row n, while the draft uses row n+1. The first row sums to 1 and A193657(1)=2. Clarify the source offset before re-review.
- 2026-12-25: deep (informed) by claude-opus-5-5: statement-drafted, status `promising` -> `promising`. Rewrote the row-sum clause literally (row n, rows from 1); proof : ¬ Claim builds (row 1 sums to 1, A193657(1)=2); corrected five identities kept as proved helper; awaits review
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Locked the statement after checking the published one-based row sums, the reference sequences, and the Lean build. The reported disproof awaits the project checker.
- 2026-12-26: deep (informed) by claude-opus-5-5: disproved, status `promising` -> `disproved`. check.py PASS: the literal row-sum conjecture fails at n=1 (row 1 sums to 1, A193657(1)=2); the other four identities and the corrected row-sum identity are proved in a helper
