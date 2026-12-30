# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added oeis-A400369 at priority 4 (obscurity 2, small 1, speed 2, penalty 1). The conjecture says a(n) >= a(k)-1 for k < n, where a(n) is the fewest vertices of a graph with exactly n triangles. This is the same as: every t <= C(m,3) is a triangle count on m+1 vertices. Kittipassorn-Popielarz 2024 (BAMS) proves this for large graphs only, with no explicit threshold; I read only the abstract. Probe (experiments/oeis-A400369/claude/probe.py): a brute force over all graphs on up to 6 vertices matches the OEIS data. The K_j plus two vertices construction covers every needed count for j <= 80 except one value each at j = 9, 10, 11, 15, 19, 21. No counterexample. The OpenAlex fetch was blocked. The 17 GitHub hits are unrelated Left to Solve A305884 files that now 404. Dropped: A392694 (proved on Left to Solve), A392707 (taken on by Left to Solve), A397257/A093811 (statement on Left to Solve, hard bounds), A402815, A403724, A399700. No Lean statement or proof was written.

## Automatic checks

none

The referee is a separate claude-opus-5-6 call with no shared context. It is the same model family, so it is not a statement review.

## Next

Screen oeis-A400369. First get the full Kittipassorn-Popielarz paper: an explicit lemma covering all n would make the problem already-solved. Otherwise add a second construction for j = 9, 10, 11, 15, 19, 21, prove the covering lemma for j >= 22, and write a draft Statement.lean (a(n) via Nat.find over SimpleGraph (Fin v) with cliqueFinset 3).
