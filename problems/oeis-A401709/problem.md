---
id: oeis-A401709
title: Does gcd(sigma(n), product of divisors of n) divide A401709(n)?
kind: open
status: solved
priority: 7
score_obscurity: 2
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A401709
source_url: https://oeis.org/A401709
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA401709
answer:
statement: locked
statement_sha256: b610e8b5479f1dc38888a3ff5cc43bf834c212fc3f7b7a91ec5661f55325fba7
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-26T02:05:07Z
updated: 2026-12-26
---
# Does gcd(sigma(n), product of divisors of n) divide A401709(n)?

## The problem in plain English

A401709: 'a(n) = sigma(n)/d, where d is the largest divisor d of sigma(n) that is relatively prime with n.' Formula section (Antti Karttunen, Nov 2026): 'Apparently, A306682(n)|a(n), for all n.' A306682: 'a(n) = gcd(sigma(n), pod(n)) where sigma(k) = the sum of the divisors of k (A000203) and pod(k) = the product of the divisors of k (A007955).'

## Context

Informal proof from the claude scout: every prime factor of pod(n) divides n, and d is coprime to n, so d is coprime to pod(n) and to g = gcd(sigma(n), pod(n)). As g | sigma(n) = a(n)*d, g | a(n). Checked by computation for n <= 20000. The same argument proves the sibling claim in A401375 (= d): 'apparently, a(n)|A244669(n)', A244669(n) being the denominator of pod(n)/sigma(n) = sigma(n)/g; that one is not part of this problem.

## Provenance

- Source: OEIS A401709 https://oeis.org/A401709
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Unproved 'Apparently' divisibility in a Nov 2026 OEIS entry (3 refs), not on Left to Solve or TrureTuring; a coprimality argument settles it and the Lean proof is short (Nat.Coprime.dvd_of_dvd_mul_right)

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: re-scored, priority 7 -> 7: Screen confirmed: complete Lean proof builds against the draft statement on the first try; only the cross-family lock remains
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 8); drafted Statement.lean with decide data checks for A000203/A007955/A401375/A401709/A306682; complete Lean proof against the draft (d is coprime to pod(n), so gcd(sigma,pod) | sigma = a*d gives the divisibility); standard axioms; awaits cross-family lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Matched the OEIS definitions, positive index range, divisibility direction, and all five example lists. Statement built in Lean and was locked as written.
- 2026-12-26: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Still open (OEIS rev 8); check.py PASS on the locked statement with the unchanged screen-session proof: gcd(sigma(n),pod(n)) | A401709(n) for all n>=1
