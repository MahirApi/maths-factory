# oeis-A403522: notes (claude family)

## 2026-12-24, screen session, claude-opus-5-5 (blind)

### Round 1: freshness, literature, statement draft

**Freshness (2026-12-24).** Still open.
- OEIS entry https://oeis.org/A403522 (last edit #13, Dec 20 2026): data a(0..20), conjecture
  "a(2*n+1) = 1 for all n >= 0" still listed as a conjecture.
- Curran, Gray, Locke, Low, "Pyramid Nim", Integers 22 (2022) G2,
  https://math.colgate.edu/~integers/wg2/wg2.pdf. Their Pyramid Nim on the triangular pyramid
  T_n is the same game (a move removes an undominated straight path). Results: Lemma 3
  (T_n is an N-position, strategy stealing), Lemma 4 (1 <= Gr(T_n) <= n: only n first moves up to
  symmetry). Conjecture 2: for odd n >= 3, Gr(M_n(k,k)) = 1 for 0 <= k <= n-2 and
  Gr(M_n(n-1,n-1)) = 0. Theorem 6: Conjectures 2 and 3 together imply Gr(T_n) = 1 for odd n.
- Binyamin and Kniffen, "Enumerating Pyranim Isomorphisms", arXiv:2611.16153,
  https://arxiv.org/abs/2611.16153: counts positions up to isomorphism. No Grundy values; says
  optimal play will be "discussed in another paper".
- F. Norris, https://github.com/12fn/pyramid-nim-conjectures (preprint draft, AI-assisted, not peer
  reviewed, Dec 2026): computes Gr(T_n) for n <= 22 by computer. Reports Gr(T_21) = 1 (so the
  conjecture holds for odd n <= 21), and refutes CGLL Conjecture 2: Gr(M_21(8,8)) = 4 (also
  Gr(M_21(k,k)) = 4, 5, 0, 4 for k = 8, 9, 12, 13). Only the n = 14 claims are Lean-checked there;
  the n = 21 values are computational. It says odd n = 23 "was not attempted"
  (about 1.3e12 reachable positions). It states the odd-n question is open.
- Slides of Binyamin (Apr 2026), https://yoavbinyamin.github.io/pyranim_presentation.pdf, per a
  search snippet: conjecture "if n is odd then P_n = *1, and the winning move is to take the top
  chip". (The PDF itself could not be read by the fetch tool.)

So: verified by computation (by others) up to n = 21; open in general; no proof idea published.

**Encoding I use.** Positions are order ideals of intervals. Equivalent: the removed set is a
partition lambda inside the staircase (n, n-1, ..., 1): row i of lambda = removed intervals with
left end i, column c <-> right end n+1-c. A move lengthens one row (up to the row above) or one
column (up to the column to its left), staying inside the staircase. Mirror symmetry
[i,j] <-> [n+1-j, n+1-i] is conjugation of lambda. The full pyramid is lambda = empty.

**Statement.** Wrote `MathsFactory/OeisA403522/Statement.lean` (draft) from scratch, literally
following the OEIS FORMULA lines: `P n`, `play`, `moves`, `mex`, `g`, `a n = g (P n)`,
`Claim := ∀ n, a (2*n+1) = 1`. `g` is computed by a depth-bounded recursion (depth X.card);
the file proves `g_empty` and `g_eq` (g satisfies exactly the source's two defining equations,
which determine it), plus `mex_not_mem` and `mem_of_lt_mex`. `decide` checks a(0..3) = 0,1,2,1.
`a 4 = 4` also passes with `decide +kernel`, but made the build take ~10 min, so it was removed.
Builds in ~40 s.

Python: `experiments/oeis-A403522/claude/grundy.py` reproduces a(0..11) = 0,1,2,1,4,1,6,1,8,1,10,1
(12 s for n <= 11).

### Round 2: computer probe (symmetric positions, first moves)

Scripts in `experiments/oeis-A403522/claude/`:
- `fast.py`: Grundy values with splitting into independent components (if [k,k+1] is absent the
  position is a sum of the games left and right of it) plus mirror normalisation. a(0..13) in
  18 s, a(0..15) in about 15 min (~0.6 GB). Reproduces the OEIS data:
  a(0..13) = 0,1,2,1,4,1,6,1,8,1,10,1,12,1.
- `symmetric.py`, `rule_check.py`: Grundy values of all mirror-symmetric positions
  (self-conjugate lambda).
- `first_moves.py`: values of the n first moves from the full pyramid.

