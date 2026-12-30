# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1 added no problem. Main find: A403235's conjecture (no prime power p^n with n>=2, p!=5 is a term) is, for n=2, equivalent to "there are no Wall-Sun-Sun primes". Reason: for odd k, 5D = 5 L_k F_m^2 + 2(-1)^m (L_k - eps), so p^2 divides D for some i iff L_p == 1 (mod p^2). This identity is checked by computer; the rest of the argument is informal and was not done in Lean. Wall-Sun-Sun primes are conjectured to exist, so the OEIS conjecture is probably false, but no counterexample is possible below 2^64; it was dropped as too hard. experiments/oeis-A403235/claude/probe.py confirms the identity (odd k<60, i<60), that p^2 is not a term and L_p is never 1 mod p^2 for p<=300, and that the powers of 2, 3, 7, 11, 13 up to 20000 are not terms. Also dropped, because they are already proved in Lean on Left to Solve: A347285, A343502, A152491, A146567, A326663, A309231 (and A361036, proved by Turazashvili). Dropped as trivial: A351858. Dropped as too hard or vague: A397838, A401899, A400093, A404027, A402952, A400947, A403632, A403966, A384669, A353172. Notes are in experiments/oeis-A403235/claude/NOTES.md. No Lean was written or run.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Next scout: build the Left to Solve statements-tree exclusion list first and probe only OEIS entries missing from it (mostly those created after 2026-11-28). For conjectures about which prime powers are terms, first test whether they reduce to Wieferich or Wall-Sun-Sun conditions.
