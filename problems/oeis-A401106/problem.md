---
id: oeis-A401106
title: Does every odd composite c have an odd composite partner d != c with c + d a power of 2?
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A401106
source_url: https://oeis.org/A401106
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA401106
answer:
statement: locked
statement_sha256: f7a2b80dbff12fc062422ede50c5f7e3f197398075138d93cc0cdca53d9bbe7a
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-26
---
# Does every odd composite c have an odd composite partner d != c with c + d a power of 2?

## The problem in plain English

A401106: 'Number of unordered representations of 2^n as a sum of two distinct positive integers, each an odd composite number multiplied by a power of 2.' Comment (Ali Sada, Oct 2026): 'Question: Does every odd composite number c > 1 occur in at least one pair (c, d) of distinct odd composite numbers such that c + d is a power of 2?' So the question is whether, for every odd composite c, some odd composite d different from c makes c + d a power of 2.

## Context

Companion of A401105 (the same question for odd primes, whose answer is no; see problems/oeis-A401105). The claude scout found a short Fermat argument for 'yes': take m with 2^m >= c + 3 and an odd prime p dividing 2^m - c; then p divides d = 2^(m+p-1) - c, and d > p, d > c. Checked for c <= 10^6.

## Provenance

- Source: OEIS A401106 https://oeis.org/A401106
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered OEIS question from Oct 2026 (2 refs); a five-line Fermat argument answers it yes; Lean needs only Fermat's little theorem and divisibility

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Drafted Statement.lean; Fermat proof (d = 2^(m+p-1) - c) builds against the draft with standard axioms; check.py awaits a cross-family lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Confirmed the draft matches the OEIS question and locked it after the Lean build passed.
- 2026-12-26: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. check.py PASS, but aiXiv 2612.02337 (Malek with Codex, 2026-12-07) already proved it in Lean (theorem sada, with d > c) before we added it; ours is a second independent proof
