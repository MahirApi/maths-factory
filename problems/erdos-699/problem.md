---
id: erdos-699
title: Erdős Problem 699
kind: open
status: too-hard
priority: 0
score_obscurity: 0
score_small: 0
score_speed: 1
score_penalty: 1
source: Erdős problem #699
source_url: https://www.erdosproblems.com/699
upstream: formal-conjectures FormalConjectures/ErdosProblems/699.lean @ 74ceaac
upstream_theorem: erdos_699
lean_module: MathsFactory.Erdos699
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
# Erdős Problem 699

## The problem in plain English

**Erdős Problem 699.** Is it true that for every $1 \le i < j \le n / 2$ there exists a prime $p \ge i$ with $p \mid \gcd\big(\binom{n}{i}, \binom{n}{j}\big)$?

## Context from the upstream file

# Erdős Problem 699

*References:*
 * [erdosproblems.com/699](https://www.erdosproblems.com/699)
 * [ErSz78] Erdős, P. and Szekeres, G., _Some number theoretic problems on binomial
   coefficients_. Austral. Math. Soc. Gaz. **5** (1978), 97-99.
 * [Le26] Lee, P., _Erdős Problem 699 in Lean: every counterexample has
   $n \le j^2$_ (2026).
   [github.com/Paulee314/erdos699-lean](https://github.com/Paulee314/erdos699-lean)
 * [PALOMAR-2026-10-27-000020](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-27-000020&version=1)

## Provenance

- Upstream statement: `ErdosProblems/699.lean`, theorem `erdos_699` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Erdős database status: `falsifiable` (updated 2025-08-31), prize: no, forum posts: 9, tags: number theory, binomial coefficients
- Imported 2026-12-23: Erdos db: falsifiable; gcd of binomial coefficients

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 2 -> 5: Erdos problem with 9 forum posts; counterexample search possible
- 2026-12-25: re-scored, priority 5 -> 0: Heavily attacked by frontier-model campaigns (accepted partial proof, unaccepted near-proof); exhaustive search to 1e12 (A399402); remaining cases need EEES78/prime gaps/S-units
- 2026-12-25: screen (blind) by claude-opus-5-5: partial, status `untried` -> `too-hard`. Still open; drafted Statement.lean; Lean-verified i<=2 case and prime-window lemma; search already done to 1e12, remaining cases need deep tools
