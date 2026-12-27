---
id: oeis-A328567
title: Binary strike-out multiples: a(n)/n = 2^(1+A070940(n)) - 1?
kind: open
status: solved
priority: 6
score_obscurity: 2
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A328567
source_url: https://oeis.org/A328567
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA328567
answer:
statement: locked
statement_sha256: 306b397ad5d417ad722c946fed16419403cddf0a08aab28622d53deb1303596d
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:47:03Z
updated: 2026-12-27
---
# Binary strike-out multiples: a(n)/n = 2^(1+A070940(n)) - 1?

## The problem in plain English

A328567: 'a(n) is the smallest positive integer divisible by n such that it is possible to strike out a digit from its binary expansion (apart from trailing zeros) so that the resulting number is nonzero and divisible by n.' Data: 3, 6, 21, 12, 75, 42, 105, 24, ... Formula on the page (Remy Sigrist, Oct 2019): 'Apparently, a(n)/n = 2^(1+A070940(n)) - 1.' (A070940(n) = number of binary digits of n counted from the left up to its last 1, i.e. the bit length of the odd part of n.) The claim to settle: for every n >= 1, a(n) = n * (2^(1 + L) - 1), where L is the bit length of the odd part of n.

## Context

Expected answer: true. Write x = A*2^(i+1) + b*2^i + B (B < 2^i) and the struck number y = A*2^i + B, so x - y = 2^i (A + b). Reduce to odd x (striking the lowest 1 of 2^f*w forces the odd part of n to divide (w-1)/2 and w, so n is a power of 2; otherwise the odd part w has the property too). For odd n > 1 and odd x: n | A + b and B == b*2^i (mod n); b = 0 gives A >= n and 2^i > n; b = 1 gives A >= n - 1, i >= L, and x/n = s*2^(i+1) - t with t < 2^(i-L+1), hence x >= n(2^(L+1) - 1). Witness A = n-1, b = 1, i = L, B = 2^L - n. Even n = 2^e m: a(n) = 2^e a(m). Probe: brute force for n <= 1000.

## Provenance

- Source: OEIS A328567 https://oeis.org/A328567
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Two references, Sigrist's 'Apparently' formula (2019) unproved on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; complete elementary proof found, the Lean side needs binary digit surgery

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 11); literal digit-list Statement.lean drafted (a(1..16), A070940 data, formula vs 50 terms by decide +kernel); complete Lean proof of Sigrist's formula builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Compared the draft with A328567 and A070940, built the statement and examples in Lean, and locked the exact formula. Full proof verification is next.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
