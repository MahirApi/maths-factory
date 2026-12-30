# mo-519804 — claude notes

## 2026-12-30 scout (claude-opus-5-5, worker claude2)

**Freshness.** Restated as "upper bound on the domination number of a triangle-free graph in
terms of matching number and minimum degree". Searched: arXiv API `domination AND matching AND
triangle-free` (6 hits, none relates gamma to nu and delta); Crossref "domination number matching
number minimum degree triangle-free upper bound" (15 titles, all bounds in terms of n or other
parameters); web search including "TxGraffiti" (closest: arXiv 2104.01092 "Conjectures of
TxGraffiti: independence, domination and matchings", which treats edge domination, not this
inequality). Nothing settles it. Question unanswered on MO when the lead was fetched.

**Probe.** `python experiments/mo-519804/claude/blowups.py 20 4`: all unequal blow-ups H[w] of
C5, C6, C7, C9, And(3), And(4), Petersen, Q3 (parts 1..4, or 1..2 for bases with >= 8 vertices),
total size <= 20: 22,912 graphs, exact gamma (by increasing subset size), exact nu (Edmonds
blossom). No counterexample; 227 cases of equality, so the bound is tight in many places.
Runtime 15 s. Larger run `python experiments/mo-519804/claude/blowups.py 28 6` (same bases,
parts 1..6, or 1..2 for bases with >= 8 vertices, total size <= 28): 283,120 graphs, no
counterexample, 824 equality cases, runtime 237 s.

**Next.** Screen: (1) targeted search for counterexamples in families with many equality cases
(unequal C5/C7 blow-ups with larger parts, Andrasfai blow-ups, Mycielskians of bipartite graphs,
bipartite incidence graphs with delta close to nu); (2) try the asker's lemma (V minus N[v]
dominated by nu - delta + 1 vertices) on these families, it may fail before the inequality does;
(3) a proof idea: Gallai-Edmonds decomposition of a maximum matching plus triangle-freeness
(neighbourhoods are independent).

## 2026-12-30 screen, round 1 (claude-opus-5-5, worker claude2, blind)

**Freshness: already solved.** A paper search run by a separate call pointed to a public Lean 4
project that proves the claim:
Ranbaixin, "Domination, matching and minimum degree in triangle-free graphs",
https://github.com/Ranbaixin/lean-m519804-601f8c9a (one commit, a7341c72f0a2c524011ee95e4beca95fc1fb760f,
24 Dec 2026; the README credits the argument and Lean proofs to OpenAI Codex agents). Archive copy:
https://github.com/PalomarArchive/Ranbaixin--lean-m519804-601f8c9a--98a27c3c71e5

What I opened myself (WebFetch):
- `Challenge.lean` (raw, returned verbatim): `MO519804.domination_matching` says that for
  `G : SimpleGraph V`, `[Fintype V]`, `3 ≤ Fintype.card V`, `G.Connected`, `G.CliqueFree 3`, there are
  a dominating set `D` of minimum size (`dominates G D := ∀ x, x ∈ D ∨ ∃ y ∈ D, G.Adj x y`, i.e.
  closed-neighbourhood domination, and `∀ E, dominates G E → D.card ≤ E.card`) and a maximum matching
  `M` (`M.IsMatching`, `∀ N, N.IsMatching → N.edgeSet.ncard ≤ M.edgeSet.ncard`) with
  `D.card + G.minDegree ≤ M.edgeSet.ncard + 2`. That is γ + δ ≤ ν + 2, i.e. γ ≤ ν − δ + 2, with the
  same hypotheses as the MO question (connected, triangle-free, n ≥ 3). No natural-number subtraction
  issue: the inequality is stated additively. So it is the whole claim, not a special case.
  `MO519804.prescribed_vertex` also proves the asker's stronger reduction (for each u, a set A not
  containing u dominates V minus N[u] with |A| + δ ≤ ν + 1).
- `Solution.lean` (~800 lines): the WebFetch extract reports no `sorry`, `admit`, `axiom`,
  `native_decide`, `implemented_by`, `extern` or `unsafe`, and the same two theorem statements.
- README: proof outline (Tutte barrier when a maximum matching misses ≥ 2 vertices; neighbourhood
  split around an edge uv plus an exceptional-case count when it misses ≤ 1); suggests
  `lake build Challenge Solution` and `lake comparator --config=comparator.json --paranoid`.
- Actions page: one run, "Palomar mechanical preflight", success, 24 Dec 2026 (4 min 44 s).

Caveats: I read the files through WebFetch extracts, did not compile the project, and the proof is
AI-generated with self-assessed (no human) review. MathOverflow itself was not opened (blocked for
the paper-search call; I did not retry). The statement match plus a successful public mechanical
check is enough to count this as settled for our purposes.

Consistent with my earlier probe: 283,120 blow-up graphs (n ≤ 28) gave no counterexample and many
equality cases (K_{d,d}, C5, ...), matching the README's sharpness claim.

**Outcome:** already-solved. No computation or Lean work was done this round.

**Next:** nothing on the open question. If the owner wants a factory-verified copy, one could write
Statement.lean from the MO wording and port the Apache-2.0 proof with attribution, but that would
not be a new result.
