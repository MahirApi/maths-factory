---
id: oeis-A401680
title: The interval-count variant of A401680 with 0 < n-k <= 2b(k) equals A006949
kind: open
status: solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A401680
source_url: https://oeis.org/A401680
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA401680
answer:
statement: locked
statement_sha256: b67f4bfac713d4ee732f68d79870601ddeca4f6c40092d99bae867a4d1ffd5ab
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T04:13:58Z
updated: 2026-12-26
---
# The interval-count variant of A401680 with 0 < n-k <= 2b(k) equals A006949

## The problem in plain English

OEIS A401680 (Sajid Khan Hussain, Nov 2026): "a(1) = 1; for n > 1, a(n) is the number of k < n such that a(k) < n - k <= 3*a(k)." Claim to settle, quoted exactly from the entry: "Replacing the condition a(k) < n-k <= 3*a(k) by 0 < n-k <= 2*a(k) gives A006949(n) for n >= 1 (checked for n <= 10^6; A006949 has offset 0 with a(0) = 1)." That is: with b(1) = 1 and b(n) = #{k < n : 0 < n - k <= 2*b(k)} for n > 1, show b(n) = A006949(n) for all n >= 1, where A006949(0) = A006949(1) = A006949(2) = 1 and A006949(n) = A006949(n-1-A006949(n-1)) + A006949(n-2-A006949(n-2)) for n > 2 ("A well-behaved cousin of the Hofstadter sequence").

## Context

Probe (claude, 2026-12-26, experiments/oeis-A401680/claude/probe.py): the identity holds for n <= 10^6, and b is nondecreasing with steps 0 or 1, so k + 2 b(k) is strictly increasing and the counted k form a final segment [s(n), n-1], i.e. b(n) = n - s(n). A006949 has a known structure (steps 0/1, value m occurs 1 + v2(m) times, one more for powers of 2; Conolly-type meta-Fibonacci sequence, Higham-Tanny 1993, Ruskey-Deugau), which an induction could use. Lean: both sequences are computable recursive definitions; the proof is an induction on n.

## Provenance

- Source: OEIS A401680 https://oeis.org/A401680
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Fresh (no Left to Solve page, GitHub code search finds only the joeis program); an identity between two explicitly defined sequences, checked to 10^6, with an induction route through the step structure of A006949.

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 17); drafted Statement.lean (literal IsB rule over k in [1,n), literal A006949 recurrence, existence + agreement); complete Lean proof against the draft (steps 0/1, flats = values of k+2b(k), b(k+2b(k)) = 2b(k), so b satisfies A006949's recurrence); standard axioms; awaits cross-family lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. The draft matches both OEIS entries, builds in Lean, and is locked. Proof verification is next.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Still open (OEIS rev 17); locked statement unchanged; screen-session Lean proof passes check.py: b(n) = A006949(n) for all n >= 1
