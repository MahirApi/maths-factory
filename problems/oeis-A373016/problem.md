---
id: oeis-A373016
title: Fixed points of the gap from 3n^2+2n to the next square are A007654
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A373016 (Claude H. R. Dequatre, May 20 2024)
source_url: https://oeis.org/A373016
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA373016
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-30
---
# Fixed points of the gap from 3n^2+2n to the next square are A007654

## The problem in plain English

A373016(n), for n >= 1, is the least positive integer k such that 3n^2 + 2n + k is a perfect square. The entry's comment says the fixed points (n with a(n) = n) begin 3, 48, 675, 9408, ... and 'appear to be the positive terms of A007654'. A007654 is 'Numbers k such that the standard deviation of 1,...,k is an integer' (the sample standard deviation, variance k(k+1)/12; data 0, 3, 48, 675, 9408, ...). Claim: for every n >= 1, a(n) = n if and only if n is a positive term of A007654, i.e. the sample standard deviation of 1,...,n is an integer.

## Context

Probe (experiments/oeis-A373016/claude/probe.py): a(n) matches the OEIS data for n = 1..72 and a brute-force search for n <= 3000; the fixed points for n <= 10^6 are exactly 3, 48, 675, 9408, 131043, which are exactly the k <= 10^6 with k(k+1)/12 a square (sample variance computed literally with fractions for k <= 2000). Informal proof by the scout: a(n) = n iff 3n^2+3n = m^2 is a square and no square lies strictly between 3n^2+2n and m^2; the latter is automatic since (m-1)^2 = m^2 - 2m + 1 <= 3n^2 + 2n iff n + 1 <= 2m, true. And 3n(n+1) = m^2 iff 3 | m and n(n+1) = 3t^2, and t is even since n(n+1) is even, so iff n(n+1)/12 is a square. The Lean statement should define a(n) with Nat.find (least k >= 1) and A007654 literally as the sample variance (1/(n-1)) * sum_{i=1}^n (i - (n+1)/2)^2 being the square of a natural number (in Q), for n >= 2; note n = 1 is not a fixed point (a(1) = 4). Freshness: OEIS history (edits up to Dec 13 2026 by Robert Israel / Hugo Pfoertner) leaves the 'appear' comment unproved; A007654's page has no mention of A373016; Left to Solve page and statements/oeis-a373016.lean both 404; web and OpenAlex searches found nothing.

## Provenance

- Source: OEIS A373016 (Claude H. R. Dequatre, May 20 2024) https://oeis.org/A373016
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: OEIS 'appear' comment with no references and no Left to Solve file; an elementary three-line argument settles it and the Lean proof needs only Nat.find and nlinarith-style algebra.

## Status history

- 2026-12-30: added, status `untried`.
- 2026-12-30: freshness check: GitHub code search for A373016 found nothing outside the factory.
- 2026-12-30: screen (blind) by MahirApi / claude-opus-5-5: already-solved, status `untried` -> `already-solved`. Already solved before this problem was added. IvanGrigin/oeis-lean-proofs (oeis-b10/lean/A373016.lean, commit 2fae300 dated 2026-11-29) proves `oeis_A373016_fixed`: for k>=1, a(k)=k iff the sample variance of 1..k is the square of a natural number (k≠1). The definitions match the claim: a via Nat.find, the variance as a sum over Q. The file has no sorry, axiom or native_decide; I did not compile it. The earlier GitHub freshness search missed this repository. No Statement.lean or Proof.lean was written.
