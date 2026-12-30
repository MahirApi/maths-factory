# oeis-A401997: claude notes

## 2026-12-29, scout (claude-opus-5-5), round 1

**Question (OEIS A401997 comment, Gordon Hamilton):** "Do all polyominoes have at least one
inscribed square with corners on integer lattice points?" The name fixes the meaning: "inscribed
square with all four of its corners on integer lattice points of the perimeter".

**Working definition (matches the OEIS data, see below):** a lattice point (u,v) is on the
perimeter of P iff 1, 2 or 3 of the cells (u-1,v-1), (u,v-1), (u-1,v), (u,v) are in P. A square
is four such points p, p+(a,b), p+(a,b)+(-b,a), p+(-b,a) with (a,b) != (0,0), any orientation.
Each square is counted once by taking the unique edge vector with a > 0, b >= 0.

**Freshness (2026-12-29):**
- OEIS history, revisions #12-#21 (2026-11-18 to 2026-12-02): no proof, no counterexample.
  Hamilton calls it "an original problem"; von Brömssen asked for references and none were given.
- Left to Solve `statements/oeis-a401997.lean`: 404. agentic-conjectures
  `problems/oeis-a401997`: 404. aiXiv search for A401997: 0 hits.
- github.com/We-Solve/research/issues/1263 (2026-12-26) treats the continuous version (points
  anywhere on the boundary, true by Pak arXiv:0804.0657 for PL curves). For the lattice version
  it says it is "not proved here": its check found a lattice square in all 298,382 hole-free
  polyominoes with <= 13 cells. It does not mention A401997.
- Related open problem: "Square Peg Problem in 2-Dimensional Lattice" (student project,
  https://core.ac.uk/download/388562139.pdf), unsolved there.

**Probe** (`experiments/oeis-A401997/claude/probe.py`):
- `probe.py 13 0` (87 s): Redelmeier enumeration of all fixed polyominoes with n <= 13 cells
  (holes allowed). The free counts with exactly one square are 1,0,...,0,1 for n = 1..13,
  matching the OEIS data. The one 13-cell example is a 2x5 block plus a 3-cell column. No
  polyomino with n <= 13 has zero squares.
- `probe.py 0 200000 1` (15 s) and `probe.py 0 3000000 2` (230 s): simulated annealing on
  hole-free polyominoes with 14-60 cells, minimizing the number of squares. The best found is
  always exactly 1 square (e.g. 18-19-cell shapes: a 2-column block of height 5-6 with a
  shorter third column and a small foot). It never found 0.

**Assessment:** the evidence (exhaustive to 13 here, to 20 by the OEIS author, plus the local
search) points to the answer "Yes". So settling it probably needs a proof, not a witness. If
a witness does exist, it is a finite object and `decide` can check it (a few dozen perimeter
points, O(|V|^2) candidate squares).

**Proof ideas to try (not worked out):**
- An extremal cell: take a cell c with minimal x+y, and among those minimal x. Then (a-1,b),
  (a,b-1) and (a-1,b+1) are absent, so three corners of c are on the perimeter. If the fourth
  corner (a+1,b+1) is interior, then (a+1,b), (a,b+1) and (a+1,b+1) are present. Try growing
  k x k squares from this corner and use a discrete intermediate-value argument on which
  corner first fails.
- Look at why the local-search minimizers have exactly one square. They are fat 2-3-column
  blocks whose only square is a large axis-parallel or tilted one, so the extremal argument
  probably has to allow tilted squares.

**Next:** a screen session should first try the extremal-corner argument on paper. It should
also run a targeted search over "fat" shapes (unions of rectangles, 20-100 cells), since the
minimizers are fat. A Statement.lean needs: Finset (ℤ × ℤ) cells, edge-connectedness, the
perimeter-point predicate above, and `∃ p a b, (a,b) ≠ 0 ∧ four corners on the perimeter`.

## 2026-12-30, screen (claude-opus-5-5, blind), round 1: already solved in the literature

**Freshness hits.** The only GitHub hit from the briefing
(lefttosolve2/open-math-agents, `proofs/oeis-a305884...lean`) returns 404, and its name refers
to A305884, so it is unrelated. The orchestrator's code search for A401997 found nothing.

**Literature (settles it).** F. Sagols and R. Marín, "Two discrete versions of the Inscribed
Square Conjecture and some related problems", Theoretical Computer Science 412(15) (2011)
1301-1312, doi 10.1016/j.tcs.2010.10.004,
https://www.sciencedirect.com/science/article/pii/S0304397510005487. I read the abstract through
https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.tcs.2010.10.004 (summarized by the
fetch tool). It says they show "every cycle in the integer grid Z^2 contains an inscribed square
with integer vertices", with proofs based on a theorem of Pak (Pak, "The discrete square peg
problem", arXiv:0804.0657, https://arxiv.org/abs/0804.0657: every simple polygon has an
inscribed square). Their earlier paper (doi 10.1007/978-3-642-10210-3_32, 2009) treats
digital 4-curves. I could not get the full text: core.ac.uk/download/pdf/82774860.pdf returned
403, so I have no theorem number.

