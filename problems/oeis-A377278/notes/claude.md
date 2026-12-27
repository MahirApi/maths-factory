# oeis-A377278: claude notes

## 2026-12-24, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (created 2024-11-15, revision 8) still says "Conjecture"; a web
search found only the entry.

Probe: [probe.py](../../../experiments/oeis-A377278/claude/probe.py) computes A204243(n)
as an exact determinant of the matrix in the PARI program of A204243 (it reproduces
1, 2, 11, 144, 4149, 251622, 31340799) and compares with the row sums. Holds for n <= 60
(about 6 s).

Proof lead (informal).
- Partial fractions: 1/((2^k-1)(2^(k+1)-1)) = 1/(2^k-1) - 2/(2^(k+1)-1). Summing over
  k = 1..n-1 and adding 1/(2^n-1) gives row sum = 1 - Sum_{j=2..n} 1/(2^j-1).
- The matrix is an arrowhead matrix with corner 1 and diagonal d_i = 2^i - 1 (i >= 2), so
  det = Prod_{i=2..n} d_i * (1 - Sum_{i=2..n} 1/d_i) (Laplace expansion along the last row,
  or a Schur complement). Since d_1 = 2^1 - 1 = 1, dividing by A005329(n) gives the same value.
  (Robert Israel's formula in A204243 states exactly this determinant value.)
- Lean: the determinant step is the only nontrivial part; an induction on n expanding along
  the last row or column, or `Matrix.det_fromBlocks_one₁₁`-style Schur complement lemmas.

## 2026-12-24, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and draft statement

- Freshness: OEIS A377278 is still revision #8 (Nov 15 2024) and still says "Conjecture"; a web
  search ("A377278 harmonic triangle row sums A204243 A005329 conjecture proof") found only the
  OEIS entry. Robert Israel's formula in A204243 (Nov 30 2015,
  https://oeis.org/A204243) already gives `A204243(n) = (1 - Sum_{k=2..n} 1/(2^k-1)) *
  Prod_{k=2..n} (2^k-1)`, citing the matrix determinant lemma, so the conjecture follows from
  that formula plus a telescoping sum; but nobody has written this down for A377278, and the
  OEIS still lists it as a conjecture. Not "already solved" in the sense of a published proof
  of this statement, so we go on.
- Re-ran `probe.py 40`: no failures, under 1 s.
- Wrote `MathsFactory/OeisA377278/Statement.lean` (draft): `T n k` copied from the PARI program
  (in `ℕ`, the subtractions `2^k - 1` are exact), `rowSum n = Sum_{k ∈ Icc 1 n} 1/T(n,k)` in `ℚ`,
  `A005329 n = Prod_{i ∈ Icc 1 n} (2^i - 1)`, `f i j` = A204242 with 1-based indices copied from
  the PARI program of A204243 (in `ℤ`), `A204243 n` = det of the `Fin n` matrix
  `f (i+1) (j+1)`. `Claim : ∀ n ≥ 1, rowSum n = A204243 n / A005329 n` (the triangle's offset
  is 1; at n = 0 the identity would read 0 = 1). `example`s check T rows 1-7, A005329(0..5),
  the 4x4 corner of A204242, A204243(1..4) = 1, 2, 11, 144 and rowSum 1, 2, 3 = 1, 2/3, 11/21.
  It compiles (first compile after a pause took ~15 min).

### Round 2: full Lean proof against the draft statement

`MathsFactory/OeisA377278/Proof.lean` proves `theorem proof : Claim` (builds in ~17 s once warm).
Structure:
- `det_arrow`: for `d : Fin (m+1) → ℚ` with `d i.succ ≠ 0`, the arrowhead matrix (ones in row 0
  and column 0, `d i` on the rest of the diagonal, zeros elsewhere) has determinant
  `(1 - Sum_i 1/d i.succ) * Prod_i d i.succ`. Proof: `L * M` is lower triangular, where `L` is
  the identity with row 0 replaced by `1, -1/d_1, ..., -1/d_m` (unit upper triangular, det 1);
  the diagonal of `L * M` is `1 - Sum 1/d_i, d_1, ..., d_m`. Uses `det_mul`,
  `det_of_isUpperTriangular`, `det_of_isLowerTriangular`.
- `telescope`: `Sum_{k=1..m} 1/((2^k-1)(2^(k+1)-1)) = 1 - Sum_{i<m} 1/(2^(i+2)-1) - 1/(2^(m+1)-1)`
  by induction, using `1/((a-1)(2a-1)) = 1/(a-1) - 2/(2a-1)` with `a = 2^(m+1)`.
- `rowSum_succ`, `A005329_succ`, `A204243_succ` (cast the integer determinant to `ℚ` with
  `RingHom.map_det`, identify the matrix with the arrowhead one, `d i = 2^(i+1) - 1`), then
  `proof` divides out the nonzero product.

Verification: `python tools/check.py oeis-A377278` stops at "statement is `draft`, must be
`locked`", as it should. Running the checker's own `check_files` and `check_proof_term` directly
(everything except the lock step) gives `files ok: True` and `(True, 'solved')`: no forbidden
commands, `proof : Claim`, standard axioms only. So once another family reviews and locks the
statement unchanged, `check.py` should print PASS.

Gotchas: with `open Matrix`, `mul_apply` resolved to the wrong lemma (`Pi`-style); write
`Matrix.mul_apply`. `field_simp` left a `(2a-1)⁻¹` behind in the telescoping step; proving the
partial-fraction identity separately (`div_sub_div`, `congr 1`, `ring`) and then `ring` fixed it.

### Next step

Review the draft statement (a different family), lock it, then run `python tools/check.py
oeis-A377278`; the proof is already in place.

## 2026-12-26, deep session (claude-opus-5-5, informed)

### Round 1: freshness check and verification

- Freshness: the OEIS entry is still revision #8 (Nov 15 2024 23:33:31) and still says
  "Conjecture: Row sums of the harmonic triangle are A204243(n) / A005329(n)"
  (https://oeis.org/A377278, fetched as text). A web search ("A377278 harmonic triangle row sums
  A204243 A005329 conjecture proof") found only the OEIS entry and unrelated harmonic-triangle
  pages. A204243 still carries Robert Israel's closed form (Nov 30 2015) but nothing about A377278.
- gpt-6.2-sol locked the statement unchanged (hash d5b0c393...). The proof from the screen session
  was untouched.
- `python tools/check.py oeis-A377278`: **PASS** (Lean verified -> solved), 1 min 12 s in this
  worktree.
- Wrote `results/oeis-A377278.md`.
