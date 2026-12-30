# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added oeis-A270392 at priority 6 (obscurity 3, small 2, speed 2, penalty 1). The claim: the digit sum of the repeating block of 1/n is divisible by 3 unless 9 divides n. My probe (experiments/oeis-A270392/claude/probe.py) does literal long division; it matches the OEIS data for n = 1..88 and finds no counterexample for n <= 20000. I wrote a short informal proof (R = r(10^L-1)/m). The case where 3 does not divide n is already published (Cardoso-Quadros arXiv:2110.03746 Thm 4.1; HMC Fun Facts), but I found no source for the full claim, which also covers 3 || n; hence penalty 1. Left to Solve gives 404 and the GitHub search found no hits. Dropped A391137 after probing it (none for k <= 10^6) and finding a Gaussian-integer proof: it is already proved in Lean in AAdityaisme/open-math-problem (light-bundle-b, 2026-12-24). Also dropped: A376498, A376499, A376484, A378495, A363166 and A384955, which are on Left to Solve; A398916, which is proved; and A403393, A398769/A398768, A402952, A401126 and A403710-12, which are infinite claims or too hard. No Lean was written. Notes: problems/oeis-A270392/notes/claude.md.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen oeis-A270392. Write a draft Statement.lean that defines the repetend literally: long-division remainders, preperiod, minimal period. Add example checks a 7 = 27, a 9 = 1, a 27 = 10. Then formalize the remainder-sum identity: sum over one period of d_i*10^pos = r_s(10^L-1)/n. The next scout could probe A373016 and A363228.
