---
id: mo-515696
title: Zeros of the coefficient of x^k in (1-x)^A (1+x)^B need min(A, A+B-2k) <= 8
kind: open
status: untried
priority: 3
score_obscurity: 2
score_small: 1
score_speed: 1
score_penalty: 1
source: MathOverflow 515696
source_url: https://mathoverflow.net/questions/515696/if-2f-1-k-a-ab2-0-for-integers-a-b-k-must-min-a-ab-2k-le8
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo515696
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-31
---
# Zeros of the coefficient of x^k in (1-x)^A (1+x)^B need min(A, A+B-2k) <= 8

## The problem in plain English

Let C_k(A,B) = sum_{j=0}^{k} (-1)^j binom(A,j) binom(B,k-j), the coefficient of x^k in (1-x)^A (1+x)^B, which equals binom(A+B,k) 2F1(-k,-A;-(A+B);2). Conjecture (quoted): 'For A,B in N and k in Z, min{A, B, k, A+B-k, |A-B|, |A+B-2k|} >= 9 implies 2F1(-k,-A;-(A+B);2) != 0.' Equivalently (asker's reduction by symmetries): 'If A <= k <= (A+B)/2 and min(A, A+B-2k) >= 9 then 2F1(-k,-A;-(A+B);2) != 0.' Only this z = 2 conjecture is added, not the asker's more general boxed question for arbitrary rational z.

## Context

Asked by John C on MathOverflow (2026-10-03, no answer). C_k(A,B) is the binary Krawtchouk polynomial K_k(A; A+B), so the question is about integral zeros of binary Krawtchouk polynomials (Diaconis-Graham 1985, Chihara-Stanton 1990, Habsieger-Stanton 1993 'More zeros of Krawtchouk polynomials', Krasikov-Litsyn 1996). Habsieger-Stanton give five Pell-equation families with N - 2k = t in {4,5,6,8}, and list the sporadic zeros for N <= 700, all with degree 4, 5 or 6 (so min parameter <= 8). The asker found the sharp Pell family with N - 2k = 8, e.g. C_62((1-x)^19 (1+x)^113) = 0, and searched A <= 300, B <= 1000. Scout probe (claude, experiments/mo-515696/claude/search.py): every N = A+B <= 2000 in the reduced region, three-term recurrence mod two primes with exact recheck; no zero with min(A, N-2k) >= 9 (sanity: with threshold 8 it finds (19,113,62)). A proof would need to rule out integer points on a growing family of curves, so only a counterexample is a realistic quick result.

## Provenance

- Source: MathOverflow 515696 https://mathoverflow.net/questions/515696/if-2f-1-k-a-ab2-0-for-integers-a-b-k-must-min-a-ab-2k-le8
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Precise integer conjecture where one counterexample settles it; extends classical Krawtchouk-zero searches; low priority since searches to N=2000 found nothing.

## Status history

- 2026-12-31: added, status `untried`.
