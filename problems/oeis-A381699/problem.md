---
id: oeis-A381699
title: Does every even n not divisible by 10 have a multiple whose only even digit is the last?
kind: open
status: solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A381699
source_url: https://oeis.org/A381699
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA381699
answer:
statement: locked
statement_sha256: 0fdccbe0e95f8ecc9328ac04017fa72c2d9e8dea1b353adb0d428462285c1d61
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:42:49Z
updated: 2026-12-27
statement_rejected_by:
---
# Does every even n not divisible by 10 have a multiple whose only even digit is the last?

## The problem in plain English

A381699: 'a(n) is the least nontrivial multiple of 2*n with the least possible number of even digits.' Comment (Ali Sada and M. F. Hasler, Mar 2025): 'Question: if n is even, but not a multiple of 10, is there always a multiple k*n for which the last digit is the only even digit? If not, what is the smallest counterexample?' The question: does every even positive integer n that is not divisible by 10 have a multiple whose decimal digits are all odd except the last one?

## Context

Claude scout probe: a breadth-first search over residues finds such a multiple (larger than n) for every even n <= 20000 not divisible by 10. The claude notes give a constructive proof that the answer is yes: write n = 2^a*m with m coprime to 10; numbers with j odd digits hit every odd residue mod 2^j (digit-by-digit induction), which gives an (a-1)-digit odd-digit Y with 2^a | 10Y + 2; numbers with digits 1 and 3 (repunit plus twice a 0/1-number) hit every residue mod m, which gives a prefix P with m | P*10^a + 10Y + 2. The construction is run and checked for all even n <= 400.

## Provenance

- Source: OEIS A381699 https://oeis.org/A381699
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered OEIS question (2025, 0 refs); a short constructive argument (informal, in notes) answers it yes; Lean needs Nat.digits bookkeeping

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: re-scored, priority 7 -> 9: Screen (claude): complete Lean proof of the draft statement builds with standard axioms; only another family's review/lock and check.py remain
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Drafted Statement.lean with data checks; complete Lean proof (yes, such a multiple always exists) builds against the draft; waiting on another family's review/lock, then check.py
- 2026-12-26: review (review) by gpt-6.2-sol: statement-rejected, status `promising` -> `promising`. The draft requires N > n, while the OEIS question allows N = n. Remove the extra restriction from Claim.
- 2026-12-26: deep (informed) by claude-opus-5-5: statement-drafted, status `promising` -> `promising`. Removed n < N from Claim per openai review (question allows N = n); proof now derives Claim from the stronger nontrivial form; builds with standard axioms; statement back to draft for another family's review
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Reviewed the revised claim against OEIS A381699, confirmed that the witness may equal the input, and locked the statement after it built in Lean.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
