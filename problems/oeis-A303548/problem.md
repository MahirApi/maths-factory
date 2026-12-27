---
id: oeis-A303548
title: A303548: does a(2n) = 2a(n) for the Hamming-weight distance sum?
kind: open
status: solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A303548
source_url: https://oeis.org/A303548
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA303548
answer:
statement: locked
statement_sha256: cb077bcc31e42bd5f8cf53aa4652dcf0b91478c3193927022984bfd04c83b628
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:45:19Z
updated: 2026-12-27
---
# A303548: does a(2n) = 2a(n) for the Hamming-weight distance sum?

## The problem in plain English

A303548: 'For any n > 0 and h > 0, let d_h(n) be the distance from n to the nearest number with Hamming weight at most h; a(n) = Sum_{i > 0} d_i(n).' (Hamming weight = number of 1s in binary, A000120; the sum is finite because d_h(n) = 0 for h >= A000120(n).) Offset 1. Data: 0, 0, 1, 0, 1, 2, 2, 0, 1, 2, 4, 4, ... Formula on the page (Remy Sigrist, Apr 2018): 'Apparently, a(2 * n) = 2 * a(n).' The claim to settle: a(2n) = 2a(n) for every n >= 1.

## Context

Expected answer: true, and in fact d_h(2n) = 2 d_h(n) for every h. Doubling a witness for n gives one for 2n, so d_h(2n) <= 2 d_h(n). Conversely a nearest witness m for 2n can be taken even: if m is odd and m < 2n then m+1 <= 2n and popcount(m+1) <= popcount(m); if m is odd and m > 2n then m-1 >= 2n and popcount(m-1) = popcount(m)-1; either way a strictly closer witness exists. So m = 2m' with popcount(m') <= h and d_h(2n) = 2|n - m'| >= 2 d_h(n). Probe: checked for n <= 10^6.

## Provenance

- Source: OEIS A303548 https://oeis.org/A303548
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, an 'Apparently' formula from 2018 with no proof on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch, aiXiv or in GitHub proof repos; a parity argument settles it, and the Lean side needs only popcount and a minimum.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: re-scored, priority 7 -> 8: Screen 2026-12-26: complete Lean proof (d_h(2n) = 2 d_h(n) by parity) builds against the draft statement; only the cross-family review/lock remains.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Statement.lean drafted (78 data terms checked by decide); complete Lean proof of a(2n)=2a(n) builds against the draft, awaiting cross-family review
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. The draft matches the OEIS definitions, formula, offsets, and examples. Lean built it and the review locked the statement.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
