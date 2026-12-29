---
id: oeis-A403651
title: Greedy sequence avoiding -2a(k)+2a(k+1)+2a(k+2): count formula 9*2^m - F(m)
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A403651
source_url: https://oeis.org/A403651
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA403651
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-29
---
# Greedy sequence avoiding -2a(k)+2a(k+1)+2a(k+2): count formula 9*2^m - F(m)

## The problem in plain English

A403651: 'Lexicographically earliest increasing sequence of positive integers with a(1)=1, a(2)=2 such that no term equals -2*a(k) + 2*a(k+1) + 2*a(k+2) for any k >= 1.' Data: 1, 2, 3, 4, 5, 6, 7, 9, 11, 13, 15, 17, 18, 19, 21, 22, 23, 24, 25, 27, ... Comment (Hoang Xuan Thanh, Dec 2026): 'The number of terms such that a(n) <= 12*2^m - 1 is 9*2^m - Fibonacci(m) for m >= 0 (conjectured, checked for m <= 23).' The claim to prove: for every m >= 0, #{n : a(n) <= 12*2^m - 1} = 9*2^m - F(m), with F(0)=0, F(1)=1.

## Context

Every odd number is a term (the forbidden values 2*(a(k+1)+a(k+2)-a(k)) are even; this is stated as proved in the entry). The same comment also conjectures #{a(n) <= x} = (3/4)x + O(x^(log_2 phi)); only the exact count formula is the target here. Scout probe (claude, experiments/oeis-A403651/claude/probe.py): greedy construction reproduces the data and the count formula holds for every m <= 18 (x up to 3,145,727). Excluded numbers start 8, 10, 12, 14, 16, 20, 26, 30, 34, 38, 40, 44, ...: mostly multiples of 4 plus a sparse set of numbers 2 mod 4, so a self-similar block structure (Fibonacci-like) is the likely route to a proof.

## Provenance

- Source: OEIS A403651 https://oeis.org/A403651
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: New (Dec 2026) 1-reference OEIS entry by an amateur; exact closed-form count for an explicitly defined greedy sequence, verified m <= 18 by the scout; no proof on OEIS history (revisions 20-29), Left to Solve, agentic-conjectures, aiXiv or the web

## Status history

- 2026-12-29: added, status `untried`.
- 2026-12-29: screen (blind) by MahirApi / claude-opus-5-5: already-solved, status `untried` -> `already-solved`. A403651's count formula was already proved in Lean before this problem was added, so it is marked already solved. The proof is the public repo github.com/fstyou/oeis-a403651-proof, one commit (d662294) dated 2026-12-24. Its theorem `counting` proves #{a(n) <= 12*2^m - 1} = 9*2^m - fib(m) for all m, using a literal definition of the earliest such sequence. No sorry, admit, axiom or native_decide appears in Solution.lean, but I did not build that repo locally. I wrote no Statement.lean and did no new computation.
