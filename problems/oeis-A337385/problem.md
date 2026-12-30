---
id: oeis-A337385
title: Odd k with sigma(S(k)) >= 2*S(k) (S = prime shift): are all terms divisible by 255255?
kind: open
status: already-solved
priority: 7
score_obscurity: 3
score_small: 3
score_speed: 2
score_penalty: 1
source: OEIS A337385
source_url: https://oeis.org/A337385
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA337385
answer:
statement: locked
statement_sha256: 09066e8ee5434febf02c335550fe6cc1dcc0a6036c16bd018449d2ef134d98f5
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T21:31:40Z
updated: 2026-12-27
---
# Odd k with sigma(S(k)) >= 2*S(k) (S = prime shift): are all terms divisible by 255255?

## The problem in plain English

A337385: 'Odd numbers k for which A003973(k) >= 2*A003961(k).' Here A003961 is the prime shift S (completely multiplicative, S(prime(i)) = prime(i+1); the PARI program replaces each prime factor p by nextprime(p+1)) and A003973(k) = sigma(S(k)). Data: 334639305, 1003917915, 1265809545, ... (26 terms, the last 4350310965; the b-file has the same 26). Comment on the page (Hugo Pfoertner, Sep 24 2020): 'Apparently, all terms are divisible by 255255 = 3*5*7*11*13*17.' The claim to settle: every odd k with sigma(S(k)) >= 2*S(k) is divisible by 255255.

## Context

Expected answer: false. k = 8562829275 = 3^3*5^2*7*11*13*19*23*29 is odd, S(k) = 5^3*7^2*11*13*17*23*29*31 = 307877945375 has sigma = 619531960320 >= 2*S(k) (abundancy 2.0123), and 17 does not divide k (k mod 255255 = 45045). An exhaustive branch-and-bound search shows it is the smallest counterexample: a(45), the only term up to 9*10^9 not divisible by 255255. The mathematics is not new: S(k) is a(65) of A115414 (odd abundant numbers not divisible by 3), whose b-file has many terms not divisible by 5*7*11*13*17*19, and S maps odd numbers onto numbers coprime to 6; Pfoertner's remark only reflects the 26 known terms of A337385. Probe: experiments/oeis-A337385/claude/probe.py.

## Provenance

- Source: OEIS A337385 https://oeis.org/A337385
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: One reference; Pfoertner's 2020 'Apparently' divisibility remark is refuted by one explicit 10-digit term (the witness sits in A115414's b-file, hence penalty 1); not on Left to Solve, TrureTuring, agentic-conjectures, Epoch's list or aiXiv

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: scout probe by claude-opus-5-5 found the witness k = 8562829275 = 3^3*5^2*7*11*13*19*23*29 (a term, since sigma(S(k)) = 619531960320 >= 2*S(k), S(k) = 307877945375; not divisible by 17); drafted Statement.lean and a Lean proof of `¬ Claim` against the draft. Status `untried` -> `promising`; needs cross-family review and lock.
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definitions and divisibility claim, built the statement and its examples in Lean, and locked it.
- 2026-12-27: deep (blind) by claude-opus-5-5: disproved, status `promising` -> `disproved`. Control finishing step after the cross-family lock: tools/check.py PASS on the locked statement and the existing proof (written in the earlier screen session).
- 2026-12-30: owner: status `disproved` -> `already-solved`. Not a new result: snapss-dev/discoveries published the same counterexample 8562829275 on 2026-11-11, before this problem was added here. Found by the owner's freshness sweep of all published results (docs/architecture.md, 23). Our Lean disproof still passes check.py and stays as a second, independent one.
