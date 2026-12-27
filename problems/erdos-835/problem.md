---
id: erdos-835
title: Erdős Problem 835
kind: open
status: too-hard
priority: 1
score_obscurity: 1
score_small: 0
score_speed: 0
score_penalty: 0
source: Erdős problem #835
source_url: https://www.erdosproblems.com/835
upstream: formal-conjectures FormalConjectures/ErdosProblems/835.lean @ 74ceaac
upstream_theorem: erdos_835
lean_module: MathsFactory.Erdos835
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-25
---
# Erdős Problem 835

## The problem in plain English

Does there exist a $k>2$ such that the $k$-sized subsets of {1,...,2k} can be coloured with $k+1$ colours such that for every $A\subset \{1,\ldots,2k\}$ with $\lvert A\rvert=k+1$ all $k+1$ colours appear among the $k$-sized subsets of $A$?

## Context from the upstream file

# Erdős Problem 835

*References:*
 - [erdosproblems.com/835](https://www.erdosproblems.com/835)
 - [MT25](https://github.com/QuanyuTang/erdos-problem-835/blob/main/On_Problem_835.pdf)

## Provenance

- Upstream statement: `ErdosProblems/835.lean`, theorem `erdos_835` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Erdős database status: `verifiable` (updated 2025-08-31), prize: no, forum posts: 9, tags: graph theory, hypergraphs
- Imported 2026-12-23: Erdos db: verifiable; finite colouring search (SAT-like)

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 2 -> 5: one colouring for some k settles it; finite search
- 2026-12-25: re-scored, priority 5 -> 1: Every remaining case k=p-1>=16 needs a large set of Steiner systems S(k-1,k,2k) with t>=15 (none with t>=6 known); k=16 already contains open questions (S(4,5,21), LSQS(20)). No quick computation or short argument.
- 2026-12-25: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. Still open; drafted Statement.lean (builds). Every remaining case k=p-1>=16 needs a large set of Steiner systems S(k-1,k,2k) with t>=15 (none with t>=6 known); probe confirms S(k-1,k,2k) integrality iff k+1 prime (k<=3000) and rechecks k=4. Too hard.
