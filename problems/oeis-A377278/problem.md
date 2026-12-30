---
id: oeis-A377278
title: Row sums of a 2-analog harmonic triangle versus an arrowhead determinant
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A377278
source_url: https://oeis.org/A377278
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA377278
answer:
statement: locked
statement_sha256: d5b0c393d5d0ef915c6b4d65924f8b9956deadd3dba402dbe11a4827e6b8de97
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T21:40:36Z
updated: 2026-12-26
---
# Row sums of a 2-analog harmonic triangle versus an arrowhead determinant

## The problem in plain English

Denominators in a harmonic triangle; q-analog of A126615, here q = 2. The harmonic triangle uses the terms of this sequence as denominators, numerators = 1. Conjecture: Row sums of the harmonic triangle are A204243(n) / A005329(n).

## Context

Offset 1, 1 <= k <= n: T(n,k) = (2^k - 1)*(2^(k+1) - 1) for 1 <= k < n and T(n,n) = 2^n - 1; the harmonic triangle has entries 1/T(n,k). A005329(n) = Prod_{k=1..n} (2^k - 1). A204243(n) is the determinant of the n-th principal submatrix of A204242; by the PARI program in A204243 that is the n X n matrix with 1 everywhere in row 1 and column 1, 2^i - 1 at diagonal position (i,i) for i >= 2, and 0 elsewhere (data 1, 2, 11, 144, 4149, ...). Checked n <= 60 with exact determinants.

## Provenance

- Source: OEIS A377278 https://oeis.org/A377278
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Zero references, no proof found; holds for n <= 60, the row sum telescopes to 1 - Sum_{j=2..n} 1/(2^j-1), and the arrowhead determinant has the same closed form.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: re-scored, priority 7 -> 8: Full Lean proof against the draft statement exists; only a statement review and lock remain.
- 2026-12-24: screen (blind) by claude-opus-5-5: partial, status `untried` -> `promising`. Draft Statement.lean written; complete Lean proof (proof : Claim) builds against it; check.py waits only on another family's review and lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the draft to the OEIS definitions and offsets, built the Lean statement, and locked it for proof verification.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Confirmed the conjecture is still open; check.py PASS on the locked statement: row sums of the 2-analog harmonic triangle equal A204243(n)/A005329(n)
- 2026-12-30: owner: status `solved` -> `already-solved`. Not a new result: Left to Solve had a Lean proof by 2026-12-18, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean proof still passes check.py and stays as a second, independent one.
