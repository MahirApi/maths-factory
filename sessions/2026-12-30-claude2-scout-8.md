# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout: added 3 fresh unanswered MathOverflow problems, each with freshness searches, a probe and a notes file. mo-519804, priority 6: domination number at most matching number minus minimum degree plus 2 for triangle-free graphs; exact check of 283,120 unequal blow-ups with n<=28 found no counterexample and 824 equality cases. mo-521121, priority 5: rowmotion convex order, rectangle vs trapezoid; reproduces the asker's H_2 and finds no failure for all 2<=a<=b with a+b<=22 (the asker had checked up to 16). mo-519876, priority 4: path minimizes survivor collision probability under random leaf removal; exact check of all trees with 4<=n<=11 found no violation. Dropped the Stern shifted-Hankel conjecture (arXiv 2612.26228; my check found nonzero for n<=300 except n=4) because arXiv 2612.42464 by the same author likely settles it; other leads were vague, analytic, prime-distribution or reference requests.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen mo-519804 first (highest priority, many equality cases, so try structured counterexample families and the asker's lemma), then mo-521121 (prove the a=2 case or the k=2 case).
