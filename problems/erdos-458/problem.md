---
id: erdos-458
title: Erdős Problem 458
kind: open
status: too-hard
priority: 0
score_obscurity: 2
score_small: 0
score_speed: 1
score_penalty: 3
source: Erdős problem #458
source_url: https://www.erdosproblems.com/458
upstream: formal-conjectures FormalConjectures/ErdosProblems/458.lean @ 74ceaac
upstream_theorem: erdos_458
lean_module: MathsFactory.Erdos458
answer:
statement: locked
statement_sha256: 8d39f8282714e6e2862fef636a609baeee02f2aaadef4d65a37864251de40dab
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.3-astra
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-24
---
# Erdős Problem 458

## The problem in plain English

Let $\operatorname{lcm}(1, \dots, n)$ denote the least common multiple of $\{1, \dots, n\}$. Let $p_k$ be the $k$-th prime. Is it true that for all $k \geq 1$, $\operatorname{lcm}(1, \dots, p_{k+1}-1) < p_k \cdot \operatorname{lcm}(1, \dots, p_k)$?

## Context from the upstream file

# Erdős Problem 458
*Reference:* [erdosproblems.com/458](https://www.erdosproblems.com/458)

## Provenance

- Upstream statement: `ErdosProblems/458.lean`, theorem `erdos_458` (upstream category: research open).
  Reference copy: [upstream.lean](upstream.lean) (Apache-2.0, The Formal Conjectures Authors).
- Erdős database status: `falsifiable` (updated 2025-08-31), prize: no, forum posts: 3, tags: number theory, primes
- Imported 2026-12-23: Erdos db: falsifiable; lcm and consecutive primes

## Status history

- 2026-12-23: imported as `open`, status `untried`.
- 2026-12-23: re-scored, priority 1 -> 6: counterexample search over primes is cheap
- 2026-12-24: re-scored, priority 6 -> 0: Lean-verified: the claim implies a prime between p_n^2 and p_{n+1}^2 (open short-interval statement); a counterexample needs a prime gap ~2*sqrt(p) or a triple near-coincidence of perfect powers, far beyond search (none for p <= 4e18)
- 2026-12-24: screen (blind) by claude-opus-5-5: partial, status `untried` -> `too-hard`. Still open; no counterexample for p_{k+1} <= 1e14 (unconditional) / 4e18 (with published gap table); Lean-verified that the claim implies a prime between squares of any two primes (open), so too hard; statement drafted
- 2026-12-24: review (review) by gpt-6.3-astra: statement-locked, status `too-hard` -> `too-hard`. Locked the statement unchanged after checking the source, upstream formula, prime indexing and LCM endpoints. The conjecture remains open.
