# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added oeis-A373016 at priority 8 (obscurity 3, small 2, speed 3, penalty 0). The claim: the fixed points of a(n) = least k >= 1 with 3n^2+2n+k a square are the positive terms of A007654 (the sample standard deviation of 1..k is an integer). Probe experiments/oeis-A373016/claude/probe.py matches the OEIS data and finds the fixed points for n <= 10^6 are exactly 3, 48, 675, 9408, 131043, as claimed. A three-line informal proof is in the notes. Freshness: web, OpenAlex, OEIS history and Left to Solve found nothing, and there were no GitHub hits. Dropped A363228 because it is a one-line corollary of Lengyel's published formula for the 2-adic valuation of Fibonacci numbers. No Lean was written.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen oeis-A373016. Write Statement.lean with a(n) via Nat.find (k >= 1) and A007654 defined literally as the sample variance of 1..k (k >= 2) being a natural square in Q, plus examples a 1 = 4, a 2 = 9, a 3 = 3. Then prove: a n = n iff 3n(n+1) is a square, iff n(n+1)/12 is a square (Nat.find_eq_iff, nlinarith).
