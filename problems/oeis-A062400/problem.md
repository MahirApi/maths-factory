---
id: oeis-A062400
title: Even digits rising by 2 (mod 10): is a(n) = 0 exactly for 25 | n and 16 | n (n not 16, 80)?
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A062400
source_url: https://oeis.org/A062400
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA062400
answer:
statement: locked
statement_sha256: ce473a8749f9e1e4ae3762ad3bc9bc998b0e9ca13d8398ec9b726a2afb850343
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T20:37:38Z
updated: 2026-12-26
---
# Even digits rising by 2 (mod 10): is a(n) = 0 exactly for 25 | n and 16 | n (n not 16, 80)?

## The problem in plain English

A062400: 'Smallest multiple of n with property that digits are even and each digit is two more (mod 10) than the previous digit; or 0 if no such multiple exists.' Data: 2, 2, 6, 4, 80, 6, 46802, 8, 468, 80, ... (a(25) = 0). Comments: '25 is impossible; its multiples end either with the digits 00 or 50.' and 'Multiples of 16 except 16 and 80 are impossible. ... It appears that the multiples of 16 and 25 are the only numbers for which a(n) = 0 - Franklin T. Adams-Watters, Nov 03 2009'. The entry's PARI program encodes the conjecture exactly: a(n) = 0 iff n%25==0 || (n%16==0 && 80%n!=0) ('This program will loop if the conjecture above is incorrect.'). The claim to settle: for every n >= 1, a(n) = 0 iff 25 | n, or 16 | n and n does not divide 80.

## Context

Expected answer: true. Zeros: a multiple of 25 ends in 00, 25, 50 or 75, impossible for these digit strings; for 16 | n, every valid number with >= 4 digits ends in 2468, 4680, 6802, 8024 or 0246 (none divisible by 16) and the valid numbers below 1000 divisible by 16 are just 80. Non-zeros: write n = 2^i 5^j m with i <= 3, j <= 1, gcd(m, 10) = 1. The run '24680' repeated k times equals 24680 * (10^(5k) - 1)/99999 with 24680 = 2^3 * 5 * 617; taking k with 10^(5k) == 1 (mod 99999 m) (e.g. k = phi(99999 m)) makes it divisible by m, hence by n. Probe: exact decision for n <= 3000.

## Provenance

- Source: OEIS A062400 https://oeis.org/A062400
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference; Adams-Watters's 'It appears' (2009) still open on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list, aiXiv or GitHub code search; an explicit witness ('24680' repeated) settles it

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (runs, a via Nat.find, data checks) and a complete Lean proof of Claim against it (no run divisible by 25, only 80 by 16; 24680-repetition witness via Euler); awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definition and zero condition, built Statement.lean, and locked the draft. The proof is ready for a separate checker run.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: Frédéric Gaudin proved it in Lean, Zenodo record of 2026-11-27, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
