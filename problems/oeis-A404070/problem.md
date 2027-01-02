---
id: oeis-A404070
title: A404070: the last odd term is 45045
kind: open
status: untried
priority: 7
score_obscurity: 3
score_small: 2
score_speed: 2
score_penalty: 0
source: OEIS A404070
source_url: https://oeis.org/A404070
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA404070
answer:
statement: missing
statement_sha256:
statement_author:
statement_author_person:
statement_reviewer:
claimed_by:
claimed_at:
verified_at:
updated: 2027-01-02
---
# A404070: the last odd term is 45045

## The problem in plain English

A404070 lists the positive integers k such that tau(k) >= max_{m <= k} tau(m) / 2, where tau(k) is the number of divisors of k (A000005). The entry's comment (Zoltán Baranyi): "It seems that the last odd term in the sequence is a(1759) = 45045, and that all subsequent terms are even." In other words: 45045 is the 1759th term, and no odd k > 45045 satisfies 2*tau(k) >= max_{m<=k} tau(m).

## Context

Entry created 2027-01-01 (0 references). The same entry has a second, separate comment, 'it seems that a(n) > 2*n for all n > 85'; that one is NOT part of this problem. Scout probe (experiments/oeis-A404070/claude/probe.py, about 5 s): a direct sieve to 10^6 confirms a(1759) = 45045 and no odd term in (45045, 10^6]; odd divisor-count records up to 10^18 all satisfy 2*tau < max tau (closest ratio 1.125 at 135135). The scout also found an elementary reduction (see notes/claude.md): replacing a prime power q^f of odd k by the largest power of 2 not exceeding it more than doubles tau whenever q >= 17, or 13^2, 11^2, 7^3, 5^7 or 3^4 divides k (for 3^4 replace 3^2 by 2^3); this leaves 336 odd numbers 3^a 5^b 7^c 11^d 13^e (a<=3, b<=6, c<=2, d<=1, e<=1, largest 2956078125), and the 173 of them above 45045 all fail the condition. So the claim looks provable by this reduction plus a finite check. The index part a(1759) = 45045 needs a count of the terms up to 45045, which is a large computation for Lean's kernel.

## Provenance

- Source: OEIS A404070 https://oeis.org/A404070
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Created 2027-01-01, 0 refs; an elementary reduction leaves a finite check, so a full Lean proof looks reachable

## Status history

- 2027-01-02: added, status `untried`.
- 2027-01-02: freshness check: the search of GitHub, unindexed proof repos and Zenodo for A404070 found 7 hit(s) in lefttosolve2/open-math-agents; reviewed: All 7 code-search hits (lefttosolve2/open-math-agents proofs for oeis-a060324 and oeis-a305884, reductions/OeisA160324) contain the digits 404070 only inside hexadecimal data literals; none concerns A404070. Web search found nothing either.
