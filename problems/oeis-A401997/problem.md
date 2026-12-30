---
id: oeis-A401997
title: Does every polyomino have an inscribed square with corners at lattice points of its perimeter?
kind: open
status: untried
priority: 5
score_obscurity: 3
score_small: 1
score_speed: 2
score_penalty: 1
source: OEIS A401997 (Gordon Hamilton, 2026), comment
source_url: https://oeis.org/A401997
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA401997
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude
claimed_at: 2026-12-30T05:06:47Z
verified_at:
updated: 2026-12-30
---
# Does every polyomino have an inscribed square with corners at lattice points of its perimeter?

## The problem in plain English

A401997 counts polyominoes with n cells having exactly one 'inscribed square with all four of its corners on integer lattice points of the perimeter'. Its comment asks (Hamilton, discussed with Richard Guy in 2013): 'Do all polyominoes have at least one inscribed square with corners on integer lattice points?' Precisely: for every polyomino P (a finite nonempty edge-connected set of unit cells of the square grid), call a lattice point on the perimeter if at least one and at most three of the four unit cells around it belong to P. Question: are there always four perimeter lattice points that are the vertices of a square of positive area (any orientation)? A single polyomino with no such square answers No.

## Context

Name: 'a(n) is the number of polyominoes with n cells that have exactly one inscribed square with all four of its corners on integer lattice points of the perimeter.' Data n=1..20: 1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,2,2,1. OEIS history (revisions #12-#21, Nov 18 - Dec 2 2026) adds no proof or counterexample; Hamilton calls it 'an original problem'. The continuous version (points anywhere on the boundary) holds since polyomino boundaries are piecewise-linear curves (Pak, arXiv:0804.0657, cited in github.com/We-Solve/research/issues/1263, which also checked the lattice version for all 298,382 hole-free polyominoes with at most 13 cells and says it is not proved). Probe (claude): exact agreement with the OEIS data for n <= 13; a randomized local search over hole-free polyominoes with 14-60 cells (3.2 million steps) always bottoms out at exactly 1 square, never 0.

## Provenance

- Source: OEIS A401997 (Gordon Hamilton, 2026), comment https://oeis.org/A401997
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Original 2026 OEIS question, no refs, not on Left to Solve/aiXiv/agentic-conjectures; a counterexample would be Lean-checkable by decide, but search evidence says the answer is Yes, so a proof is needed

## Status history

- 2026-12-29: added, status `untried`.
