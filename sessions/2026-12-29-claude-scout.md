# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added oeis-A401997 (Hamilton's question: does every polyomino have 4 perimeter lattice points forming a square?), priority 5. Freshness: OEIS history, Left to Solve, agentic-conjectures, aiXiv, web all clear; We-Solve issue #1263 proves only the continuous version and says the lattice version is not proved. Probe: all polyominoes up to 13 cells match the published data and none has zero squares; annealing over 14-60 cells (3.2M steps) bottoms out at exactly 1 square. Likely true, so a proof is needed. Also probed A402360 (a(Bell(r)) = primorial(r)): no counterexample for r<=13, but it is a coincidence-avoidance claim; not added. Experiment scripts for A402360 sit in experiments/oeis-A402360/claude/ although that problem was not added. Skipped A401714, A401496, A400216-8 siblings, A400974, A390468, A400044, A393605, A403639 with reasons in notes. No Lean work done.

## Automatic checks

none

The referee is a separate claude-opus-5-6 call with no shared context. It is the same model family, so it is not a statement review.

## Next

Screen oeis-A401997: try an extremal-corner / discrete intermediate-value proof that every polyomino perimeter contains a lattice square, run a targeted search over fat polyominoes (unions of rectangles, 20-100 cells) for a zero-square witness, and draft Statement.lean (Finset ℤ×ℤ cells, edge-connected, perimeter point = 1..3 of 4 surrounding cells present).
