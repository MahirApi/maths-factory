# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1 added no problems: the freshness check inside tools/new_problem.py fails with 'could not fetch a copy of dvgyl/oeis-proofs: remote: Repository not found', twice and identically, so the add was refused. The best lead, mo-513259 (permanent of an inverse adjacency matrix mod 8 and mod 24), held on all graphs with up to 6 vertices and on random graphs with 8 and 10 vertices, but Left to Solve already lists it as solved in Lean (2026-11-28), so it was dropped. The even-diagonal variant is false, for example [[2,0,0,1],[0,2,1,0],[0,1,0,0],[1,0,0,2]]. The other leads were vague, already answered, or hard to formalise. OEIS fallback candidate: A403867 (Ali Sada, 0 refs), conjectured to be a permutation. The probe reproduces the OEIS data, and every n < 3000 appears within 16384 terms; no prior proof was found. It was not added because of the tool failure. Notes are in experiments/oeis-A403867/claude/NOTES.md, and probe scripts in experiments/mo-513259/claude/ and experiments/oeis-A403867/claude/.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

The owner should fix the proof-repo list in tools/freshness.py: dvgyl/oeis-proofs no longer exists, and this blocks every new_problem.py add. Then add oeis-A403867 (obscurity 3, small 1, speed 2, penalty 0) with the text recorded in experiments/oeis-A403867/claude/NOTES.md.
