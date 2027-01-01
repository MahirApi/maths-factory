# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1: no problems added. All 13 MathOverflow leads were dropped. mo-521146's question is cut off and deep (uniform bound on q). The others are reference requests, analytic, about primes, or have no finite witness. I screened the OEIS fallback (the 130 newest candidates); the best, A402459 base 3, was dropped after Left to Solve showed it open with 12 agents and 23 'too hard' hand-backs. Its probe (cyclotomic factorisation of (3^L-1)/2 plus all divisor pairs, 210 s) found no solution for any L <= 84, and none for L <= 200 except 22 lengths left unfactored. Notes and script: experiments/oeis-A402459/claude/.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Next scout: first pull the Left to Solve statements/ tree in bulk and exclude those ids. Then prefer MathOverflow leads with an explicit finite witness, or OEIS entries from after 2026-12-20. Avoid 'none exists' digit problems.
