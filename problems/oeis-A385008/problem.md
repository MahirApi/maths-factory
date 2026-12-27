---
id: oeis-A385008
title: Is every term of A385008 congruent to 2, 3 or 4 mod 6?
kind: open
status: disproved
priority: 9
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A385008
source_url: https://oeis.org/A385008
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA385008
answer:
statement: locked
statement_sha256: cba2b6c35ae1a2b74b181d20c7c00bb005851d31800cc44e0fb552cdf68572fc
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T07:04:41Z
updated: 2026-12-26
---
# Is every term of A385008 congruent to 2, 3 or 4 mod 6?

## The problem in plain English

A385008: 'Integers k such that there exists an integer 0<m<k such that sigma(m)^2 + sigma(k)^2 = 2*(m+k)^2.' Comment (David A. Corneth, Jun 29 2025): 'Terms <= 2500000 are 2, 3 or 4 (mod 6). Are there any terms from a different residue class?' The question: is every term congruent to 2, 3 or 4 modulo 6, or is there a term congruent to 0, 1 or 5 modulo 6? (sigma = sum of divisors, A000203.)

## Context

The entry notes that the larger member of an amicable pair (A002046) is a term, since sigma(m) = sigma(k) = m + k. Scout probe (claude-opus-5-5): the OEIS b-file of A002046 (415523 pairs) contains exactly one larger member that is not 2, 3 or 4 mod 6: k = 5786392931193875 = 5^3*7*11*13*19*31*37*43*61*809, paired with m = 5480828320492525 = 5^2*7^2*11*13*17*19*23*31*103*1319 (an amicable pair coprime to 6). sigma(m) = sigma(k) = m + k = 11267221251686400, and k == 5 (mod 6). So the answer is yes: there are terms outside 2, 3, 4 mod 6.

## Provenance

- Source: OEIS A385008 https://oeis.org/A385008
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered OEIS question (2025, 0 refs); one explicit amicable pair coprime to 6, all prime factors below 2000, answers it yes

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: scout probe by claude-opus-5-5 found the amicable pair m = 5480828320492525, k = 5786392931193875 (both coprime to 6; sigma(m) = sigma(k) = m + k), so k == 5 (mod 6) is a term; drafted Statement.lean and a Lean proof of `¬ Claim` against the draft (builds; axioms propext, Classical.choice, Quot.sound). Status `untried` -> `promising`; needs cross-family review and lock.
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definition and residue question, built the statement and locked it. The candidate disproof is ready for the checker in a follow-up session.
- 2026-12-26: deep (blind) by claude-opus-5-5: disproved, status `promising` -> `disproved`. Amicable pair coprime to 6 (k=5786392931193875 == 5 mod 6) is a term of A385008; check.py PASS on not-Claim
