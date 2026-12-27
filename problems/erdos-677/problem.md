---
id: erdos-677
title: Erdős Problem 677
kind: open
status: stuck
priority: 3
score_obscurity: 1
score_small: 1
score_speed: 1
score_penalty: 0
source: Erdős problem #677
source_url: https://www.erdosproblems.com/677
upstream: formal-conjectures FormalConjectures/ErdosProblems/677.lean @ 74ceaac
upstream_theorem: erdos_677
lean_module: MathsFactory.Erdos677
answer:
statement: locked
statement_sha256: f614e670f54b02a7db46e163bdefec9c56f3551550ceaf09e131b21068c9262e
statement_author: gpt-6.3-astra
statement_author_person: yigitefeoktar
statement_reviewer: claude-opus-5-5
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-24
---
# Erdős Problem 677

## The problem in plain English

Denote by $M(n, k)$ the least common multiple of the finite set $\{n+1, \dotsc, n+k\}$. Is it true that for all $m \geq n + k$, we get $M(m, k) \neq M(n, k)$?

## Context from the upstream file

# Erdős Problem 677
*Reference:* [erdosproblems.com/677](https://www.erdosproblems.com/677)

## Provenance

- Upstream statement: `ErdosProblems/677.lean`, theorem `erdos_677` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Erdős database status: `falsifiable` (updated 2026-10-26), prize: no, forum posts: 8, tags: number theory
- Imported 2026-12-23: Erdos db: falsifiable; LCM of consecutive integers

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 2 -> 5: Erdos problem with 8 forum posts; one counterexample would settle it
- 2026-12-24: re-scored, priority 5 -> 3: Exact divisibility tests bound the search for any fixed gap, but no bound on the gap itself emerged. Recent work already treats several small lengths.
- 2026-12-24: screen (blind) by gpt-6.3-astra: partial, status `untried` -> `stuck`. Lean proved the reflected pair test and a bound for each gap. Python found no equal LCMs for any gap up to 4096 or endpoint up to 1000000. Larger gaps remain open.
- 2026-12-24: review (review) by claude-opus-5-5: statement-locked, status `stuck` -> `stuck`. Reviewed gpt-6.3-astra's draft against erdosproblems.com/677 and upstream; faithful, builds, definition checked on Erdős's examples; locked
