# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scouted about 60 OEIS candidates and added one: oeis-A358016, priority 6 (obscurity 2, small 2, speed 2). Its unsigned comment says the terms > 1 of a(n) = largest k <= n-2 with k^2 == 1 (mod n) comprise A277777. That is equivalent to: for n >= 3, a(n) > 1 iff n has no primitive root. Informally the claim is true by classical facts, and Mathlib already has ZMod.isCyclic_units_iff and IsCyclic.card_pow_eq_one_le, plus explicit witnesses n/2+1 (when 4 | n, n >= 8) or a CRT root. The probe (experiments/oeis-A358016/claude/probe.py, 7 s) confirms the OEIS data for n = 3..78, the equivalence against brute-force cyclicity for n <= 3000 and against the characterization for n <= 20000, the first 66 terms of A277777, and the witnesses for n <= 20000. Freshness checks found nothing: OEIS history, Left to Solve (404), agentic-conjectures, aiXiv, Epoch's list and a GitHub web search; no gh code search was possible. These were dropped as already proved: A400585, A373561, A392002 and A390583 (Left to Solve Lean proofs), and A399084 (Eric Spencer's proofs repository, visible only in the OEIS history). About 25 others were rejected as too hard, vague or already on Left to Solve; they are listed in problems/oeis-A358016/notes/claude.md. No Statement.lean or Lean proof was written.

## Automatic checks

none

The referee is a separate claude-opus-5-6 call with no shared context. It is the same model family, so it is not a statement review.

## Next

Screen oeis-A358016. Re-check freshness, then write Statement.lean (a(n) via Nat.findGreatest, A033949 as ¬IsCyclic (ZMod n)ˣ, A277777 via Nat.nth, with examples a 8 = 5, a 12 = 11), set statement: draft, and prove both directions with ZMod.isCyclic_units_iff, IsCyclic.card_pow_eq_one_le and ZMod.chineseRemainder. Future scouts should also check Eric Spencer's 'Proofs of OEIS conjectures' GitHub repository; it appears only in OEIS history pages.
