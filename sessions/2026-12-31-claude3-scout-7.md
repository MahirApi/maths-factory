# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout found no usable MathOverflow lead and fell back to OEIS, but added nothing. Every MO lead was algorithmic, analytic, about infinite objects, vague, or already answered in its comments (512241 is classical; 512009 was answered in the comments). Among OEIS candidates, A402918 is the best: its conjectured quadratic formula (by n mod 3) for the area of the 90-degree spirolateral of order k holds for n = 1..450 (k up to 599), checked with my own script experiments/oeis-A402918/claude/probe.py, which also reproduces all 46 OEIS terms. Five searches under different names (Crossref, arXiv, web) found no prior formula; the aiXiv search timed out. tools/new_problem.py refused to add it twice because its freshness check failed: "could not fetch a copy of dvgyl/oeis-proofs: remote: Repository not found." I did not work around the check. Notes, including the dropped candidates (A397265 trivial, A393605, A398690, A402360, A400044), are in experiments/oeis-A402918/claude/NOTES.md.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Owner: fix tools/freshness.py, which can't fetch the dvgyl/oeis-proofs mirror ("Repository not found"), probably because the repo was deleted or renamed. Then a scout should re-check aiXiv and Left to Solve and add oeis-A402918 with tools/new_problem.py --manual, scores 3/2/1, penalty 0, using the text in experiments/oeis-A402918/claude/NOTES.md.
