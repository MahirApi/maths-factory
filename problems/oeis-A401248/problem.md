---
id: oeis-A401248
title: The first 2-dense sublist of divisors is a shortest one
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A401248
source_url: https://oeis.org/A401248
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA401248
answer:
statement: locked
statement_sha256: f8defcf286f02d96e7b926056160d607249eb743c5ca662a145a4d5cb00d2897
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-26
---
# The first 2-dense sublist of divisors is a shortest one

## The problem in plain English

A401248: 'Minimum number of terms in a 2-dense sublist of divisors of n.' Formula section: 'Conjecture 1: a(n) = A384222(n,1). Conjecture 2: a(n) = A384222(n, A237271(n)).' (Omar E. Pol, Oct 28 2026). A384222(n,k) is the length of the k-th 2-dense sublist of divisors of n: the sorted divisors 1 = d_1 < ... < d_t = n are cut into maximal contiguous blocks in which d_{r+1} <= 2*d_r. So the claim is: for every n >= 1, no 2-dense sublist of divisors of n is shorter than the first one (Conjecture 1), and no sublist is shorter than the last one (Conjecture 2). Caution: Conjecture 2 literally names column A237271(n) (the number of parts of the symmetric representation of sigma(n)); A384222 says this equals the number of 2-dense sublists only if a separate conjecture in A384149 holds. The Lean statement should therefore use the last 2-dense sublist directly, and say so in its docstring.

## Context

Omar E. Pol, Oct 2026, observed for the first 200 terms. A401249 (minimum number of odd terms) has the same two conjectures; they are equivalent to these, because every sublist length is A001511(n) times its number of odd terms (proved in A384222). Conjecture 2 follows from Conjecture 1 by the divisor involution d -> n/d, which reverses the order and the sublists (proved in A384222, Conjecture 1 there). Checked for n <= 10^7 and, through the odd-part reduction, for n = 2^e*m with odd m <= 10^6, e <= 40. The claude notes contain a short complete informal proof: if c is the smallest element of a later sublist C, then c*d divides n for every d in the first sublist F, so c*F is a 2-dense chain inside C.

## Provenance

- Source: OEIS A401248 https://oeis.org/A401248
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, posed Oct 2026; no counterexample for n <= 10^7; a short informal proof exists (c*F lies inside every later sublist C with c = min C), so the remaining work is a faithful Statement.lean and an elementary Lean proof about divisors.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (splitBy = Mathematica Split, decide checks of examples and 40 terms) and a complete Lean proof of both conjectures (gap starts, c*F inside each later block, d->n/d for the last); builds, standard axioms; check.py waits only for another family's lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Lean built the reviewed statement. Both OEIS formulas match, using Hoft Corollary 1(a) for the last-column index.
- 2026-12-26: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. check.py PASS, but Left to Solve proved Conjecture 1 in Lean on 2026-11-28 (PR 33836) and Conjecture 2 follows from A384222's proved palindromic rows; ours is a second independent proof
