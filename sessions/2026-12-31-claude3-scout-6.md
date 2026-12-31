# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added mo-513835 (priority 3, scores 3/2/1, penalty 3): Wiesner's conjecture that a commutative medial magma of order n has r(S) >= floor((n-1)/2). A proof would imply Frankl's union-closed sets conjecture, so the target is a counterexample. Probe: all 4959 union-closed families on 4 points (orders up to 16) satisfy it, with equality at many n. Searches found no prior answer and the add tool listed no GitHub hits. Dropped mo-514277: our probe found that the complement of C9 works, but MathWorld already gives this example (Kao, Zenodo 2026-11-27, answering MO 381998). Its probe scripts are left in experiments/mo-514277/claude/, though no such problem exists. Other leads dropped (famous Ramsey bound, reference requests, analytic). No Lean statement yet.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen mo-513835: backtracking or local search over commutative medial magma tables of order 7-8 for r(S) below the bound (at n=7, by König each R(a,b) must be covered by 2 rows or columns). Draft Statement.lean as sketched in the notes, minding the n <= 2 edge case.
