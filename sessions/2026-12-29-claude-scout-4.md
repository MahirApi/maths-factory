# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scouted about 30 OEIS candidates and added one: oeis-A403651, priority 7 (obscurity 3, small 2, speed 2). It is a greedy sequence that avoids -2a(k)+2a(k+1)+2a(k+2), and the conjecture is that the number of terms <= 12*2^m-1 equals 9*2^m - F(m). Freshness checks found nothing: OEIS history, Left to Solve, agentic-conjectures, aiXiv and web searches; no gh code search was possible. My probe reproduces the data and confirms the formula for every m <= 18 (x up to 3,145,727). It also found that the exceptions (excluded 2 mod 4, included 0 mod 4) come in clusters that roughly double in scale, which points to an induction proof. I probed A395621 (no counterexample for k <= 60000 under either reading, but it is probably true and has no proof handle) and did not add it. A400778 and A397732 are probably already proved, A401168 is already on aiXiv, and A400974, A402459 and A401895 are poor fits; none was added. Notes are in problems/oeis-A403651/notes/claude.md.

## Automatic checks

none

The referee is a separate claude-opus-5-6 call with no shared context. It is the same model family, so it is not a statement review.

## Next

Screen oeis-A403651. Write Statement.lean (the greedy sequence through a membership predicate, plus the count claim), then try to prove the doubling cluster structure of the exceptions by induction. The excluded/included lists from experiments/oeis-A403651/claude/probe.py are the starting point. A later scout should look for more candidates; the queue now has 8 untried problems.
