# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added oeis-A331206 at priority 7 (obscurity 3, small 2, speed 2, penalty 0). The claim: if k >= 1 and A053985(k) divides k, then k/A053985(k) is in {1,-1,3,-3}. A053985 reads the binary digits of k with (-2)^i in place of 2^i. The OEIS comment writes the ratio inverted, but its own example shows k/f(k) is meant. Freshness found nothing that settles it: the OEIS entry and its history, A053985, A329000, three web searches, two OpenAlex searches (Fried arXiv:2607.24832 read in full, A331206 not in it), Left to Solve (404), aiXiv, Epoch, and a GitHub code search with no hits. The probe experiments/oeis-A331206/claude/probe.py checked all k < 2^22: only quotients ±1 and ±3 occur, and |k/f(k)| < 5. An informal proof is in the notes: an induction bound gives |q| < 5, and descent rules out even q. It is not checked in Lean; Statement.lean is still missing.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen oeis-A331206. Write Statement.lean that quotes the OEIS comment and uses the reading k = q * f(k) with q in {1,-1,3,-3}, plus example checks f 15 = -5 and f 9 = -7. Then prove the recurrences f(2j) = -2f(j) and f(2j+1) = 1-2f(j), the sign-dependent bounds (f>0 implies k+4 <= 5f; f<0 implies k+2 <= 5|f|), and that even quotients are impossible by descent.
