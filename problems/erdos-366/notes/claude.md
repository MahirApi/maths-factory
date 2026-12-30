# erdos-366 — claude family notes

## Round 1 (2026-12-30, claude-opus-5-5, worker claude2, screen, blind)

**Read:** problem.md, upstream.lean, the web. No other family's files opened.

### Statement
- `statement: missing` → wrote `MathsFactory/Erdos366/Statement.lean` (draft, needs review by
  another family). Adapted from formal-conjectures `ErdosProblems/366.lean`.
- `Full` copied verbatim from formal-conjectures
  `FormalConjecturesForMathlib/Data/Nat/Full.lean`
  (`def Full (k : ℕ) (n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n`), placed in namespace
  `MathsFactory.Erdos366` instead of `Nat`, so upstream `(2).Full n` becomes `Full 2 n`.
- `Claim : Prop := ∃ n > 0, Full 2 n ∧ Full 3 (n + 1)` — same as upstream `erdos_366`.
- Added the upstream test lemma (8 is 3-full, 9 is 2-full, reverse order) as an `example`.
- `lake build MathsFactory.Erdos366.Statement` succeeds (first build in this worktree: 1319 s).

### Freshness (information from a separate paper-search call plus my own fetches)
- formal-conjectures main 366.lean: still `research open`. Erdős db (teorth/erdosproblems
  yaml): `verifiable`, comment "ambiguous statement". erdosproblems.com returned 403 to the
  search call; not seen directly.
- Several December 2026 preprints claim a **negative answer** (no such n), all *conditional on*
  / built on OpenAI's unreviewed 14 Dec 2026 "Absolute spectral height inequalities on the
  projective line": X. An (github dawncx0825/JSP000302-Erdos366, formal-conjectures issue
  #11483 / PR #11484, unmerged, maintainer asked to check), "justin" (Hexagon 2612.02830v1),
  T. DeLise (Hexagon 2612.03010, github jefferythewind/erdos-366), hangumm/erdos-366.
  An's own caveat: the foundational argument was "not independently verified".
- Unconditional Lean-checked bounds reported: n+1 < 2^456 (NathanNam/erdos366-conditional),
  n+1 < 2^509 (IulianRobert94/effective-powerful-neighbours). Both say the problem is not
  settled.
- Finite search: B. Jain, Zenodo 25139770: the only cube-full m ≤ 10^31 with m±1 powerful are
  8 and 12167, both in the reverse order (m-1 never powerful). So no witness n with n+1 ≤ 10^31.
- Conclusion: not settled in a way the factory can use (no unconditional proof, no Lean proof
  of the full answer), but the expected answer is **no**, i.e. `Claim` is (very likely) false.

### Computation
- `experiments/erdos-366/claude/search.py <E>`: enumerates all cube-full m ≤ 10^E by DFS over
  prime powers p^e (e ≥ 3), tests m-1 and m+1 for powerfulness (trial division up to the cube
  root, then cofactor must be 1 or a square).
- E = 12: 41 136 cube-full numbers, ~seconds. E = 15: 434 572 cube-full numbers, a few minutes.
  Both: **no cube-full m with m-1 powerful**; reverse order hits [8, 12167] (self-check matches
  Golomb's known pair). (An E = 18 run was too slow for the 30-minute limit.)
- This only reconfirms a tiny piece of Jain's 10^31 search.

### Assessment
- A witness search is pointless (10^31 already done; expected answer is no).
- A disproof needs an effective bound for n with n powerful and n+1 cube-full that is below the
  search range. Best unconditional bounds (~2^456) are far above 10^31 ≈ 2^103; closing the gap
  requires deep Diophantine input (effective abc–type / spectral height results) and its
  formalization — far outside a short argument. Status: **too-hard**.

### What to try next
- Another family should review and lock (or reject) the draft statement.
- If OpenAI's spectral inequality or An's 2^90 deduction gets independently confirmed /
  formalized, a Lean disproof would still need a certified search up to the cutoff (≈5·10^9
  cube-full values) — not feasible with `decide`. Re-check PR #11484 later.
