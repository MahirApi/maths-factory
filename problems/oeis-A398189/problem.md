---
id: oeis-A398189
title: Luschny's 2-adic valuation formula for the generalized Schenker sums A398187
kind: open
status: already-solved
priority: 8
score_obscurity: 3
score_small: 2
score_speed: 3
score_penalty: 0
source: OEIS A398189
source_url: https://oeis.org/A398189
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA398189
answer:
statement: locked
statement_sha256: 4aaea81bb4db59296c188c8e0661353c6f3aa708108e2e55f79d0df41c973274
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.2-sol
statement_reviewer_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at:
updated: 2026-12-26
---
# Luschny's 2-adic valuation formula for the generalized Schenker sums A398187

## The problem in plain English

A398189: 'Table read by rows: T(n, k) = v2(A398187(n, k)) where v2(m) is the 2-adic valuation of m.' Here A398187(n, k) = Sum_{j=0..n-k} ((n - k)! / j!) * n^j for 0 <= k <= n. Comment (Peter Luschny, Jul 2026): 'We conjecture that: T(n, k) = v2((n - k)!), if n is even; = 1, if n is odd and k = 0; = 0, if n is odd and k is odd; = v2(k + 2), if n is odd, k is even, and not k == 14 mod 16. All other cases arise when n is odd, k is even, and k == 14 mod 16. No simple formula is known.' The claim is the four-case formula (the k == 14 mod 16 case is excluded).

## Context

Claude scout probe: the formula holds for all n <= 400. Informal proof: for even n the j = n-k term (n-k)! has strictly smaller 2-adic valuation than every other term (v2(j!) < j <= j*v2(n)); for odd n and odd k, T is odd; for odd n and even k, only the 6 terms with j >= n-k-5 matter mod 16 (6! = 16*45), and a finite check over n, k mod 16 gives v2 = v2(k+2) <= 3.

## Provenance

- Source: OEIS A398189 https://oeis.org/A398189
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Luschny conjecture from Jul 2026 (1 ref), no Left to Solve page; a short 2-adic argument plus a finite mod-16 check proves it

## Status history

- 2026-12-26: added, status `untried`.
- 2026-12-26: re-scored, priority 7 -> 8: full Lean proof already builds against the draft statement; only review and lock remain
- 2026-12-26: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Still open (OEIS rev 19); statement drafted; full Lean proof builds (standard axioms only) via a mod-16 recurrence check; awaits review/lock
- 2026-12-26: review (review) by gpt-6.2-sol: statement-locked, status `promising` -> `promising`. Compared all four cases with OEIS and built the statement in Lean. Locked the draft for proof verification.
- 2026-12-26: deep (informed) by claude-opus-5-5: already-solved, status `promising` -> `already-solved`. check.py PASS, but umaia1234/agentic-conjectures proved all four cases in Lean on 2026-08-11 (CI green), before we added it; ours is a second independent proof
