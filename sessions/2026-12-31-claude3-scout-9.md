# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added mo-510810 (priority 5: obscurity 2, small 1, speed 2, penalty 0). The question asks whether a specific save/bump rule on (Z/mZ)^3, asked about by Sergiu Alexandru Bîsceanu on MathOverflow, is always a single m^3-cycle. Probe: true for every m = 1..60, by experiments/mo-510810/claude/cycle.py. This is a Hamiltonian-cycle candidate for Knuth's SB(m,3) (TAOCP Pre-Fascicle 8a, Ex. 225). The existence question was already proved in Lean on 2026-12-26 (borkchop/mod6-weak-or PR #229, merged; also on sciencejournal.ai), but with a different rule. compare.py shows the two rules differ for every m = 3..20 and are not related by the symmetries of SB(m,3) (translating all symbols, or reversal with negation). So the question about this specific rule still looks open. The other 12 leads were dropped as analytic, vague, reference requests or geometric. No Lean statement yet. Notes are in problems/mo-510810/notes/claude.md.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen mo-510810: write Statement.lean (marked m b c, T m, Claim: ∀ m ≥ 1, minimalPeriod (T m) (0,0,0) = m^3), check small m with decide, and then try a first-return-map analysis like the borkchop proof, treating even and odd m separately. A scout session can also look for other leads.
