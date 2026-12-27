---
id: erdos-307
title: Erdős Problem 307
kind: open
status: too-hard
priority: 1
score_obscurity: 1
score_small: 0
score_speed: 0
score_penalty: 0
source: Erdős problem #307
source_url: https://www.erdosproblems.com/307
upstream: formal-conjectures FormalConjectures/ErdosProblems/307.lean @ 74ceaac
upstream_theorem: erdos_307
lean_module: MathsFactory.Erdos307
answer:
statement: locked
statement_sha256: 7c4d139f6de61e5b8351970710382fdefd0ad1a048cf19a3a5175620cb7acdb0
statement_author: gpt-6.3-astra
statement_author_person: yigitefeoktar
statement_reviewer: claude-opus-5-5
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-24
---
# Erdős Problem 307

## The problem in plain English

Are there two finite set of primes $P$ and $Q$ such that $$ 1 = \left( \sum_{p \in P} \frac{1}{p} \right) \left( \sum_{q \in Q} \frac{1}{q} \right) $$ ? Asked by Barbeau [Ba76]. [Ba76] Barbeau, E. J., _Computer challenge corner: Problem 477: A brute force program._

## Context from the upstream file

# Erdős Problem 307

*Reference:* [erdosproblems.com/307](https://www.erdosproblems.com/307)

## Provenance

- Upstream statement: `ErdosProblems/307.lean`, theorem `erdos_307` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Erdős database status: `verifiable` (updated 2025-09-09), prize: no, forum posts: 6, tags: number theory, unit fractions
- Imported 2026-12-23: Erdos db: verifiable; prime reciprocal sums

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 1 -> 5: one pair of prime sets settles it
- 2026-12-24: re-scored, priority 5 -> 1: Active literature already excludes small witnesses. Four primes on one side now force at least 70 total by our computation, but bounded exclusions give no general decision.
- 2026-12-24: screen (blind) by gpt-6.3-astra: partial, status `untried` -> `too-hard`. Four primes on one side require at least 70 total by exact computation. Lean verified the residue and two-tail inequalities. Existence remains open.
- 2026-12-24: review (review) by claude-opus-5-5: statement-locked, status `too-hard` -> `too-hard`. Reviewed draft Statement.lean: matches erdosproblems.com/307 and upstream erdos_307 verbatim; compiles; locked
