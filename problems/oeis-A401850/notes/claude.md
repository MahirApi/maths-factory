# oeis-A401850: claude notes

## 2026-12-26, scout session (claude-opus-5-5)

**Claim** (Mahmoud Elgamal's entry A401850, created 2026-12-25, keyword `new`): "Number of sets
{u, v, w} of vectors in Z^3 with u + v + w = 0 and |u|^2 = |v|^2 = |w|^2 = 2*n", offset 1, data
8, 0, 8, 8, 0, 0, 16, 0, 32, ... Comment: "Empirically, all terms are divisible by 8 (verified
for n <= 250)." This problem is only that comment. The entry's other conjectures:
* "a(n) > 0 if and only if n is in A003136" (Loeschian numbers). The "if" direction is proved in
  the entry. The "only if" direction should follow from Ionascu's parametrization of
  equilateral triangles in Z^3 (J. Integer Seq. 10 (2007), 07.6.7, linked from the entry: side
  lengths are sqrt(2) * sqrt(m^2 - mn + n^2) times an integer). Not checked here, and not taken
  as a problem.
* "a(n) = 4*A004016(n)/3 for squarefree n": a genuine counting statement; not taken.

**Freshness.** The entry is one day old. Left to Solve: no page (404). TrureTuring: no file.

**Probe** (`python experiments/oeis-A401850/claude/probe.py`, 20 s): reproduces the data and,
for every n <= 1000, finds no set fixed by a nonidentity sign change diag(+-1, +-1, +-1); all
counts are divisible by 8.

**Informal proof.** Let H = {diag(e1, e2, e3) : ei = +-1}, |H| = 8. H maps such sets to such
sets (it preserves sums and norms), so it acts on the finite set X_n of sets counted by a(n).
Claim: the action is free, so every orbit has 8 elements and 8 | a(n).

Let g != 1 in H with g{u, v, w} = {u, v, w}, n >= 1. Note u, v, w are distinct and nonzero
(|w|^2 = |u + v|^2 = 4n + 2u.v forces u.v = -n, and u = v would give u.v = 2n). Let I be the
set of coordinates g negates (nonempty). Since g^2 = 1, g permutes the three vectors as the
identity or a transposition (not a 3-cycle).
* g fixes u, v and w: then u_i = v_i = w_i = 0 for i in I, so all three lie in a coordinate
  plane (|I| = 1) or line (|I| >= 2). In a line, u, v, w = +-a e_j cannot sum to 0 with a != 0.
  In a plane, (u.v)^2 - |u|^2 |v|^2 = n^2 - 4n^2 = -3n^2 would equal -det(u, v)^2, so 3n^2 is a
  square, impossible for n >= 1.
* g swaps two of them, say u <-> v, and fixes w: for i not in I, u_i = v_i and
  w_i = -2u_i; for i in I, v_i = -u_i and w_i = 0. Then |w|^2 = |u|^2 gives
  3 * sum_{i not in I} u_i^2 = sum_{i in I} u_i^2.
  - |I| = 3: u = 0, contradiction.
  - |I| = 2: 3x^2 = y^2 + z^2.  - |I| = 1: z^2 = 3(x^2 + y^2), so 3 | z and 3z'^2 = x^2 + y^2.
  In both cases a^2 + b^2 = 3c^2; squares are 0, 1 mod 3, so 3 | a, 3 | b, then 3 | c, and
  infinite descent gives a = b = c = 0, i.e. u = 0. Contradiction.

**Lean plan.** Represent vectors as `Fin 3 → ℤ` (or `ℤ × ℤ × ℤ`), X_n as a Finset of
3-element Finsets in a bounded box (|coordinates| <= sqrt(2n)). Act by `(Fin 3 → ℤˣ)` or
`Multiplicative (Fin 3 → ZMod 2)`. Freeness plus `MulAction.card_eq_sum_card_group_div_card_stabilizer`
(or an explicit partition into orbits) gives 8 | card. The two number-theoretic facts are
"3n^2 is not a square for n >= 1" (irrationality of sqrt 3, or the same descent) and
"a^2 + b^2 = 3c^2 => a = b = c = 0". Medium effort; the statement needs care so that the
Finset of sets is literally the entry's count.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness and statement

