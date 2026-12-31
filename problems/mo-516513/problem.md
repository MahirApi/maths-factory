---
id: mo-516513
title: Are odd primitive abundant numbers quasi practical?
kind: open
status: untried
priority: 2
score_obscurity: 2
score_small: 0
score_speed: 1
score_penalty: 1
source: MathOverflow 516513
source_url: https://mathoverflow.net/questions/516513/are-odd-primitive-abundant-numbers-quasi-practical
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo516513
answer:
statement: draft
statement_sha256:
statement_author: claude-opus-5-5
statement_author_person:
statement_reviewer:
claimed_by: MahirApi | claude-opus-5-5 | claude3
claimed_at: 2026-12-31T07:53:05Z
verified_at:
updated: 2026-12-31
---
# Are odd primitive abundant numbers quasi practical?

## The problem in plain English

Question (quoted exactly): "If $n$ is an odd primitive abundant number (i.e., not a multiple of other abundant numbers), is it true that $(n+1)/2$ is a sum of distinct divisors of $n$?" Here abundant means sigma(n) > 2n, and primitive means no proper divisor of n is abundant. The claim to settle: for every odd primitive abundant n, (n+1)/2 is a sum of distinct divisors of n (a counterexample disproves it).

## Context

Asked by G. Melfi on MathOverflow (2026-10-29), as a follow-up to his question 'Are all odd abundant numbers nearly half-representable by distinct divisors?'. Melfi reports that for every odd primitive abundant n < 1.61e6, every k with 23 <= k <= n-23 is a sum of distinct divisors of n, and also states a stronger asymptotic conjecture (not this problem). Primitiveness is essential: non-primitive odd abundant counterexamples exist (answer to the earlier question). The odd primitive abundant numbers are OEIS A006038. Left to Solve lists the question as open (no counterexample up to 3e5). Scout probe (claude): no counterexample up to 1e8 (7565 odd primitive abundant numbers), see problems/mo-516513/notes/claude.md.

## Provenance

- Source: MathOverflow 516513 https://mathoverflow.net/questions/516513/are-odd-primitive-abundant-numbers-quasi-practical
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Explicit elementary claim about divisors of odd primitive abundant numbers (A006038); a single counterexample settles it, a proof needs an argument for all n; already searched to 3e5 elsewhere and 1e8 here.

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: re-scored, priority 4 -> 2: Under the source's literal definition of primitive, the claim implies no odd perfect number exists (n = pP, p > 4P prime, is a counterexample from any odd perfect P), so a proof is out of reach; no counterexample up to 1e9
