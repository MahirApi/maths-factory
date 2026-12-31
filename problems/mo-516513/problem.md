---
id: mo-516513
title: Are odd primitive abundant numbers quasi practical?
kind: open
status: too-hard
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
statement_author_person: MahirApi
statement_reviewer:
claimed_by:
claimed_at:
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
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. Drafted Statement.lean for mo-516513, following the source's definition of primitive ("not a multiple of other abundant numbers") word for word; it builds, and its sanity checks on 945 and 2835 are proved in Lean. Hand argument, not checked in Lean: under this definition the claim implies that no odd perfect number exists, because for an odd perfect P and a prime p > 4P, n = pP would be primitive abundant yet (n+1)/2 cannot be a sum of distinct divisors (mod-p obstruction). A proof is therefore out of reach. No counterexample up to 1e9 (earlier scout). Statement still needs review by another f
