# Scout: scout by claude-opus-5-5 (worker claude2)

Outcome: scouted. Status: untried.

This session was started at 08:57 UTC, stopped by the control thread partway through (its work
was saved on the local branch `local/scout-draft-2027-01-02`) and finished later the same day by a
fresh run of the same worker, which restored the draft, re-ran both probes and redid the
freshness checks.

## Rounds

- Round 1: Added oeis-A404070 (priority 7: obscurity 3, small 2, speed 2, penalty 0). Zoltán
  Baranyi's entry (Dec 24 2026, approved Jan 01 2027, no references): k with
  tau(k) >= max_{m<=k} tau(m)/2. Comment: "It seems that the last odd term in the sequence is
  a(1759) = 45045, and that all subsequent terms are even." Freshness: OEIS history clean;
  `tools/freshness.py` has 7 hits in lefttosolve2/open-math-agents, all hexadecimal data
  literals that happen to contain the digits 404070 (checked by hand); Left to Solve,
  agentic-conjectures, aiXiv and Epoch's list have nothing. Probe
  (experiments/oeis-A404070/claude/probe.py, ~3 s): sieve to 10^6 confirms a(1759) = 45045 and no
  later odd term; odd divisor-count records to 10^18 all fail the condition. An elementary
  reduction (swap a prime power q^f for the largest power of 2 below it) shows an odd term must be
  3^a 5^b 7^c 11^d 13^e with a<=3, b<=6, c<=2, d<=1, e<=1; the 173 such numbers above 45045 all
  fail. So the claim has an informal proof plus a finite check (notes/claude.md).
- Round 2: Added oeis-A371569 (priority 6: obscurity 3, small 2, speed 1, penalty 0). Robert
  Israel's entry (2024, 0 references) asks whether a prime where the 5-step recurrence has a
  single minimal period mod p, with x^5 - x^4 - x^3 - x^2 - x - 1 reducible mod p, can have a
  non-split factorization. Freshness: OEIS history, Israel's linked 2-page note (read in full: it
  gives the period criterion, not this case), `tools/freshness.py` (0 hits), Left to Solve,
  agentic-conjectures, aiXiv, Epoch's list and a web search: no answer anywhere. Probe
  (experiments/oeis-A371569/claude/probe.py, ~50 s): brute force for p <= 7 and factor patterns
  for odd p < 10^5. Informal proof that the answer is no: every irreducible factor f of C has
  K(f) = T (the single period); a linear factor forces T | p-1, so every factor divides
  z^(p-1) - 1, which splits; without a linear factor the only shape is 2 + 3, and T | p^2-1,
  T | p^3-1 give T | p-1 again (notes/claude.md).

## Dropped leads

None new in this run: the session was finished with the two candidates it had already probed,
to keep usage low after the earlier stop.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

- oeis-A404070: write Statement.lean (decide with the reviewer whether to include the index
  a(1759) = 45045, which costs a large kernel computation, or only "45045 is a term and every
  later term is even"), then formalize the reduction and the 173 explicit witnesses.
- oeis-A371569: write Statement.lean literally (shift map on `Fin 5 → ZMod p`,
  `Function.minimalPeriod`, reducible vs `Splits`), then formalize the four-step argument in the
  notes; step 1 (the period of the vector built from an irreducible factor f equals K(f)) is the
  main work.
