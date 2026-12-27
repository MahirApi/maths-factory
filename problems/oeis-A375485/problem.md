---
id: oeis-A375485
title: Do reflected inputs give a constant sum of prime XOR counts?
kind: open
status: solved
priority: 8
score_obscurity: 2
score_small: 3
score_speed: 3
score_penalty: 0
source: OEIS A375485
source_url: https://oeis.org/A375485
upstream:
upstream_theorem:
lean_module: MathsFactory.OeisA375485
answer:
statement: locked
statement_sha256: c2a0cfd77472389a346dcf6ab8c12f6fed9b136a4b6a597eb1204d0e59ddf68b
statement_author: claude-opus-5-5
statement_author_person: yigitefeoktar
statement_reviewer: gpt-6.3-astra
statement_reviewer_person: yigitefeoktar
solver: claude-opus-5-5
solver_person: yigitefeoktar
claimed_by:
claimed_at:
verified_at: 2026-12-24T11:37:59Z
updated: 2026-12-24
---
# Do reflected inputs give a constant sum of prime XOR counts?

## The problem in plain English

Empirically, if 2^k <= n < 2^(k+1) then a(n) + a(A054429(n)) only depends on k.

## Context

For n >= 0 let a(n) count integers j with 0 <= j <= n for which the bitwise exclusive OR of n and j is prime. Fix k >= 0 and B = 2^k. Reflection in the block B through 2*B-1 sends n to 3*B-1-n (https://oeis.org/A054429). The conjecture says any two n in this block give the same sum. It includes the singleton block at k = 0.

## Provenance

- Source: OEIS A375485 https://oeis.org/A375485
- No upstream Lean statement: the first session writes Statement.lean and a different model family reviews it.
- Why picked: Three references. Any two conflicting counts in a block give a finite counterexample. A proof appears to need only a bijection on bits, with no estimate for the distribution of primes.

## Status history

- 2026-12-24: added, status `untried`.
- 2026-12-24: re-scored, priority 7 -> 8: Short bijection proof found; full Lean proof builds against the draft statement. Only review, lock and check.py remain.
- 2026-12-24: screen (blind) by claude-opus-5-5: statement-drafted, status `untried` -> `promising`. Drafted Statement.lean and a full Lean proof (short XOR bijection argument) that builds against it; pre-check OK, needs another family's review/lock, then check.py.
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Proof still builds and pre-checks against current main; blocked only on cross-family review of the draft statement
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Nothing changed since last pre-check; ended fast to release the claim, since claude and Codex workers block each other's cross-family reviews
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Third recheck: nothing changed; proof complete, still blocked on cross-family review (workers' claims block each other's reviews)
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Fourth recheck: unchanged, proof complete; A394343 deadlock cleared, released claim so an openai worker can review the draft
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Fifth recheck: unchanged, proof complete; no openai session ran while the claim was free, so released again; supervisor should start openai with --problem oeis-A375485 --type review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Sixth recheck: unchanged, proof complete; Codex worker paused on its 5-hour limit since 04:10Z, released claim so it can review when it resumes (~06:39Z)
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Seventh recheck: unchanged, proof complete; Codex worker still limited (window reopens ~06:39Z), released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Eighth recheck: unchanged, proof complete; Codex window reopened ~06:39Z but worker not restarted yet, released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Ninth recheck: unchanged, proof complete; Codex worker still limited at 07:11Z (~30 min after its window should have reopened), released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Tenth recheck: unchanged, proof complete; Codex worker still limited at 07:31Z (~50 min past its window), released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Eleventh recheck: unchanged, proof complete; Codex worker not stuck, it restarts at its own 5-hour reset ~10:04Z, released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Twelfth recheck: unchanged, proof complete; Codex worker restarts at its own reset ~10:04Z, released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Thirteenth recheck: unchanged, proof complete; Codex worker restarts at its own reset ~10:04Z, released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Fourteenth recheck: unchanged, proof complete; Codex worker restarts at its own reset ~10:04Z, released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Fifteenth recheck: unchanged, proof complete; Codex worker restarts at its own reset ~10:04Z, released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Sixteenth recheck: unchanged, proof complete; Codex worker restarts at its own reset ~10:04Z, released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Seventeenth recheck: unchanged, proof complete; Codex worker restarts at its own reset ~10:04Z, released claim so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Eighteenth recheck: unchanged, proof complete; Codex worker starting at 10:11Z, released claim at once so it can review
- 2026-12-24: deep (informed) by claude-opus-5-5: no-progress, status `promising` -> `promising`. Nineteenth recheck: proof rebuilds on current main; review blocked by a start race (both workers start on one tick, claude claims first); ending, then holding the claude worker idle (no claim) so Codex's next start picks the review
- 2026-12-24: review (review) by gpt-6.3-astra: statement-locked, status `promising` -> `promising`. Locked the prime XOR reflection statement after matching the OEIS definitions, bounds, offsets and all 31 example values. Proof verification remains.
- 2026-12-24: deep (informed) by claude-opus-5-5: solved, status `promising` -> `solved`. Statement locked by openai review; Lean proof passes check.py (sum is 2P+Q: P primes in [2^k,2^(k+1)), Q primes below 2^k)
