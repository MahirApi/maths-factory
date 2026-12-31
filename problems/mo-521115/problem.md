---
id: mo-521115
title: Generalised IMO 1988 Q6: is the property true exactly for n = 2, 3, 7, 37?
kind: open
status: too-hard
priority: 3
score_obscurity: 3
score_small: 1
score_speed: 1
score_penalty: 2
source: MathOverflow 521115
source_url: https://mathoverflow.net/questions/521115/a-generalization-of-imo-1988-problem-6-are-2-3-7-and-37-the-only-solutions
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo521115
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
# Generalised IMO 1988 Q6: is the property true exactly for n = 2, 3, 7, 37?

## The problem in plain English

Quoted from the question: "Determine all integers $n\geq 2$ for which the following property holds: For any positive integers $x_1,x_2,\ldots,x_n$, if $$ k=\frac{\sum_{i=1}^{n}x_i^2} {\prod_{i=1}^{n}x_i+1}\in\mathbb Z, $$ then there exist positive integers $y_1,y_2,\ldots,y_{n-1}$ such that $$ k=\sum_{j=1}^{n-1}y_j^2. $$ ... Conjecture: We conjecture that the property holds if and only if $n\in\{2,3,7,37\}$." In plain words: call n good if, whenever the sum of the squares of n positive integers is divisible by their product plus 1, the quotient is a sum of n-1 squares of positive integers. The claim is that the good n are exactly 2, 3, 7 and 37.

## Context

Asked on MathOverflow on 2026-12-30 (asker's name not visible: mathoverflow.net and the Stack Exchange API refuse WebFetch); no answer when fetched. n = 2 is IMO 1988 Problem 6; n = 3 is due to Sam Vandervelde ('A Rational Function Whose Integral Values Are Sums of Two Squares'). The asker says no composite n is good (indeed for n = de with 1<d<n, x = (1,...,1,d-1) gives k = d + e - 2 < n-1) and that a computer search of 2 <= n < 10^8 finds only 2, 3, 7, 37. They ask for a general argument that rules out every prime p > 37. Vieta jumping (replace x_i by k*prod_{j!=i} x_j - x_i) keeps k, so each n is decidable by a finite search over minimal solutions; ruling out all primes > 37 looks like an Erdos-Straus-type 'every prime has a representation' problem (e.g. (1,...,1,a,b) works when ab+1 divides p-2+a^2+b^2).

## Provenance

- Source: MathOverflow 521115 https://mathoverflow.net/questions/521115/a-generalization-of-imo-1988-problem-6-are-2-3-7-and-37-the-only-solutions
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Fresh unanswered MO question with one precise elementary Diophantine claim; probe reproduces {2,3,7,37} for n<=1000; a single n can be settled by Vieta jumping plus a finite check

## Status history

- 2026-12-30: added, status `untried`.
- 2026-12-31: re-scored, priority 4 -> 3: Full claim needs every prime p>37 to have a witness: the simplest family (1^(p-2),a,b), a<=b<=600, leaves 84 primes in [41,2e5] uncovered (count grows slowly), so a uniform proof is an Erdos-Straus-type covering problem, open in spirit; plus Good 7 and Good 37 need a Vieta-jumping formalisation.
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. Freshness: nothing found settling the conjecture (MO thread itself unreadable via WebFetch). Drafted Statement.lean (Good n; Claim: ∀ n ≥ 2, Good n ↔ n ∈ {2,3,7,37}) with decide sanity examples; set statement: draft. Proved in Lean (ClaudeComposite.lean, builds): no composite n is good, and n=5 is not good. Computation: family (1^(p-2),a,b), a≤b≤600, leaves 84 primes in [41,2e5] uncovered, so ruling out all primes >37 looks like an Erdős–Straus-type open problem; re-scored penalty 2, priority 3.
