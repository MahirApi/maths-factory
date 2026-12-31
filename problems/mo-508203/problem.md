---
id: mo-508203
title: Positivity of some q-series (newly minted)
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 3
score_speed: 1
score_penalty: 0
source: MathOverflow 508203
source_url: https://mathoverflow.net/questions/508203/positivity-of-some-q-series-newly-minted
upstream:
upstream_theorem:
lean_module: MathsFactory.Mo508203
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
# Positivity of some q-series (newly minted)

## The problem in plain English

Define A_m(q) := (1-q^2)(1-q^4)...(1-q^{2m-2}) / ((1-q)(1-q^3)...(1-q^{2m-1})) and B_m(q) := (1-q^4)(1-q^6)...(1-q^{2m}) / ((1-q)(1-q^3)...(1-q^{2m+1})). Write f(q) >= 0 if the Taylor series of f(q) at q=0 has non-negative coefficients. QUESTION (quoted): 'Suppose m>=2 be an integer. Suppose A_{m+1}(q)+qB_{m+1}(q)>=0. Then is it true that A_m(q)(1-q^{2n})/(1-q^{2n+1}) + qB_m(q)(1-q^{2n+2})/(1-q^{2n+3}) >= 0 for all n>=m?' The case n=m is exactly the hypothesis.

## Context

Asked by T. Amdeberhan on MathOverflow, 2026-02-16 (179 views, no answer or comments when fetched); an improvisation of his earlier MO positivity question. He adds that even the case m=3 would be of modest interest. Scout probe (claude, 2026-12-31): the claim appears FALSE. For m=6 the hypothesis A_7+qB_7>=0 holds for every coefficient (exact integer check over one full period L=45045, using that H(1-q^L) has only a simple pole at q=1, so H[i+L]-H[i]=7168 constant), yet for n=12 the coefficient of q^41 in A_6(1-q^24)/(1-q^25)+qB_6(1-q^26)/(1-q^27) is -2. For m=2..5 no failure for n<=m+60 up to degree 300; for m=9..12 the hypothesis itself fails. Scripts: experiments/mo-508203/claude/probe.py, hyp_period.py. Lean disproof needs a proof that all coefficients of A_7+qB_7 are nonnegative (infinite series), which is the hard part.

## Provenance

- Source: MathOverflow 508203 https://mathoverflow.net/questions/508203/positivity-of-some-q-series-newly-minted
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unanswered recent MO question with one precise coefficientwise claim; scout probe already finds an explicit counterexample (m=6, n=12, degree 41) with the hypothesis verified over a full period.

## Status history

- 2026-12-31: added, status `untried`.
- 2026-12-31: screen (blind) by MahirApi / claude-opus-5-5: already-solved, status `untried` -> `already-solved`. MO 508203 (Amdeberhan) already has a published answer, and the answer is NO. J. Chen's Zenodo preprint "Sixteen exceptions to a coefficientwise implication for two finite products" (2026-12-20, https://zenodo.org/records/25438453) cites this question. I checked by hand that its notation matches the problem's A_m and qB_m. Its Theorem 1.1 says the hypothesis holds exactly for 2<=m<=8, and under it the claim fails for exactly 16 pairs (m,n). The first failure is at m=6, n=12, where the q^41 coefficient is -4+2=-2. The preprint also proves the m=3 case Amdeberhan singled out. This matches our own