**A rule that would have proved the conjecture, and its failure.** For odd n, call the *central
move* of a symmetric position the move at the middle interval [d+1, n-d] (adding the diagonal
cell (d+1,d+1) to lambda, d = Durfee size); it is the only move that keeps the position
symmetric, and a symmetric position has at most one. Rule S: "for odd n, a symmetric position
has Grundy value 1 if its central move is legal, and 0 otherwise". The full pyramid is
symmetric with a legal central move (taking the apex), so S would give a(n) = 1 for odd n.
S also contains CGLL Conjecture 2 (hooks M_n(k,k)).
- S holds for every symmetric position for n = 3, 5, 7, 9, 11 (6, 20, 70, 252, 924 positions).
- S **fails** at n = 13: 12 of 3432 symmetric positions, e.g. lambda = (10,7,2,2,2,2,2,1,1,1) has
  value 0 although its central move is legal, and lambda = (11,7,2,2,2,2,2,1,1,1,1) has value 6.
  At n = 15: 66 failures out of 12870 (values up to 6 seen).
- So no proof can go "symmetric positions are 0 or 1". The full pyramid still has value 1 at 13
  and 15; the hooks (CGLL Conj. 2) survive until n = 21 (repo above), but other symmetric
  positions fail earlier.

**First moves.** Up to mirror image the first moves are "remove [1,j] and everything above",
j = 1..n (j = n is taking the apex). Values for odd n:
- n=5: 4,5,6,7,0; n=7: 6,7,4,5,2,3,0; n=9: 8..15,0; n=11: 10,11,9,8,14,15,12,13,2,3,0;
  n=13: 12,13,15,14,9,8,10,11,4,5,6,7,0.
- Taking the apex always gives 0, and the other moves come in pairs (j=2t-1, 2t) with values
  {x, x xor 1}, never {0,1}. That would also prove the conjecture, but the repo's n=21 list
  (9,8,25,27,23,10,16,24,17,19,15,12,14,20,5,21,3,6,2,4,0 for j = 1..21) breaks the pairing
  (25,27). The even-n analogue breaks at n=14 (OEIS example: ...,9,8,15,11,12,10).

Conclusion of the probe: every structural pattern visible for small n (symmetric rule S, the
CGLL hooks, the xor-1 pairing) breaks between n = 13 and n = 21, yet a(n) = 1 still holds for
all odd n <= 21. The conjecture looks "true by numerical accident" so far, with no visible
mechanism.

### Round 3: n = 14, 15 and what a proof would need

`first_moves.py 15` (about 15 min) gives a(14) = 13 and a(15) = 1, as in OEIS. The n = 14 first-move
values 1,0,3,2,5,4,7,6,9,8,15,11,12,10 match the OEIS example exactly, a check on the solver.
- n = 15 first moves (j = 1..15): 13,12,17,19,16,10,8,9,7,6,4,5,2,3,0. So the xor-1 pairing
  already breaks at n = 15 (17, 19), not only at 21. Again: apex -> 0, and no option is 1.
- For every odd n <= 15 (and n = 21 in the repo) taking the apex is the **only** first move of
  value 0.

**What a proof needs (informal).**
1. G(T_n minus apex) = 0 for every odd n. This is the second half of CGLL Conjecture 2. It holds
   for n <= 21 by computation, and is unproved. Because the apex is the only zero option for
   n <= 15, this step is probably unavoidable.
2. No first move has value 1. The values look irregular from n = 15 on.

**Mirror strategy (informal argument, not formalised).** In a symmetric position, any move other
than the central move can be answered by its mirror image. The mirror move is still legal, since
removing more chips only makes chips visible, and the reply restores symmetry. The only
symmetric move is the central one, and a symmetric position has at most one. This is why rule S
holds for n <= 11. It fails from n = 13 because a mirror pair can switch the central move on
or off: for example, lengthening row d to cross the diagonal makes the cell (d+1,d+1) addable.
After that, the second player needs non-mirror replies into **asymmetric** P-positions. Any
proof of step 1 therefore has to control asymmetric positions, and we have no structure for
those.

**Assessment.** Too hard for this factory at present:
- no mechanism has been found, and every small-n pattern breaks between n = 13 and 21;
- a counterexample search needs n >= 23 (~1.3e12 positions per the repo), out of reach for
  stdlib Python (n = 15 takes ~15 min, and n = 17 would take hours and ~8 GB);
- a heuristic: option values look roughly random from n = 15 on (range ~2n), so "1 is never an
  option" may eventually fail. The conjecture could be false for some larger odd n.
Next step, if anyone retries: a C/Rust solver with component splitting and mirror
normalisation for n = 23 (outside our stdlib-Python rule; it is an owner decision). Or prove
step 1 by finding the asymmetric P-positions that the mirror strategy needs.
