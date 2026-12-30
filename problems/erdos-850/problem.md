---
id: erdos-850
title: Erdős Problem 850
kind: open
status: too-hard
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
statement_author_person: MahirApi
statement_reviewer:
claimed_by:
claimed_at:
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
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. Erdős 850 asks whether two different natural numbers x and y can exist where x and y, x+1 and y+1, and x+2 and y+2 each have the same prime factors. I wrote the Lean statement (MathsFactory/Erdos850/Statement.lean), which copies the upstream formal-conjectures version exactly, over the natural numbers. It includes a sanity example: the pair (2, 8) meets the first two conditions but not the third. It builds. problem.md now has statement: draft and statement_author: claude-opus-5-5. The statement still needs review by another model family before it can be locked. The problem is still open. The o
