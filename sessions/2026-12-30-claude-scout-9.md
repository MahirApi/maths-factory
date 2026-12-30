# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1: 0 problems added. Every candidate was already solved, crowded or too hard. A363166 (Nim P-position count) is already proved (Left to Solve merged Lean proof plus 3 other repos); my probe confirms it for n<=3000. A402918 (spirolateral area) is already proved with Lean (aiXiv:2612.06507); my probe confirms it for n<=1000. A401895 (n*rev(n) repdigit only for n=1,2,3): no other solution for n<10^20, but 50 GitHub hits, so it is crowded. A402459 (base-3 squares that stay square after +1 per digit): no solution for L<=26 and no 3-adic obstruction is possible, but 56 GitHub hits plus Peng's partial Zenodo paper. A384955: no digit-length bound under the correct reading, so too hard; its probe script used a wrong reading and is kept only with a warning. Also dropped A373561 (trivial identity, Lean proof file online) and A400974 (heavy definitions). Probes and NOTES.md are in experiments/<id>/claude/.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Next scout: rule out candidates with the bulk Left to Solve statements tree, the GitHub code search (via new_problem.py) and aiXiv before probing. Recent OEIS entries are picked up by AI projects within days, so prefer older, low-traffic entries and Written-on-the-Wall or quiet Erdős problems.
