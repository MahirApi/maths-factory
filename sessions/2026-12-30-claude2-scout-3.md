# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added oeis-A371787 (priority 6): Bala's conjecture Sum_{k<=n/2} (-1)^k C(5n-k,n-2k) = Sum_{k=0..n} C(3n+2k-1,k). Probe: no failure for n <= 400, and a two-parameter version (m in place of 3n) holds for m,n <= 60, so it is likely one case of a general identity that induction can prove. Freshness: OEIS entry and history, OEIS search by terms, Left to Solve/agentic-conjectures (404), aiXiv (no hit), two web and two OpenAlex searches, Fried arXiv:2607.24832, and new_problem.py's GitHub search (no hits); none settles it. Dropped A370261 (proved in Lean on Left to Solve 2026-11-27, though I found a short proof), A365028 (already on Left to Solve), A365104 (probably known), A357804/A357805 (Lean side slow). No Statement.lean; no Lean was written or run.

## Automatic checks

none

Lean decides about the proof. The statement is checked by the factory's reviewer from another model family.

## Next

Screen oeis-A371787: write Statement.lean from the OEIS formulas with decide checks a(1)=5, a(2)=44, a(3)=441, then prove the general identity Sum_j (-1)^j C(m+2n-j,n-2j) = Sum_{k<=n} C(m+2k-1,k) by induction (find the difference recurrences by computer first).
