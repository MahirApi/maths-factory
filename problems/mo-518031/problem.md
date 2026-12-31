---
id: mo-518031
title: A divisibility criterion for integer polynomials
kind: open
status: too-hard
priority: 4
score_obscurity: 3
score_small: 0
score_speed: 1
score_penalty: 0
source: MathOverflow 518031
source_url: https://mathoverflow.net/questions/518031/a-divisibility-criterion-for-integer-polynomials
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo518031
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
# A divisibility criterion for integer polynomials

## The problem in plain English

Quoted from the question: "For $P\in\mathbb Q[x]$, $\|P\|$ denotes the sum of the absolute values of its coefficients. Let $P,Q\in\mathbb{Z}[x]$, and $P(n)\mid Q(n)$ for every integer $n\in[0,(\deg(P)+1)\times\|P\|+(\deg(Q)+1)\times\|Q\|]$. (with the convention $0\mid m\iff m=0$) Question. Is it true that $P\mid Q$ in $\mathbb{Q}[x]$?" In plain words: if the integer value P(n) divides Q(n) at every n = 0, 1, ..., (deg P + 1)||P|| + (deg Q + 1)||Q||, must P divide Q as polynomials over the rationals? A yes is a theorem for all P, Q; a no is one explicit pair (P, Q).

## Context

Asked by Dattier on MathOverflow (2026-11-20, 241 views, no answer). The asker notes that P(n) | Q(n) for infinitely many n classically forces P | Q in Q[x], and that the smaller bound ||P|| + ||Q|| is not enough: P = x+2, Q = x^14 - x^2 has P(n) | Q(n) for 0 <= n <= 5 but Q(-2) = 16380 != 0. Comments only discuss using a symmetric range [-N, N] or any block of N+1 consecutive integers instead of [0, N]; nobody answered. The statement uses natural degree (deg 0 = 0 for the zero polynomial) and Lean's Int divisibility, where 0 | m iff m = 0, matching the stated convention.

## Provenance

- Source: MathOverflow 518031 https://mathoverflow.net/questions/518031/a-divisibility-criterion-for-integer-polynomials
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Precise yes/no question about integer polynomials, unanswered on MathOverflow; a counterexample is one explicit pair, a proof is elementary (resultants, lcm of values); no counterexample in 13.1M small pairs.

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: re-scored, priority 6 -> 4: Screen round 1 (claude): ~40M (P,Q) pairs plus two/three-term linear sweeps, no counterexample, runs at most 37.5% of the bound; even the two-term linear monic subcase needs arithmetic beyond size bounds, so no short proof or Lean route in sight.
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: statement-drafted, status `untried` -> `too-hard`. I drafted the statement and searched hard for a counterexample, but found none and found no route to a proof. The new MathsFactory/Mo518031/Statement.lean is a draft; it builds, with three checks of the asker's example: ‖x+2‖ = 3, ‖x^14−x^2‖ = 2 and bound = 36. I did not edit problem.md, which is not my file, so `statement: draft` and `statement_author: claude-opus-5-5` still need to be set there. The searches covered about 26M (P, Q) pairs this round, about 40M including the scout round. They used sparse high-degree Q (deg Q up to 150) against linear, quadratic and sparse P (deg P up to 12). 
