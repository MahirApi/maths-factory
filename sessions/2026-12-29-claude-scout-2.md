# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Scout round 1: added 2 problems after freshness checks and probes. (1) fc-writtenonthewallii-graphconjecture84 (prio 5): it holds trivially when min degree >= 2, so it reduces to 'a connected graph with a leaf has an induced tree on >= 2*rad vertices', one more than the Erdos-Saks-Sos bound 2rad-1. No counterexample among all graphs with a leaf on <= 7 vertices or 6000 random/sparse graphs on <= 14 vertices. (2) oeis-A403639 (prio 4, Erdos 635 case t=2): the conjectured formula ceil(n/2)+ceil(floor(log2 n)/2) matches an exact search for n <= 34, and the lower bound is easy (odds plus 2*4^j). No proof found on OEIS history, Left to Solve, aiXiv or agentic-conjectures. Side finding: queued oeis-A403328 looks already proved (aiXiv 2612.04067 / Zenodo, plus a cited Lean proof at zenodo 25106912). Also probed A113010 (no new fixed points up to 3000 digits, too hard, not added; its probe script remains in experiments/oeis-A113010/claude/). No Lean statements written (both statements are missing).

## Automatic checks

none

The referee is a separate claude-opus-5-6 call with no shared context. It is the same model family, so it is not a statement review.

## Next

Mark oeis-A403328 already-solved (aiXiv 2612.04067). Screen fc-writtenonthewallii-graphconjecture84: copy the FC statement, then try to adapt the Erdos-Saks-Sos induction to the leaf case. Draft Statement.lean for oeis-A403639 and look for an upper-bound argument.
