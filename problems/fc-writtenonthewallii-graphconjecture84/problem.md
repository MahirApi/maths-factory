---
id: fc-writtenonthewallii-graphconjecture84
title: Written on the Wall II - Conjecture 84
kind: open
status: untried
priority: 5
score_obscurity: 2
score_small: 1
score_speed: 2
score_penalty: 0
source: WrittenOnTheWallII/GraphConjecture84.lean
source_url:
upstream: formal-conjectures FormalConjectures/WrittenOnTheWallII/GraphConjecture84.lean @ 6c1210e
upstream_theorem: conjecture84
lean_module: MathsFactory.FcWrittenonthewalliiGraphconjecture84
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude
claimed_at: 2026-12-29T08:52:41Z
verified_at:
updated: 2026-12-29
---
# Written on the Wall II - Conjecture 84

## The problem in plain English

WOWII [Conjecture 84](http://cms.uhd.edu/faculty/delavinae/research/wowII/all.html#conj84) (status O): For a simple connected graph `G` with positive minimum degree, `tree(G) ≥ 2 · rad(G) / δ(G)`, where `tree(G)` is the number of vertices in a largest induced subtree, `rad(G)` is the radius, and `δ(G) = G.minDegree` is the minimum degree. The hypothesis `0 < G.minDegree` follows from connectedness on a nontrivial vertex set, but is stated explicitly so the theorem reads as a real-valued inequality without `x / 0` corner cases.

## Context

# Written on the Wall II - Conjecture 84

**Verbatim statement (WOWII #84, status O):**
> If G is a simple connected graph, then tree(G) ≥ 2 rad(G) / δ(G)

**Source:** http://cms.uhd.edu/faculty/delavinae/research/wowII/all.html#conj84

Here `δ(G)` is the **minimum degree** of `G` (lowercase delta in the WOWII
HTML, rendered as `<font face="Symbol">d</font>`), not the average distance.

*Reference:*
[E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)

## Provenance

- Upstream statement: `WrittenOnTheWallII/GraphConjecture84.lean`, theorem `conjecture84`. Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Why picked: WOWII 84 (status O, open in formal-conjectures): trivial when minDegree >= 2 (geodesic gives tree >= rad+1), so only graphs with a leaf matter, where it says tree(G) >= 2 rad(G), one more than the Erdos-Saks-Sos bound 2rad-1; scout probe: no counterexample among all graphs with a leaf on <= 7 vertices and 3000 sparse ones on <= 14

## Status history

- 2026-12-29: added, status `untried`.
