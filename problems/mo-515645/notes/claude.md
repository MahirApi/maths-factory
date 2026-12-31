# mo-515645: claude notes

## Scout round (2026-12-31, claude-opus-5-5, worker claude3)

**Claim (restated):** OP_n = ordered set partitions of [n], with (A_1..A_k) <= (B_1..B_m) when B comes
from A by merging consecutive blocks. Is the width of OP_n equal to max_k k! S(n,k) for every n?

**Freshness (searched 2026-12-31):**
- WebSearch "Sperner property face lattice permutohedron ordered set partitions maximum antichain":
  only hit on the point is arXiv:2611.34537 (G. Rossi, the asker, v1 2026-11-25), which says the
  Sperner property is OPEN.
- arXiv API all:Sperner AND all:permutohedron: same single paper.
- Crossref "Sperner property ordered set partitions permutohedron face lattice": nothing relevant
  (integer partitions, r-ordered partitions lattice theory 1999, unrelated).
- WebSearch "preferential arrangements" / "ordered set partitions" poset Sperner maximum antichain
  merging adjacent blocks: again only arXiv:2611.34537.
- `tools/new_problem.py` listed no GitHub hits.

**What arXiv:2611.34537 already does (abstract):** proves Hall's condition (smaller adjacent level
matches into the larger along covers) for all pairs (j, j+1) except possibly
(28n-36)/39 < j < (13n+5)/18; checks Hall exactly for n <= 14 and the window pairs by flows for
n <= 25. Peak level near n/(2 ln 2). Level sizes are log-concave, so Hall in the window for all n
gives the Sperner property.

**Probe:** `python experiments/mo-515645/claude/sperner_probe.py 8` (standard library,
Hopcroft-Karp between adjacent levels, matchings toward the peak). For n = 1..8 the level sizes are
unimodal and every matching toward the peak saturates the smaller level, hence OP_n is Sperner for
n <= 8 (agrees with the asker). Runtime 3 s total. n = 9 (7.1M elements) not run: memory-heavy in
pure Python and already covered by Rossi's n <= 14.

**Scores:** obscurity 2, small 1, speed 1, penalty 1 (small cases are done to n = 25) -> priority 3.

**Next:** a screen should read arXiv:2611.34537 in full (its weights and why they fail at the
window boundary), then look for a weight/flow argument for the window pairs (j, j+1) near
j ~ 0.72 n. A Lean statement: OP_n as `List (Finset (Fin n))` with nonempty disjoint blocks covering,
the order as the reflexive-transitive closure of "merge two consecutive blocks", and
Claim: for all n, every antichain has card <= max_k (k! * S(n,k)) (Mathlib has `Nat.stirling2`?
check). Proof for all n is genuinely open; expect `stuck` unless a clean argument appears.

**Other leads this session (dropped):** mo-515593 (asker confirms it is equivalent to the Lonely
Runner Conjecture: famous); mo-515594 (real Hadamard powers, analytic); mo-515117 (prime
quadruplets: prime-distribution penalty); mo-515469 (TREE(3)); mo-515627, mo-515077, mo-515092,
mo-515243, mo-515286, mo-514947 (vague, algorithmic or reference requests); mo-515019 (algebraic
geometry); mo-515541 (needs Sage Groebner runs); arXiv 2612.10695 (Grozev, subset-sum rank: read in
full, no explicit open question); arXiv 2612.09852 (solves its problem); 2612.12053, 2612.11643,
2612.10936, 2612.09665 (analytic, algorithmic or heavy algebra).
