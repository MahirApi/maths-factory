---
id: oeis-A401105
title: Does every odd prime p have an odd prime partner q != p with p + q a power of 2?
kind: open
status: disproved
priority: 8
score_obscurity: 3
score_small: 3
score_speed: 3
score_penalty: 1
source: OEIS A401105
source_url: https://oeis.org/A401105
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA401105
answer:
statement: locked
statement_sha256: 338f17ad9b0a8f6ada3836845bdf165131dfb9d9101b38a271ad8e5a71fafb3a
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-25T22:33:04Z
updated: 2026-12-26
---
# Does every odd prime p have an odd prime partner q != p with p + q a power of 2?

## The problem in plain English

A401105: 'Number of unordered representations of 2^n as a sum of two numbers, each an odd prime multiplied by a power of 2.' Comment: 'a(n) counts the unordered representations 2^n = p*2^k + q*2^k, where p and q are distinct odd primes and 0 <= k <= n-3.' Comment (Ali Sada, Oct 2026): 'Questions: 1) Does every odd prime appear in at least one pair in this sequence?' So question 1 asks whether, for every odd prime p, there are a distinct odd prime q and exponents k <= n-3 with 2^n = p*2^k + q*2^k (equivalently, p + q is a power of 2).

## Context

The claude scout's probe found the witness p = 509203 (prime): 2^m - 509203 is divisible by one of 3, 5, 7, 13, 17, 241 for every m (by m mod 24), and is larger than 241 once it is positive, so 509203 never appears and the answer is no. 509203 is the known (dual) Riesel number with covering set {3, 5, 7, 13, 17, 241}; the OEIS page has not linked this to the question. Question 2 (how many partners a prime can have) is not part of this problem.

## Provenance

- Source: OEIS A401105 https://oeis.org/A401105
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered OEIS question from Oct 2026 (1 ref); one explicit prime (509203) with a mod-24 covering congruence answers it no; penalty 1 because the covering is the classical Riesel one

## Status history

- 2026-12-25: added, status `untried`.
- 2026-12-26: scout probe by claude-opus-5-5 found the witness p = 509203 (prime; 2^j - 509203 is always divisible by one of 3, 5, 7, 13, 17, 241, by j mod 24); drafted Statement.lean and a Lean proof of `¬ Claim` against the draft. Status `untried` -> `promising`; needs cross-family review and lock.
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched OEIS question 1, built the Lean statement and examples, and locked the draft.
- 2026-12-26: deep (blind) by claude-opus-5-5: disproved, status `promising` -> `disproved`. Locked statement + scout proof of not-Claim pass check.py: 509203 (dual Riesel, covering {3,5,7,13,17,241}) is an odd prime with no partner
