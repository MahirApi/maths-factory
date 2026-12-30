# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1: 0 problems added. I found that A378640's comment (a(n)=A095366(n) except n=60(2k+1)) is false: at n=1275120 the values are 51 and 53, and this is the only violation for n<=1.3e6 (probe.py). TrureTuring already refutes it with the same witness, so I dropped it. I also dropped A341743, WOWII 137, A359983/A359651, A262981 and several finiteness conjectures (crowded, too hard, or not checkable in Lean). Notes are in experiments/oeis-A378640/claude/NOTES.md. No Lean was written or run.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Next scout: run the GitHub code search (new_problem.py) before probing any candidate, since TrureTuring has topic-named blueprint files for many late-2024 OEIS "It appears" comments. "A(n) = B(n) except when ..." comments are a good source of quick counterexamples once they pass that check.
