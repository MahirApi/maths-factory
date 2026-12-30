---
id: oeis-A391636
title: Fixed points of A088116 are only 36*10^j and 1314*10^j
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A391636
source_url: https://oeis.org/A391636
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA391636
answer:
statement: locked
statement_sha256: 727fd33ced085ae9c3b80be1cd55d15d953ab51141daff45b83dd97b1dbf16fe
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T21:35:35Z
updated: 2026-12-26
---
# Fixed points of A088116 are only 36*10^j and 1314*10^j

## The problem in plain English

A391636: 'Integers k such that the sum of the products of each digit of k and the number obtained by removing that digit is equal to k.' (equivalently A088116(k) = k). Comments: '36*10^j and 1314*10^j are terms for all j >= 0' and 'Are there any terms that are not of the form 36*10^j or 1314*10^j, with j >= 0?' (Gonzalo Martinez, Jan 2026); 'There are no terms of other form below 10^25. - Max Alekseyev, Jul 27 2026'. The claim to settle: every term is 36*10^j or 1314*10^j.

## Context

0 references; A088116 (the digit function) has a 2019 comment by Stephane Rezel with the same two families up to 10^10. Probe (experiments/oeis-A391636/claude/automaton.py, under 1 s): A088116(k) = sum_{i<j} d_i d_j (10^(j-1) + 10^i), so A088116(k) = k iff sum_j d_j 10^j (10 - P_j - 10 Q_j) = 0 (P_j, Q_j = digit sums below and above position j). The top digit forces the digit sum S <= 19; for fixed S the equation is a finite carry automaton read from the bottom digit, which has no cycles and accepts exactly 36 and 1314. So the answer is no other terms (complete computer proof, informal). Lean needs Nat.digits bookkeeping plus a verified automaton check.

## Provenance

- Source: OEIS A391636 https://oeis.org/A391636
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Open since Jan 2026 (0 refs, searched to 10^25); a finite carry automaton over digits proves the two families are all, so it needs a Lean formalization of a finite check

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-26: re-scored, priority 7 -> 9: Complete Lean proof against the draft builds (carry automaton + kernel-checked search over digit sums <= 19); only cross-family review and lock remain
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (A088116 data, fixed points <2000 checked) and a complete Lean proof against the draft (carry automaton from the bottom digit, digit sum <= 19, kernel search finds only 36 and 1314); needs cross-family review and lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS digit-deletion definition, positive domain and both families. The statement and examples built in Lean, and the statement is locked.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. check.py PASS: positive fixed points of A088116 are exactly 36*10^j and 1314*10^j (carry automaton, digit sum <= 19, kernel search)
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: Mingxuan Wang published a proof on Zenodo on 2026-12-19, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
