# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round: added 2 MathOverflow problems, each probed and scored (priority 5 each). mo-519774 (Philip Weiss) asks whether the Lovász–Winkler last-vertex matrix tells graphs apart, apart from the known C_n/K_n pair. My exact-fraction probe over all connected graphs with up to 6 vertices found only the K_n/C_n collision. Others had already checked up to 11 vertices, so speed is scored 1. mo-519638 (Philip Weiss) asks whether {1/n : n>=4} can be partitioned into triples with x+y=z. My exhaustive search reproduced the asker's obstructions exactly: impossible from 1/2 (fails at 1/83) and from 1/3 (fails at 1/11). From 1/4 a simple depth-first search stalls near 1/269 within 10^6 nodes; this proves no obstruction. A compactness argument reduces the question to covering every finite prefix. Freshness for both: arXiv API, Crossref and web searches under several phrasings, plus Left to Solve (404). new_problem.py listed no GitHub hits, and nothing found settles either question. I dropped the other leads: prime or Goldbach-type questions (mo-519803, mo-519715), questions that are famous, analytic, transcendence or geometric (519798, 519763, 519731, 519687, 519682, 519644, 519662, 519610, 519630), the non-math 519626, and arXiv papers whose open questions they already settle (2612.21248, 2612.23850, 2612.21372). Notes are in problems/<id>/notes/claude.md and scripts in experiments/<id>/claude/probe.py. Nothing was proved or formalized; both statements are still missing.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen mo-519638 (draft a Lean statement as a function n ↦ triple with partition conditions; try a smarter search or explicit construction) or mo-519774 (search structured families beyond 11 vertices; draft a statement defining last-vertex probabilities via the subset-state linear recursion).
