---
id: oeis-A384233
title: Column 2 of A384233 is the odd prime powers
kind: open
status: already-solved
priority: 7
score_obscurity: 2
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A384233
source_url: https://oeis.org/A384233
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA384233
answer:
statement: locked
statement_sha256: f81d71b7d0c81998344a840f032e38941d81f4c3ee95773558b745ad8812788d
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T22:40:40Z
updated: 2026-12-26
---
# Column 2 of A384233 is the odd prime powers

## The problem in plain English

A384233: 'Square array read by upward antidiagonals: T(n,k) is the n-th number whose largest odd noncomposite divisor is its k-th divisor, n >= 1, k >= 1.' (Divisors are listed in increasing order; 'noncomposite' means 1 or a prime, A006005.) Formula section (Omar E. Pol, May 2025): 'Conjecture: T(n,2) = A061345(n).' A061345 is 'Powers of odd primes. Alternatively, 1 and the odd prime powers' with offset 0 (1, 3, 5, 7, 9, 11, 13, 17, ...), so the claim is that for every n >= 1, the n-th number whose largest odd noncomposite divisor is its 2nd divisor equals the n-th odd prime power p^e (p odd prime, e >= 1).

## Context

Omar E. Pol, created May 2025, 3 references; still marked 'Conjecture'. Checked for all numbers <= 300000 (column 2 there has exactly the 26134 odd prime powers <= 300000); the table data is reproduced. Complete informal proof in the claude notes: the 2nd divisor of m >= 2 is its smallest prime factor q; it is the largest odd noncomposite divisor iff q is odd and no larger odd prime divides m, i.e. iff m is a power of an odd prime. Equal predicates give equal n-th elements.

## Provenance

- Source: OEIS A384233 https://oeis.org/A384233
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Three references, open since 2025; true for all m <= 300000; a short argument (2nd divisor = least prime factor) settles it, and the Lean work is defining the k-th divisor and the n-th element of a set (Nat.nth).

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: re-scored, priority 6 -> 7: Complete Lean proof against the draft statement (builds, standard axioms); only a statement review/lock is missing
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (rank-based k-th divisor, 11 data checks) and a complete Lean proof (column 2 = odd prime powers, standard axioms); waits for a statement lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definitions, indices, and examples. Lean built the statement and the lock was recorded.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Freshness ok (still marked Conjecture on OEIS); check.py PASS on the existing proof against the locked statement: column 2 of A384233 is the odd prime powers
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: Left to Solve has a Lean proof from 2026-11-28, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
