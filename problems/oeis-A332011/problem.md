---
id: oeis-A332011
title: n AND floor(n/k) = 0: is a(n) = 0 exactly on A112714?
kind: open
status: solved
priority: 6
score_obscurity: 2
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A332011
source_url: https://oeis.org/A332011
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA332011
answer:
statement: locked
statement_sha256: d762c24bd9b2b399848ec9ed16f9db5b29d5357063a7b34584e2cd26ef045b85
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:48:20Z
updated: 2026-12-27
---
# n AND floor(n/k) = 0: is a(n) = 0 exactly on A112714?

## The problem in plain English

A332011: 'Let k be the least positive number such that n AND floor(n/k) = 0 (where AND denotes the bitwise AND operator); a(n) = floor(n/k).' Data: 0, 0, 1, 0, 2, 2, 1, 0, 4, 4, ... Formula on the page (Remy Sigrist, Feb 2020): 'Apparently, a(n) = 0 iff n = 0 or n belongs to A112714.' (A112714: 'Numbers of the form k*2^m-1 with k<2^m and k odd.') The claim to settle: for every n >= 0, a(n) = 0 if and only if n = 0 or n = c*2^m - 1 for some odd c < 2^m.

## Context

Expected answer: true. Write n + 1 = c*2^m with c odd (so n ends in exactly m ones and bit m is 0). If c < 2^m: any q = floor(n/k) >= 1 with no bit among the low m set would be t*2^m, forcing 2^m <= k and then q <= n/2^m < c < 2^m, a contradiction; so n AND q != 0 for all k <= n and a(n) = 0. If c > 2^m: k = c - 1 gives floor(n/k) = 2^m + floor((2^m - 1)/(c - 1)) = 2^m, and n AND 2^m = 0, so a(n) >= 2^m > 0. Probe: n <= 10^5.

## Provenance

- Source: OEIS A332011 https://oeis.org/A332011
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Two references, Sigrist's 'Apparently' characterisation (2020) unproved on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; a short argument with an explicit witness k = c - 1

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Statement.lean drafted (78 data terms checked by decide); complete Lean proof of 'a(n)=0 iff n=0 or n in A112714' builds against the draft (standard axioms), awaiting cross-family review
- 2026-12-27: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Lean statement matched the OEIS sources and built successfully; locked for independent proof verification.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
