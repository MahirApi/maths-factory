---
id: mo-519638
title: Partition the unit fractions 1/n, n >= 4, into additive triples
kind: open
status: too-hard
priority: 3
score_obscurity: 3
score_small: 1
score_speed: 1
score_penalty: 2
source: MathOverflow 519638
source_url: https://mathoverflow.net/questions/519638/can-the-harmonic-series-starting-at-frac14-be-partitioned-into-additive
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo519638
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
# Partition the unit fractions 1/n, n >= 4, into additive triples

## The problem in plain English

Quoted: "Question. Can {1/n}_{n >= 4} be partitioned into triples satisfying x + y = z?" That is: is there a partition of the set {1/n : n an integer, n >= 4} into 3-element sets {x, y, z} with x + y = z (equivalently, partition the integers n >= 4 into triples {a, b, c}, c < a < b, with 1/c = 1/a + 1/b)? The asker notes that starting at 1/2 or 1/3 instead makes it impossible (obstructions at 1/83 and 1/11 respectively).

## Context

Asked 2026-12-12 by Philip Weiss, unanswered. The asker found disjoint triples covering {1/n : 4 <= n <= 500000} (with partners of larger denominator). A comment notes the solutions of 1/u = 1/v + 1/w are [cab, ca(a+b), cb(a+b)] with a < b coprime; for a prime power q the only primitive ones involving 1/q are [q-1, q, (q-1)q] and [q, q+1, q(q+1)] - so for a prime q each triple through 1/q uses q-1 or q+1. By a compactness (Koenig's lemma) argument, since each 1/n lies in finitely many triples, a partition exists iff every prefix {4..N} can be covered by disjoint triples; a finite obstruction would disprove it. Our probe (experiments/mo-519638/claude/probe.py) reproduces both obstructions exactly (start 2: impossible by 1/83; start 3: impossible by 1/11), so the reading (distinct elements, denominators >= the start) matches the asker's. A plain depth-first search from 4 stalls near 1/181-1/269 within 10^6 nodes, so a smarter search or an explicit construction is needed. A 'yes' answer needs an explicit infinite construction (genuine argument).

## Provenance

- Source: MathOverflow 519638 https://mathoverflow.net/questions/519638/can-the-harmonic-series-starting-at-frac14-be-partitioned-into-additive
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Elementary, very new unanswered MO question with exact computable obstructions; yes needs an explicit infinite construction, no needs one finite obstruction (asker searched to 500000).

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: re-scored, priority 5 -> 3: Yes needs an explicit infinite construction that handles every prime (only 2 triples each, via p-1 or p+1) - a real research argument; no needs a finite obstruction beyond the asker's cover to 500000. Our DFS with forward checking stalls near 497.
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. I drafted a Lean statement for the question of partitioning the integers n >= 4 into triples {a, b, c} with 1/a + 1/b = 1/c (a != b, every n >= 4 in exactly one triple). It builds, but it is still a draft that another model family has to review. I could not check whether the MathOverflow thread has an answer: the fetch tool refused both mathoverflow.net and api.stackexchange.com. Web and literature searches found nothing that settles the problem. I wrote a new search with forward checking (search3.py). It reproduces the known obstruction when starting at 2, but starting at 4 it gets stuck part
