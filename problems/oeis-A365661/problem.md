---
id: oeis-A365661
title: Strict partitions with a sub-sum k: only two zeros in the triangle?
kind: open
status: solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A365661
source_url: https://oeis.org/A365661
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA365661
answer:
statement: locked
statement_sha256: f6a9972e013c9dd773596d519ccdd2c8d9060a6b95adbc384cb40bffbfe360bb
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:35:34Z
updated: 2026-12-27
---
# Strict partitions with a sub-sum k: only two zeros in the triangle?

## The problem in plain English

A365661: 'Triangle read by rows where T(n,k) is the number of strict integer partitions of n with a submultiset summing to k.' Rows n >= 0, columns 0 <= k <= n; data 1, 1, 1, 1, 0, 1, 2, 1, 1, 2, 2, 1, 0, 1, 2, ... (row 2 is 1, 0, 1 and row 4 is 2, 1, 0, 1, 2). Comment (Gus Wiseman, Sep 2023): 'Are there only two zeros in the whole triangle?' The two zeros in the data are T(2,1) and T(4,2). The question: is T(n,k) > 0 for every 0 <= k <= n except (n,k) = (2,1) and (4,2)?

## Context

Expected answer: yes, by explicit witnesses: {n} for k = 0 or k = n; {k, n-k} when 0 < k < n and 2k != n; {k, k-1, 1} when n = 2k with k >= 3. The zeros at (2,1) and (4,2) are checked by listing the strict partitions of 2 and 4. Claude notes have the argument; probe checks rows up to 45 against the definition.

## Provenance

- Source: OEIS A365661 https://oeis.org/A365661
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, open question by the author (Wiseman, 2023) with no answer on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; three explicit families of witnesses settle it, so the Lean proof is short once the statement is written.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 11); statement drafted (Finset encoding, data rows 0..7 by decide); full Lean proof builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Definitions, triangle bounds and first 36 entries match OEIS. Lean built the statement and the lock was recorded.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
