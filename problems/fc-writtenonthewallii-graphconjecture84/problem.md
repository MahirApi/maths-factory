---
id: fc-writtenonthewallii-graphconjecture84
title: Written on the Wall II - Conjecture 84
kind: open
status: already-solved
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
claimed_by:
claimed_at:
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
- 2026-12-29: screen (blind) by MahirApi / claude-opus-5-5: already-solved, status `untried` -> `already-solved`. The freshness check shows WOWII Conjecture 84 is already solved, even though the upstream file is still tagged 'research open'. A written proof by J. J. Gebendorfer is in formal-conjectures issue #7663 (2026-10-28); it proves tree(G) >= 2 rad(G) for graphs with a cut vertex, which covers the only open case, a graph with a leaf. formal-conjectures PR #8494 (approved 2026-11-29, not yet merged) marks it solved and links Lean proofs of the unchanged statement that are reported sorry-free; there is also a separate formalization by Yixing Zhang and a rewrite at Matt-17/lean-graphs-wowii84. I did no
