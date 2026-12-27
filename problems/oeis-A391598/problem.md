---
id: oeis-A391598
title: Can a prime (2x^2+2xy)^2 + (x^2+y^2)^2 arise from two different pairs (x, y)?
kind: open
status: solved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A391598
source_url: https://oeis.org/A391598
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA391598
answer:
statement: locked
statement_sha256: 1ee96e07465212af6f880cfd8480ca4faa16a62242985ba750a2a52f4d38bece
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T19:30:11Z
updated: 2026-12-25
---
# Can a prime (2x^2+2xy)^2 + (x^2+y^2)^2 arise from two different pairs (x, y)?

## The problem in plain English

A391598: 'Primes that are perimeter^2 + hypotenuse^2 of a Pythagorean triple.' Comments: 'Primes of the form (2*x^2 + 2*x*y)^2 + (x^2+y^2)^2 where 0 < y < x.' and 'Are there any such primes that occur for more than one (x,y) pair?' (Will Gosnell and Robert Israel, Jan 2026). So the question is whether two different pairs 0 < y < x and 0 < y' < x' can give the same prime value.

## Context

1 reference, Jan 2026, unanswered on the page (never edited since). Probe (experiments/oeis-A391598/claude/probe.py): all pairs with x <= 3000 (every value below 4*10^14), 200699 prime values, no repeats; every prime comes from coprime x, y of opposite parity. Informal proof that the answer is no: a prime value forces x, y of opposite parity, so p = X^2 + Y^2 with X = 2x(x+y) even and Y = x^2 + y^2 odd; such a representation of a prime is unique (classical: p divides (XY' - X'Y)(XY' + X'Y), then Cauchy-Schwarz and parity); from (X, Y) the legs x^2 - y^2 (odd) and 2xy (even) are the roots of z^2 - (X - Y)z + ((X - Y)^2 - Y^2)/2, so x and y are determined.

## Provenance

- Source: OEIS A391598 https://oeis.org/A391598
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Open question from a 1-reference OEIS entry (Jan 2026); answer no by uniqueness of p = X^2 + Y^2 plus a parity argument; probe confirms all values below 4*10^14

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-25: re-scored, priority 7 -> 9: screen: complete Lean proof of Claim against the draft statement (builds, standard axioms only); only the cross-family review/lock remains
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Drafted Statement.lean (Claim: no prime arises from two pairs) and a complete Lean proof via uniqueness of p = X^2 + Y^2 plus parity; awaiting cross-family review
- 2026-12-25: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS formula, ranges, and pair distinctness. Lean built the statement and the review lock was recorded.
- 2026-12-25: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Entry still open (rev #19); locked statement unchanged; check.py PASS with the screen session's proof: no prime arises from two pairs (uniqueness of p = X^2 + Y^2 plus parity)
