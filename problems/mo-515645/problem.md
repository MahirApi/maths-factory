---
id: mo-515645
title: Is the poset of ordered set partitions (face poset of the permutohedron) Sperner?
kind: open
status: untried
priority: 3
score_obscurity: 2
score_small: 1
score_speed: 1
score_penalty: 1
source: MathOverflow 515645
source_url: https://mathoverflow.net/questions/515645/is-the-poset-of-ordered-partitions-fubini-poset-sperner-maximum-antichains-in
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo515645
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-31
---
# Is the poset of ordered set partitions (face poset of the permutohedron) Sperner?

## The problem in plain English

Quoted from the question: 'The set of all ordered partitions of [n], denoted by OP_n, forms a graded poset under order-preserving refinement: (A_1, ..., A_k) <= (B_1, ..., B_m) if B is obtained from A by merging consecutive blocks. The rank-k level (consisting of ordered partitions with k blocks) has size N(n,k) = k! S(n,k) ... Does the Sperner property hold for the ordered partition poset OP_n? That is, is the maximum size of an antichain in OP_n equal to max_k (k! S(n,k)) for all n?' (This is the first of the question's parts; it stands on its own.)

## Context

Asked by Giovanni Rossi on MathOverflow (2026-09-30), unanswered; a comment notes OP_n is the face poset of the permutohedron. Rossi's own preprint arXiv:2611.34537 (v1, 2026-11-25), 'Hall's condition between adjacent levels of the face lattice of the permutohedron', still calls the Sperner property open: it proves the smaller of two adjacent levels matches into the larger along covers except possibly for pairs (j, j+1) with (28n-36)/39 < j < (13n+5)/18 (width about n/234), reports exact checks of Hall's condition for n <= 14 and flow checks of all window pairs for n <= 25. Since level sizes are log-concave, Hall's condition in the window for all n would prove the Sperner property. Our probe (experiments/mo-515645/claude/sperner_probe.py) reproduces saturating matchings toward the peak level for n <= 8 in 3 s. A proof would most likely be a matching/weight argument for the window pairs.

## Provenance

- Source: MathOverflow 515645 https://mathoverflow.net/questions/515645/is-the-poset-of-ordered-partitions-fubini-poset-sperner-maximum-antichains-in
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered MO question with one precise finite-poset claim; open per the asker's 2026 preprint, but small cases are already checked to n=25, so it needs a real argument.

## Status history

- 2026-12-31: added, status `untried`.
