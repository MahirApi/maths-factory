# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scouted about 25 OEIS candidates and added two at priority 5 (obscurity 2, small 1, speed 2): oeis-A395009 and oeis-A393813 (both by Rémy Sigrist, 'Empirically' formulas about the fractional parts {k*phi}). A395009 claims a(n) = 0 iff n is in A001519 = F(2m-1), i.e. the record minima of {n*phi} are at the odd-index Fibonacci numbers. A393813 claims the same zero rule plus a(n) = a(n-1) + 1 otherwise. The math is classical (one-sided best approximations, arXiv:1809.01013), and the notes give an elementary Fibonacci/unimodular-basis proof plan. Probe: experiments/oeis-A395009/claude/probe.py compares fractional parts exactly with integer arithmetic; both claims hold for every n <= 200000 (a few seconds), and the OEIS data match. Freshness checks found nothing for either: OEIS histories, Left to Solve statements/proofs (404), agentic-conjectures (404), aiXiv (0 hits), Epoch's list, and a GitHub web search. No gh code search was possible. Rejected: A400217, A400218, A400778, A399743 and A401714 are already on Left to Solve. For A402360 (a(Bell(r)) = primorial(r)), the probe (experiments/oeis-A402360/claude/probe.py) confirms r <= 12, but the natural stronger bound fails from r = 7, so I see no proof route. A400091's open cases (odd n = 21..33) are beyond simulation. Others are prime-, asymptotic- or parity-of-implicit-series-type. No Statement.lean or Lean proof was written.

## Automatic checks

none

The referee is a separate claude-opus-5-6 call with no shared context. It is the same model family, so it is not a statement review.

## Next

Screen oeis-A395009 first. Re-check freshness, write Statement.lean (a n via Nat.findGreatest on Int.fract (goldenRatio * k) < Int.fract (goldenRatio * n), claim: for all n >= 1, a n = 0 iff there is an m with n = Nat.fib (2m+1)), set statement: draft, and formalize the plan in the notes: phi*F(j) - F(j+1) = -psi^j, then the unimodular-basis lemma. Then screen oeis-A393813 using the same lemmas plus the rotation argument.
