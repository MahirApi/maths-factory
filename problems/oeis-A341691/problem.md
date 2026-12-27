---
id: oeis-A341691
title: Bitwise submask recursion: a(n) = n - a(n - lowest bit of n)?
kind: open
status: solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A341691
source_url: https://oeis.org/A341691
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA341691
answer:
statement: locked
statement_sha256: 98d40cc971c36f97754575aa2f763cdfb36ee0420f614b7844d1358ca4f3fcf5
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:33:18Z
updated: 2026-12-27
---
# Bitwise submask recursion: a(n) = n - a(n - lowest bit of n)?

## The problem in plain English

A341691: 'a(0) = 0, and for any n > 0, a(n) = n - a(k) where k is the greatest number < n such that n AND a(k) = a(k) (where AND denotes the bitwise AND operator).' Data: 0, 1, 2, 1, 4, 1, 2, 5, 8, 1, ... Formula on the page (Remy Sigrist, Feb 2021): 'Apparently, a(n) = n - a(n - A006519(n)).' (A006519(n) = highest power of 2 dividing n.) The claim to settle: for every n >= 1, a(n) = n - a(n - 2^v), where 2^v is the largest power of 2 dividing n.

## Context

Expected answer: true. By strong induction: (i) a(n) AND n = a(n) (a(n) = n - a(k) with a(k) a submask of n); (ii) for odd n, k = n - 1 qualifies (a(n-1) is a submask of n-1, hence of n), so a(n) = n - a(n-1), and a(n) is odd; (iii) a(2n) = 2a(n), because odd k have odd a(k), which is not a submask of 2n, and for even k = 2k' the condition becomes a(k') AND n = a(k'). Then a(2^e m) = 2^e (m - a(m-1)) = n - a(n - 2^e). Probe: definition computed for n < 2^20.

## Provenance

- Source: OEIS A341691 https://oeis.org/A341691
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference, Sigrist's 'Apparently' formula (2021) unproved on the page; not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv; a strong induction proves it, the Lean definition is the main work

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 10); statement drafted (74 data terms + k-table + 32 A006519 terms by decide +kernel); full Lean proof of a(n) = n - a(n - A006519(n)) builds with standard axioms; awaits another family's review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS recursion, offsets, and conjectured formula. Lean built the statement and the lock was recorded.
- 2026-12-27: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