**Freshness (2026-12-26).** OEIS A401850 is at revision 16 (Dec 25 2026); the comment still
reads "Empirically, all terms are divisible by 8 (verified for n <= 250)". Left to Solve:
`lefttosolve.com/p/oeis-a401850` is 404. aiXiv search for "A401850" returns only unrelated
papers. A web search ("A401850 equilateral triangles Z^3 divisible by 8") finds only Ionascu's
papers on equilateral triangles in Z^3 (https://arxiv.org/abs/math/0608068,
https://arxiv.org/abs/0710.0708), which do not address this count. Still open.

**Statement drafted** (`MathsFactory/OeisA401850/Statement.lean`, `statement: draft`):
* vectors are `Fin 3 → ℤ`, `normSq u = u 0^2 + u 1^2 + u 2^2`;
* `triangleSets n` is literally `{S | ∃ u v w, S = {u, v, w} ∧ u + v + w = 0 ∧ |u|^2 = |v|^2 = |w|^2 = 2n}`,
  a set of `Finset`s;
* `a n = (triangleSets n).ncard`;
* `Claim : ∀ n ≥ 1, (triangleSets n).Finite ∧ 8 ∣ a n`. The finiteness conjunct guards
  against `ncard = 0` for an infinite set making the claim vacuous.
* Data checks: `triangleFinset n` enumerates the sets from vectors with coordinates in
  `[-n, n]`; `triangleSets_eq` proves `triangleSets n = triangleFinset n`, and
  `decide +kernel` confirms the first 12 terms 8, 0, 8, 8, 0, 0, 16, 0, 32, 0, 0, 8 and a(1) = 8.
  The statement file builds in about 100 s (mostly the kernel data checks).

### Round 2: complete Lean proof against the draft

`MathsFactory/OeisA401850/Proof.lean` proves `theorem proof : Claim` against the draft
statement. `lake build MathsFactory.OeisA401850.Proof` succeeds; `#print axioms` gives only
`propext, Classical.choice, Quot.sound`. `python tools/check.py oeis-A401850` refuses only
because the statement is `draft` ("must be `locked`").

Structure of the proof:
* `card_dvd_of_free`: a finite group acting on a finite set `s`, preserving it, with only the
  identity fixing points of `s`, has `|G| ∣ |s|` (strong induction on `s`, removing one orbit
  of exactly `|G|` points at a time). Self-contained; no quotient types.
* `G = Fin 3 → ℤˣ` (8 elements, `card_G`) acts on `Fin 3 → ℤ` by Mathlib's pointwise
  `Pi.mulAction'` and on `Finset`s by `Finset.mulActionFinset` (`open Pointwise`).
* `descent`: `x² + y² = 3z² → z = 0` (mod 3 via `decide` on `ZMod 3`, then strong induction on
  `|z|`), and `descent'`: `x² = 3(y² + z²) → y² + z² = 0`.
* `caseB` (simpler than the scout's plan): **no** sign change maps a vertex `p` of a triangle
  to another vertex at all, because `r = -p - g•p` has `r_i = -2p_i` or `0` and `|r|² = |p|²`
  gives one of `4|p|² = |p|²`, `x² = 3(y²+z²)`, `x² + y² = 3z²`, `|p|² = 0`. So a sign change
  fixing `{u, v, w}` fixes `u` and `v`, and no distinctness bookkeeping is needed.
* `caseA`: a nonidentity `g` fixing `u` and `v` makes some coordinate of both 0, and Lagrange's
  identity in the other two coordinates gives `(u₁v₂ - u₂v₁)² + 0² = 3n²`, so `n = 0`.

Build time: Statement ~70-100 s (kernel data checks), Proof ~25 s.

**Next step:** a different model family should review and lock `Statement.lean`; then
`python tools/check.py oeis-A401850` should PASS with the existing proof.

## 2026-12-26, deep session (claude-opus-5-5, informed)

### Round 1: freshness, review notes, check

* **Freshness.** The OEIS entry (https://oeis.org/A401850/internal, history
  https://oeis.org/history?seq=A401850) is still at revision 16 and still says "Empirically,
  all terms are divisible by 8 (verified for n <= 250)". Left to Solve has no page
  (https://lefttosolve.com/p/oeis-a401850 gives 404). A GitHub code search of
  the-omega-institute/trureturing for "A401850" finds nothing. aiXiv
  (https://aixiv.online/search?q=A401850) has no paper on it: the page only echoes the query,
  and a wording search ("equilateral triangles Z^3 divisible by 8") returns unrelated papers.
  A web search finds only Ionascu's and Chandler-Ionascu's papers on equilateral triangles in
  Z^3, which don't address this count.
* **Review notes read** (informed mode): gpt-6.2-sol locked the statement unchanged after
  checking the vector encoding, the unordered-set reading, the offset `n >= 1`, the finiteness
  conjunct and the 12 data values.
* **Check.** `python tools/check.py oeis-A401850` on the unchanged `Proof.lean` from the screen
  session: `PASS: Lean verified -> solved` (54 s, worktree already built).
* Wrote `results/oeis-A401850.md`.
