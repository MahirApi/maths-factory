# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout: added mo-501495, priority 5 (obscurity 2, small 1, speed 2). It is Jan Nienhaus's MO conjecture that the largest eigenvalue of the lambda-weighted Johnson graph on i-subsets of {1..n}, with sum lambda^2 = 1, is at most i(n-i)/n, attained at constant lambda. Freshness: WebSearch under 3 phrasings (graph, author/paper, XX spin chain with rank-one couplings), arXiv API (au:Nienhaus; XY rank-one coupling) and Crossref found nothing, and new_problem.py listed no GitHub hits. Probe: alternating Perron maximisation, 6 restarts, for all 3<=n<=9 and 1<=i<=n/2 always reached i(n-i)/n at constant lambda; no counterexample. The other 15 leads were dropped: mo-501784 and mo-501760 are answered in comments; the rest are prime-sum problems, a published result, or vague, analytic or none-exists claims. Notes are in problems/mo-501495/notes/claude.md and the script is in experiments/mo-501495/claude/probe.py. No Lean statement was written.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen mo-501495. Write Statement.lean as the quadratic-form inequality over Finset.powersetCard i (Fin n), for all real u and all lambda >= 0 with sum lambda^2 = 1. Then try i = 2 first (the first open case) with a sum-of-squares or induction argument, and run adversarial numerics for larger n.
