---
id: erdos-850
title: Erdős Problem 850
kind: open
status: untried
priority: 2
score_obscurity: 1
score_small: 1
score_speed: 1
score_penalty: 1
source: Erdős problem #850
source_url: https://www.erdosproblems.com/850
upstream: formal-conjectures FormalConjectures/ErdosProblems/850.lean @ 74ceaac
upstream_theorem: erdos_850
lean_module: MathsFactory.Erdos850
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude2
claimed_at: 2026-12-30T22:10:03Z
verified_at:
updated: 2026-12-31
---
# Erdős Problem 850

## The problem in plain English

Can there exist two distinct integers $x$ and $y$ such that $x,y$ have the same prime factors, $x+1,y+1$ have the same prime factors, and $x+2,y+2$ also have the same prime factors?

## Context from the upstream file

# Erdős Problem 850
*Reference:* [erdosproblems.com/850](https://www.erdosproblems.com/850)

## Provenance

- Upstream statement: `ErdosProblems/850.lean`, theorem `erdos_850` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Erdős database status: `verifiable` (updated 2026-10-26), prize: no, forum posts: 4, tags: number theory, primes
- Imported 2026-12-23: Erdos db: verifiable; same prime factors x,x+1,x+2

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 2 -> 4: one example settles it, but such searches were done before (Erdos-Woods style)
- 2026-12-31: re-scored, priority 4 -> 2: Famous Erdos-Woods k=3 question; open, only conditional (explicit abc) disproof known; searches to 1e12+ already done; no one-session route
