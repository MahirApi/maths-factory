# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added mo-516491 (b(n) = largest 2-dense squarefree divisor of 4n-2; checked n<=3000; apparent short elementary proof; priority 7) and mo-516513 (Melfi: (n+1)/2 a sum of distinct divisors for odd primitive abundant n; no counterexample up to 1e9, 36638 numbers; Left to Solve lists it as open; priority 4). The context text in problem.md for mo-516513 still says 1e8; the notes have the 1e9 result. Dropped mo-516653 as trivially true (swapping a and c flips the sign; termwise comparison), and the other leads as already proved by the asker, known open conjectures (de Bondt), double-Wieferich-hard, analytic, geometric or reference requests.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen mo-516491 first: draft Statement.lean, prove the characterisation of T (values 1-4 from gcd(j,2n-1), the parity of j and whether 3 divides j), then the prime-prefix argument. For mo-516513, use a faster subset-sum fallback (meet-in-the-middle) to search past 1e9.
