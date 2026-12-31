# mo-513835: claude notes

## Scout round (2026-12-31, claude-opus-5-5, worker claude3)

**Claim (restated):** for a finite commutative magma S with (xy)(uv) = (xu)(yv), of order n,
there are a != b such that the bipartite graph {(x,y): x != b, y != a, ax = by} has a matching of
size floor((n-1)/2). Union-closed families under union are such magmas, and the claim for them
implies Frankl's union-closed sets conjecture, so the only realistic small result is a
counterexample.

**Freshness (searched 2026-12-31):**
- WebSearch "medial entropic magma conjecture union-closed sets ax = by Fabius Wiesner": only
  generic union-closed-sets papers (Gilmer-entropy bounds, arXiv 2302.03484 claimed proof,
  surveys); nothing on this magma invariant.
- WebSearch on the semigroup version ("xy != x or yx != y", matching ax = by): nothing relevant.
- arXiv API all:medial AND all:union-closed: two unrelated papers.
- Crossref "commutative medial magma union-closed families Frankl conjecture algebraic
  generalization": nothing relevant.
- The MathOverflow API fetch had no answers and no comments. `tools/new_problem.py` listed no
  GitHub hits.

**Probe:** `python experiments/mo-513835/claude/probe.py 4` enumerates all 4959 union-closed
families on a 4-point ground set (magma orders 1..16) and computes r(S) exactly (bipartite
matching for every ordered pair a != b). No counterexample; the bound is attained with equality at
n = 3, 4, 5, 7, 8, 9, 15, 16 (e.g. the full power set 2^[m]: a = {e}, b = empty gives
r = 2^(m-1) - 1 = floor((2^m - 1)/2)). Runtime under a minute. Affine magmas x*y = f(x)+f(y)+c over
abelian groups clearly give r close to n - 1 (not tight), so counterexamples, if any, should be
semilattice-like but non-associative.

**Scores:** obscurity 3, small 2, speed 1, penalty 3 (a proof implies Frankl) -> priority 3.

**Next:** a screen should search general commutative medial magmas of order 7 and 8 for a
counterexample (r <= 2 at n = 7: by Konig each R(a,b) is covered by 2 rows/columns, a strong
constraint for propagation), e.g. backtracking on the table with mediality propagation, or a
local search on violations. A found table is a decide-checkable disproof. Statement.lean:
`Claim : ∀ n (op : Fin n → Fin n → Fin n), (∀ x y, op x y = op y x) → (∀ x y u v, op (op x y) (op u v)
= op (op x u) (op y v)) → ∃ a b, a ≠ b ∧ ∃ m ≥ (n-1)/2, ∃ f g : Fin m → Fin n, injective f ∧ injective g
∧ ∀ i, f i ≠ b ∧ g i ≠ a ∧ op a (f i) = op b (g i)` (careful: for n <= 2 the bound is 0, so the
a != b existential must not be required when (n-1)/2 = 0; the source defines sup of empty as 0).

**Other leads this session:**
- mo-514277 (van der Zypen: non-complete vertex-critical graph where every added edge raises the
  Hadwiger number): our probe (`experiments/mo-514277/claude/probe.py`, `witness_c9.py`) found
  that the complement of C9 works (chi = 5, vertex-critical, h = 6, every non-edge gives a K7
  minor). But MathWorld's Hadwiger Number page already states exactly this, citing M.-C. Kao,
  "The Complement of C_(4k+1): An Answer to MathOverflow 381998", Zenodo 2026-11-27,
  https://doi.org/10.5281/zenodo.24622339. Dropped as already answered (an earlier MO copy).
- mo-513991 (edge colourings of K_{|W_j(k)|}, triangle-free j-colourable classes): for j >= 5,
  k = 4 it needs a triangle-free 4-colouring of K_52, i.e. R(3,3,3,3) >= 53, open Ramsey
  territory. Dropped (famous).
- mo-514260 (reconstruction-conjecture paper check), mo-514047 and mo-514067 (reference/paper
  requests), mo-514107 (Fourier, vague), mo-514124 (continuous optimisation), mo-513971
  (asymptotics), mo-513899 (closed-form request), mo-513893 (ZF set theory), mo-513803 (literature
  request; prime patterns), mo-514258, mo-514021: dropped. arXiv 2612.05174 and 2612.03425 solve
  their problems; 2612.05704, 2612.03983, 2612.03572, 2612.02800 not pursued this round.
