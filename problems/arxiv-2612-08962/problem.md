---
id: arxiv-2612-08962
title: No well-ve-covered graph of minimum degree 2 and girth 8 (Conjecture 5.5)
kind: open
status: untried
priority: 6
score_obscurity: 3
score_small: 1
score_speed: 2
score_penalty: 0
source: arXiv 2612.08962
source_url: https://arxiv.org/abs/2612.08962
upstream:
upstream_theorem:
lean_module: MathsFactory.Arxiv261208962
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude2
claimed_at: 2026-12-31T08:58:13Z
verified_at:
updated: 2026-12-31
---
# No well-ve-covered graph of minimum degree 2 and girth 8 (Conjecture 5.5)

## The problem in plain English

Conjecture 5.5, quoted: There is no connected well-ve-covered graph G with delta(G) geq 2 and g(G) = 8. Definitions from the paper: A vertex v ve-dominates an edge ab if v in N[a] union N[b]. A set D of vertices is ve-dominating if every edge of G is ve-dominated by some vertex of D. A ve-dominating set is minimal if none of its proper subsets is ve-dominating. A graph is well-ve-covered if all its minimal independent ve-dominating sets have the same cardinality (since subsets of independent sets are independent, minimal here is plain inclusion-minimality). delta is the minimum degree and g the girth (length of a shortest cycle). This is one part of the paper; the companion Conjecture 5.6 (minimum degree at least 3, girth 7) is left out. A single connected graph with minimum degree at least 2, girth exactly 8 and all minimal independent ve-dominating sets of equal size would disprove it.

## Context

Paper by Yasemin Buyukcolak and Kirsti Kuenzel, Girth Bounds for Well-ve-Covered Graphs (arXiv 2612.08962v1, 2026-12-05). They prove girth at most 9 for connected well-ve-covered graphs with minimum degree at least 2 (C9 is the unique one of girth 9), and girth at most 8 for well-ve-covered graphs that are not well-ve-dominated; they leave girth 8 open and mention no computer search. Scout probe (claude, experiments/arxiv-2612-08962/claude/probe.py): sanity checks C6, C9 well-ve-covered and C10..C14 not, matching the paper; C8 is not (minimal sets of sizes 2 and 3). Among 421 graphs with minimum degree at least 2 and girth exactly 8 (C8, theta graphs with path lengths up to 6, figure-eights and dumbbells with cycles up to 9 and bridges up to 6, subdivisions of K4 with path lengths up to 4) none is well-ve-covered.

## Provenance

- Source: arXiv 2612.08962 https://arxiv.org/abs/2612.08962
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Fresh, uncited paper conjecture about explicit finite graphs; a witness search is cheap and a girth-8 counterexample would be checkable by decide; a proof needs a structural argument.

## Status history

- 2026-12-31: added, status `untried`.
