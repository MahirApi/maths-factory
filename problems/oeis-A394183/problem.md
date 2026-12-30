---
id: oeis-A394183
title: Longest halting run of a 2-state 2-symbol Turing machine on an n-cell circular tape
kind: open
status: too-hard
priority: 4
score_obscurity: 3
score_small: 1
score_speed: 1
score_penalty: 1
source: OEIS A394183 (Reed Silverstein, May 2026; empirical formulas by Joshua Trommel, Oct 28 2026)
source_url: https://oeis.org/A394183
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA394183
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person: MahirApi
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-30
---
# Longest halting run of a 2-state 2-symbol Turing machine on an n-cell circular tape

## The problem in plain English

a(n) is the maximum number of steps before halting among all 2-state 2-symbol Turing machines (states A, B, halt state H, symbols 0, 1; each transition writes a symbol, moves left or right, and goes to A, B or H; the step into H counts) on an n-cell circular tape, over all binary starting tapes and starting head positions, starting in state A. OEIS formula lines, quoted: 'Empirically, for odd n = 5, 7, ..., 27, a(n) = (n+1)*(n+2)/2.' and 'Empirically, for even n = 14, 16, ..., 26, a(n) = (n^2 - 3*n + 8)/2.' The open claim: these formulas hold for all odd n >= 5 and all even n >= 14.

## Context

Data a(1..27) = 4, 7, 11, 13, 21, 23, 36, 35, 55, 47, 78, 59, 105, 81, 136, 108, 171, 139, 210, 174, 253, 213, 300, 256, 351, 303, 406; a(1..19) by exhaustive enumeration, a(20..27) by Trommel's C program. Keywords hard, more. The lower bound for odd n seems to come from one machine, A0->1RB, A1->0LA, B0->1RA, B1->1RH, on a tape of (n+1)/2 consecutive ones (claude probe, n = 11..17). The upper bound needs every one of the 12^4 = 20736 machines for every n.

## Provenance

- Source: OEIS A394183 (Reed Silverstein, May 2026; empirical formulas by Joshua Trommel, Oct 28 2026) https://oeis.org/A394183
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: 0 references, amateur entry, finite machine set; lower bound is one explicit machine, a disproof is one machine and one tape beating the formula at some n >= 28

## Status history

- 2026-12-30: added, status `untried`.
- 2026-12-30: freshness check: GitHub code search for A394183 found 14 file(s) in colonial-heritage/integration-data, lefttosolve2/open-math-agents, nulljosh/ergot; reviewed: nulljosh/ergot: computes a(20..27) only and calls both formulas 'observed, not proved' (docs/oeis/A394183.md, cs/circular.json, ledger files, landing pages, roadmap, LOOP-HANDOFF, README all read); lefttosolve2/open-math-agents proofs/oeis-a224480...lean: a Lean file about A224480 polynomial irreducibility, unrelated numeric match; colonial-heritage/integration-data: museum RDF data, unrelated numeric match
- 2026-12-30: re-scored, priority 5 -> 4: Screen round 2: up to mirror/complement/halt-rule symmetry there are 625 machine classes; only 2 grow quadratically (n<=21), the other 623 look linear (slope <= 6) through n=16. The upper bound still needs a for-all-n linear bound for each of 623 classes: a large case analysis, far beyond one Lean proof.
- 2026-12-30: screen (blind) by MahirApi / claude-opus-5-5: partial, status `untried` -> `too-hard`. Growth classification: up to mirror, complement and halting-rule symmetry the machines form 625 classes. An independent exhaustive recomputation matches OEIS for n=1..16. Only 2 classes grow quadratically: the record machine, exact to n=21, and one machine 2 steps behind it. The other 623 are linear per parity to n=16, at most about 6n-13. The upper bound needs a for-all-n bound for each of the 623 classes, a large classification, so too-hard. Statement still draft; no Lean proof.
