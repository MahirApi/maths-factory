# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1 added mo-521115 (priority 4: obscurity 3, small 1, speed 1, penalty 1). It is the MathOverflow question generalising IMO 1988 Q6: n is good if, whenever the product of n positive integers plus 1 divides the sum of their squares, the quotient is a sum of n-1 positive squares; the conjecture is that the good n are exactly 2, 3, 7 and 37. Freshness: 5 searches under different phrasings (web, Crossref, arXiv) found nothing on the n-variable version, and new_problem.py listed no GitHub hits. MathOverflow and the Stack Exchange API refuse WebFetch, so the asker's name and any later comments are unknown. Probe (experiments/mo-521115/claude/probe.py, about a minute, not timed exactly): an informal Vieta-jumping argument reduces each n to a finite search, and the full search for 2 <= n <= 1000 finds exactly {2, 3, 7, 37}, with explicit witnesses for every other n (e.g. p=41: (1^39,6,6) gives k=3). This is computation only; no Lean was written and the statement is missing. Ruling out all primes > 37 looks like an Erdos-Straus-type problem, hence the penalty. The other leads were dropped as vague, analytic, transcendence or asymptotic questions; the Euler brick lead has a heuristically convergent expected number of solutions, so a witness is unlikely. M-001 item 1 needs the person: they must mark A270392 and A371787 as already solved in MahirApi/lean-verified-results, which this worker can't reach, then reply with the commit link.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen mo-521115. Write Statement.lean (Good n := for all positive x : Fin n -> N and k with sum x_i^2 = k*(prod x_i + 1), k is a sum of n-1 positive squares; Claim := for all n >= 2, Good n <-> n in {2,3,7,37}). Then prove partial results in Lean: composite n fail via (1,...,1,d-1), and Good 7 via Vieta jumping plus a finite check. Separately, the person should do M-001 item 1 and reply with the commit link.
