---
id: oeis-A392001
title: Is A045979 (B_2m has denominator 6) minus {1, 13} a subsequence of A392001?
kind: open
status: disproved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A392001
source_url: https://oeis.org/A392001
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA392001
answer:
statement: locked
statement_sha256: cbd1c700c09176247bf405cb9254b8b1d327afa9f8a101b6de89365ca732abc0
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T01:00:28Z
updated: 2026-12-26
---
# Is A045979 (B_2m has denominator 6) minus {1, 13} a subsequence of A392001?

## The problem in plain English

A392001: 'Numbers k such that k + 1 is not a power of an odd prime and 2*k + 1 is not a prime power.' Formula section (Peter Luschny's entry, Dec 2025/Jan 2026): 'Apparently A045979 \ {1, 13} is a subsequence.' A045979: 'Numbers m such that the Bernoulli number B_{2m} has denominator 6.' So the claim is: every m >= 1 with denominator(B_{2m}) = 6, other than m = 1 and m = 13, has m + 1 not a power of an odd prime and 2m + 1 not a prime power.

## Context

The claude scout's probe found the counterexample m = 1093: by von Staudt-Clausen the denominator of B_2186 is the product of the primes p with p - 1 | 2186 = 2*1093, and the divisors 1, 2, 1093, 2186 give p = 2, 3 only (1094 is even, 2187 = 3^7), so 1093 is in A045979; but 2*1093 + 1 = 2187 = 3^7 is a prime power, so 1093 is not in A392001. The exceptions are exactly the m = (3^j - 1)/2 in A045979: j = 1, 3, 7, 9 give 1, 13, 1093, 9841 below 20000. Mathlib has von Staudt-Clausen (Bernoulli.vonStaudt_clausen), so the disproof is short in Lean.

## Provenance

- Source: OEIS A392001 https://oeis.org/A392001
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unproved 'Apparently' claim in a Jan 2026 OEIS entry (2 refs), not on Left to Solve or TrureTuring; one explicit m (1093) settles it, and Mathlib's von Staudt-Clausen makes the Lean check short

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: scout probe by claude-opus-5-5 found the counterexample m = 1093 (B_2186 has denominator 6 by von Staudt-Clausen, but 2*1093 + 1 = 3^7); drafted Statement.lean and a Lean proof of `¬ Claim` against the draft. Status `untried` -> `promising`; needs cross-family review and lock.
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched both OEIS definitions and the subsequence claim, built and locked the draft.
- 2026-12-26: deep (blind) by claude-opus-5-5: disproved, status `promising` -> `disproved`. check.py PASS: m = 1093 is in A045979 (B_2186 has denominator 6, von Staudt-Clausen) but 2*1093+1 = 3^7, so A045979 minus {1,13} is not a subsequence of A392001
