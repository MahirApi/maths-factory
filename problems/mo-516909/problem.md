---
id: mo-516909
title: Is there a prime p with 3^(p-1) congruent to 1 modulo p^3?
kind: open
status: untried
priority: 4
score_obscurity: 3
score_small: 1
score_speed: 2
score_penalty: 2
source: MathOverflow 516909
source_url: https://mathoverflow.net/questions/516909/can-a-mirimanoff-prime-p-satisfy-3p-1-equiv1-pmodp3
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo516909
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude3
claimed_at: 2026-12-31T05:10:48Z
verified_at:
updated: 2026-12-31
---
# Is there a prime p with 3^(p-1) congruent to 1 modulo p^3?

## The problem in plain English

A prime p >= 5 with 3^(p-1) == 1 (mod p^2) is a base-3 Wieferich (Mirimanoff) prime. Question: Is there a prime p >= 5 with the stronger congruence 3^(p-1) == 1 (mod p^3)? Equivalently, does there exist a prime p >= 5 such that p^3 divides 3^(p-1) - 1? A single such prime settles it affirmatively; the conjecture of the asker is that none exists.

## Context

Asked by Marco Ripa on MathOverflow (2026-11-14, 184 views, unanswered when fetched). The only known Mirimanoff primes are 11 and 1006003, and both satisfy v_p(3^(p-1)-1)=2 exactly, not >=3. Ripa frames it via 'congruence speed' of tetration: the eventual constant speed V_r(3) can exceed 2 iff such a prime exists. Probe (claude, experiments/mo-516909/claude/probe.py): searched all primes 5<=p<=2*10^6, found exactly the Mirimanoff primes 11 and 1006003, each with v_p(3^(p-1)-1)=2; no prime with p^3 | 3^(p-1)-1. OEIS A014127 lists only 11 and 1006003 as known base-3 Wieferich primes (searched far beyond this probe range). Freshness: a web search, arXiv ('Wieferich cube') and Crossref ('Wieferich prime base 3 Mirimanoff Fermat quotient') API searches found definitions and the base-3 Wieferich primes (Wikipedia, t5k, OEIS A014127) but no paper on the mod p^3 condition. NOTE: this is a Wieferich-family existence problem; nonexistence is not provable by current methods and the witness search is already done far past any range we could reach, so the penalty reflects a hidden hard problem.

## Provenance

- Source: MathOverflow 516909 https://mathoverflow.net/questions/516909/can-a-mirimanoff-prime-p-satisfy-3p-1-equiv1-pmodp3
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Precise, obscure integer-existence question (higher-order base-3 Wieferich prime) that a small computation can test; probe confirms the two known Mirimanoff primes both stop at p^2.

## Status history

- 2026-12-31: added, status `untried`.
