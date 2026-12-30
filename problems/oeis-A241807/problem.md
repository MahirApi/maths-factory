---
id: oeis-A241807
title: Numerators of (n^2+n+2)/((n+1)(n+2)(n+3)): is the cancelled factor 16-periodic?
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A241807
source_url: https://oeis.org/A241807
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA241807
answer:
statement: locked
statement_sha256: e126fd8f247baca84d00f91e20e92ef1dead9ec83b4c9f2ecf51dd243ca84a18
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T18:12:47Z
updated: 2026-12-25
---
# Numerators of (n^2+n+2)/((n+1)(n+2)(n+3)): is the cancelled factor 16-periodic?

## The problem in plain English

A241807: 'Numerators of c(n) = (n^2+n+2)/((n+1)*(n+2)*(n+3)) as defined in A241269.' (offset 0). Formula section: 'a(n) = A014206(n)/period 16: repeat 2, 4, 4, 2, 2, 16, 4, 2, 2, 4, 4, 2, 2, 8, 4, 2 (conjectured).' Here A014206(n) = n^2+n+2. So the claim is: for every n >= 0, a(n) * P(n mod 16) = n^2+n+2 with P = (2, 4, 4, 2, 2, 16, 4, 2, 2, 4, 4, 2, 2, 8, 4, 2); equivalently gcd(n^2+n+2, (n+1)(n+2)(n+3)) = P(n mod 16).

## Context

Jean-François Alcover and Paul Curtz, Apr 2014, 1 reference; the formula is still marked '(conjectured)'. Checked for n <= 10^6, together with the entry's six closed forms for residue classes. Complete informal proof in the claude notes: (n^2+7n+14)(n^2+n+2) - (n+2)(n+1)(n+2)(n+3) = 16, so the gcd divides 16 and depends only on n mod 16; a 16-case check finishes.

## Provenance

- Source: OEIS A241807 https://oeis.org/A241807
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference, open since 2014; a one-line Bezout identity shows the gcd divides 16, leaving a 16-residue decide check; no exception for n <= 10^6

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: re-scored, priority 8 -> 9: Complete Lean proof of Claim already builds against the draft statement; only a cross-family review/lock and check.py remain
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Drafted Statement.lean (51 data terms checked) and a complete Lean proof that builds; gcd divides 16 via (n^2+n+2)(n^2+7n+14)-(n+2)(n+1)(n+2)(n+3)=16; awaits cross-family review/lock
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definition, offset, and divisor block. Lean built the statement and it was locked.
- 2026-12-25: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. check.py PASS: a(n)*P(n mod 16)=n^2+n+2 proved for all n via (n^2+7n+14)A-(n+2)B=16; results/oeis-A241807.md
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: Left to Solve had a Lean proof by 2026-12-16, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
