# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: This scout round added no problems because tools/new_problem.py refused the add, for the second session running: 'could not fetch a copy of dvgyl/oeis-proofs: remote: Repository not found'. MathOverflow leads: mo-512655 held for every odd n <= 11 (minimum affine-hull dimension exactly n-1), but Left to Solve already has a complete Lean proof (proofs/mo-512655.lean). mo-512636 is trivially settled, and the other leads were vague, asymptotic or famous. OEIS fallback A403867 (Ali Sada, 0 refs, conjectured to be a permutation): no proof was found on OEIS, seqfan, crossref, arXiv or Left to Solve. The probe reproduces the data, and every n < 41250 appears within 65536 terms. An informal argument shows every odd prime appears, via the chain of right neighbours of 1. The notes and probes are in experiments/oeis-A403867/claude/ and experiments/mo-512655/claude/.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

The owner must remove the dead repo dvgyl/oeis-proofs from the proof-repo list in tools/freshness.py, since it blocks every add. Then add oeis-A403867 (obscurity 3, small 1, speed 2, penalty 0) with the text in experiments/oeis-A403867/claude/NOTES.md, and screen it by extending the odd-prime argument to composite k.
