---
id: oeis-A328881
title: Odd terms of a(n+3) = 2^n - a(n) are never multiples of 5
kind: open
status: already-solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A328881
source_url: https://oeis.org/A328881
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA328881
answer:
statement: locked
statement_sha256: 6f6dfaf9197c6105810ea2689d9b21972d1c9d1e9e6f4b3491d3db29657affad
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T18:20:45Z
updated: 2026-12-25
---
# Odd terms of a(n+3) = 2^n - a(n) are never multiples of 5

## The problem in plain English

A328881: 'a(n+3) = 2^n - a(n), a(0)=a(2)=1, a(1)=0 for n >= 0.' Comment (Jean-François Alcover, Nov 28 2019): 'It appears that, when odd, a(n) is never a multiple of 5.' So the claim is: for every n >= 0, if a(n) is odd then 5 does not divide a(n); equivalently a(n) is never == 5 (mod 10).

## Context

Paul Curtz, Oct 2019, 1 reference; the observation is still marked 'It appears' in the entry. Checked for n <= 20000 (exact integers). The entry's own formula a(n+12) - a(n) = 455*2^n (455 = 5*7*13) makes a(n) mod 10 periodic with period 12 from n = 1 on, and the residues are 0,1,0,2,3,8,4,9,6,4,7,6 (n = 1..12), with a(0) = 1; 5 never occurs. Complete informal proof in the claude notes.

## Provenance

- Source: OEIS A328881 https://oeis.org/A328881
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference, open since 2019; a(n+6) = a(n) + 7*2^n gives a(n+12) = a(n) + 455*2^n, so a(n) mod 10 has period 12 and a finite residue check (decide) settles it; no counterexample for n <= 20000.

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open; drafted Statement.lean (Odd a(n) -> not 5 | a(n), with all 36 data terms checked) and a complete Lean proof via a(n+12) = a(n) + 455*2^n; builds with standard axioms, waits for another family's statement lock
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS recurrence, index range, and divisibility claim. Lean built the statement and its hash was locked.
- 2026-12-25: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Entry still says 'It appears' (rev 35, 2019); check.py PASS on the locked statement and existing proof via a(n+12) = a(n) + 455*2^n, so a(n) mod 10 has period 12 and is never 5
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: snapss-dev/discoveries published a written proof on 2026-11-11 (markprizmic1-source again on 2026-12-02), before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
