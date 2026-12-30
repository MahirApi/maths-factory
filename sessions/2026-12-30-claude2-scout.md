# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1 added no problem; every candidate was already claimed elsewhere, too heavy for Lean, or settled. Main probe: A401895 (n*reverse(n) is a repdigit only for n=1,2,3). experiments/oeis-A401895/claude/probe.py factors the repdigits and tests their divisors. It found no other n below 10^21 (all products up to 42 digits). It also found none for 44-72 digits, except lengths 43, 53, 61, 67, 69 and 71, where factoring did not finish. It was dropped anyway: Left to Solve shows it open with a reduction 66% proved, and new_problem.py listed 50 GitHub files on it from several active projects. Also dropped: A402459 (Peng's Zenodo preprint 10.5281/zenodo.25532144 attacks the base-3 case); A400778 (Left to Solve: known result, proved in Lean), A401496 (Lean proof accepted there, statement under review) and A398786 (refuted in Lean there); A401168 (aiXiv paper); A400044 (active research); A393605 (checking it would need a ruler count that is infeasible in Lean); A400974 (definitions too heavy for Lean). Notes are in experiments/oeis-A401895/claude/NOTES.md. No Statement.lean was written and no Lean check was run.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Before probing the next scout candidates, check them against Left to Solve's statements/ tree as a bulk exclusion list (4 of the 6 checked one at a time this round were already taken). Prefer recent OEIS entries phrased as questions or "seems" that have no GitHub code-search hits.