**Why the grid-cycle theorem gives the polyomino question** (my own short argument, informal):
1. Let E be the set of unit edges with a cell of P on one side and a cell not in P on the other.
   Going around a lattice point, membership in P changes an even number of times, so every
   lattice point has even degree in E. E is finite and nonempty, so it contains a simple cycle C
   of the grid graph.
2. Each endpoint of an edge of E touches a cell in P and a cell outside P, so 1-3 of its four
   cells are in P. That makes every lattice point of C a perimeter point in the problem's sense.
   Holes and pinch points do no harm.
3. By Sagols-Marín, C has four lattice points forming a non-degenerate square. Done.

**Independent route from Pak only** (informal, plus one computation). C is a simple polygon, so
by Pak it has an inscribed real square V1=(x+p,y+q), V2=(x-q,y+p), V3=(x-p,y-q),
V4=(x+q,y-p), (p,q)≠0. Each Vi lies on a unit grid edge, so one coordinate is an integer, which
gives 16 cases. `experiments/oeis-A401997/claude/rounding_check.py 24` (about 10 s; all residues
of x,y,p,q in (1/24)Z mod 1, all 16 cases) found 0 failures. In 12 cases x,y,p,q are all
≡ r ∈ {0,1/2}, so all vertices are lattice points. In the 4 cases (0000),(0101),(1010),(1111),
the alternative is: three parameters ≡ r ∈ {0,1/2}, and sliding the fourth moves every vertex
along its own edge, with all moving coordinates sharing a residue. Sliding by less than 1 in
either direction then makes all four vertices lattice points at the same moment. The direction
can be chosen so that (p,q) stays nonzero. This is a sampled check of the residue algebra, not
a proof by itself. The algebra is linear, though, and is easy to verify by hand.

**Lean.** Not attempted. A Lean proof would need the square peg theorem for polygons (Pak),
which Mathlib does not have. That is far beyond a screen session. No Statement.lean was written.

**Verdict:** already solved (Sagols-Marín 2011). Status `already-solved`. The full text should
still be read to cite the theorem number, but the abstract states the grid-cycle theorem
without extra hypotheses, and the reduction above is elementary.

## Also probed this round (not added)

- **A402360** (least number with exactly n squarefree factorizations; conjecture a(Bell(r)) =
  primorial(r)): `experiments/oeis-A402360/claude/probe.py 13` checked every prime signature
  below primorial(r), r <= 13 (2656 s): no smaller number has exactly Bell(r) factorizations.
  `maxf.py 11`: for r >= 7 some smaller numbers have *more* than Bell(r) (ratio 3.8 at r = 11).
  So the claim is "f never hits Bell(r) exactly", a coincidence-avoidance statement with no
  short proof in sight. Skipped.
- Skipped after reading: A400216-8 siblings (already done), A401714 (proved on A401715 by Joe
  Bos), A401496 (on Left to Solve), A400974 (reduces to the symmetric-representation-of-sigma
  conjecture A384230), A390468 Conj. 1 (follows from the known values U(2^k) = (4^(k+1)-1)/3 and
  T(2^k) = (2^(2k+1)+1)/3 in Applegate-Pol-Sloane), A400044 (active research, several 2026
  papers), A393605 (data only to n = 15; a counterexample would need an exhaustive Golomb
  search), A403639 (Erdős Problem 635).
