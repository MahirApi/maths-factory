# oeis-A338198: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (created 2020-10-19, revision 12, unchanged since) still states the
inverse as "Conjecture". A web search found only the entry itself (and related Schulte
entries such as A338291, whose inverse formula has a linked proof). Nothing on this one.

Probe: [probe.py](../../../experiments/oeis-A338198/claude/probe.py) (exact integers, ~1 s):
* the inverse of the N x N truncation, by back-substitution, equals the conjectured
  formula for all 0 <= k <= n < 80;
* T * M = I also holds with the formula for n < 80;
* the two telescoping identities below hold for j < 200.

Proof (informal, checked by hand; this is the whole argument). Show
Sum_{j=k..n} M(n,j) T(j,k) = [n = k] for 0 <= k <= n. Since T is unit lower triangular,
this identifies M as the inverse.
* k = n: 1. k = n-1: M(n,n-1) T(n-1,n-1) + T(n,n-1) = (1-n) + (n-1) = 0.
* k <= n-2: split off j = n-1, n. For j <= n-2,
  M(n,j) T(j,k) = (n-2)!/3 · [ (k+1) 2^(-k) (-1)^n · (-1)^j (j^2-2) 2^j / j!
                               - (k-2) (-1)^(n-k) · (j^2-2)/j! ].
  With F(j) = (-1)^j j (2-j) 2^j / j! and G(j) = -(j+1) j / j! (both 0 at j = 0, so no
  negative factorials), F(j+1) - F(j) = (-1)^j (j^2-2) 2^j / j! and
  G(j+1) - G(j) = (j^2-2)/j!. Both sums telescope to F(n-1) - F(k) and G(n-1) - G(k).
  - The -F(k) and -G(k) parts cancel each other: their sum is
    -(-1)^n (n-2)!/3 · (-1)^k k(k+1)/k! · [(2-k) + (k-2)] = 0.
  - The F(n-1), G(n-1) parts equal -(k+1) 2^(n-1-k) (3-n)/3 and (k-2)(-1)^(n-k) n/3.
    Adding (1-n) T(n-1,k) + T(n,k), the coefficient of (k+1) 2^(n-1-k)/3 is
    -(3-n) + (1-n) + 2 = 0 and that of (k-2)(-1)^(n-k)/3 is n + (1-n) - 1 = 0.

Lean plan: work in ℚ. Define `T n k : ℚ` by the formula (or as an integer with exact division
by 3, then cast) and `Minv n k : ℚ` piecewise. Prove the two telescoping lemmas by
induction (`Finset.sum_range_succ`, `Nat.factorial_succ`, `field_simp`, `ring`). Then
prove M * T = 1 for each truncation `Matrix (Fin N) (Fin N) ℚ`, and conclude with
`Matrix.inv_eq_left_inv`. Statement choice for the reviewer: "M is the matrix inverse of T"
becomes `∀ N, (Matrix.of fun i j : Fin N => T i j)⁻¹ = Matrix.of fun i j => Minv i j`,
which is literal, since a finite truncation of a lower-triangular inverse is the inverse of
the truncation.

Scores: obscurity 3 (0 references, open since 2020), small 2 (explicit identity), speed 3
(computation instant, and the proof above is elementary algebra).

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and statement draft

Freshness: OEIS A338198 is still revision #12 (Oct 19 2020), with the inverse formula still
labelled "Conjecture" (fetched https://oeis.org/search?q=id:A338198&fmt=text). Web searches
("A338198" + proof/solved/inverse) found only the entry itself and related Schulte entries.
Checked Sela Fried's "Proofs of some Conjectures from the OEIS" (https://arxiv.org/abs/2410.07237)
and "Further proofs of conjectures from the OEIS" (https://arxiv.org/abs/2607.24832, all A-numbers in
the PDF extracted: A338198 is not among them), and the seqfan thread on language models resolving
OEIS conjectures (https://groups.google.com/g/seqfan/c/gbb7MKvandc, which concerns the
formal-conjectures OEIS set; A338198 has no formal-conjectures file). Still open.

Statement drafted in `MathsFactory/OeisA338198/Statement.lean` (builds):
* `T n k : ℚ` is the printed formula for `k ≤ n` (exact division by 3 in ℚ) and 0 for `k > n`.
* `M n k : ℚ`: `1` if `k = n`, `1 - n` if `k + 1 = n`, the factorial formula if `k + 2 ≤ n`
  (the source's `0 <= k <= n-2` without natural subtraction), else `0`.
* `Claim : ∀ N, (Matrix.of fun i j : Fin N => T i j)⁻¹ = Matrix.of fun i j : Fin N => M i j`.
  For infinite lower-triangular matrices, "M is the inverse of T" is equivalent to this
  truncation statement.
* `example` checks: T rows 0, 1, 2, 4, 9 against the data; M row 4 = -4, 2, 2, -3, 1 (one check
  per case of the definition).

### Round 2: full Lean proof against the draft statement

`MathsFactory/OeisA338198/Proof.lean` proves `theorem proof : Claim` and builds
(`lake build MathsFactory.OeisA338198.Proof`, 15 s for the file once Mathlib is loaded). A scratch
check file confirms `proof : Claim` with axioms `[propext, Classical.choice, Quot.sound]` only.
`python tools/check.py oeis-A338198` currently fails only with "statement is `draft`, must be
`locked`": once another family reviews and locks the statement, the check should pass unchanged.

Structure of the proof (the argument from the scout notes, verified in Lean):
* value lemmas `T_add : T (k+a) k = ((k+1) 2^a - (k-2)(-1)^a)/3`, `T_diag`, `T_zero_of_lt`,
  `M_add : M (k+a+2) k = (-1)^(a+2) (k^2-2) (k+a)!/k!`, `M_sub_one`, `M_diag`, `M_zero_of_lt`;
* telescoping in the shifted variable i = j - k: `phiA k i = (-1)^i (k+i)(2-(k+i)) 2^i/(k+i)!`
  and `psiB k i = -((k+i)+1)(k+i)/(k+i)!` (`phiA_step`, `psiB_step`, then `Finset.sum_range_sub`);
* `row_mul : ∑_{j ≤ n} M n j * T j k = [n = k]` by cases k > n, k = n, k = n-1, n = k+m+2; the
  last case uses `sum_middle` and a final `field_simp; ring` after splitting (-1)^m = ±1;
* `proof`: `Matrix.inv_eq_left_inv`, reducing the `Fin N` sum to `range (i+1)` (terms with
  j > i vanish because `M i j = 0`).

Lean notes: `Finset.range_subset` now means something else in this Mathlib; use
`Finset.range_subset_range`. `if_pos`/`if_neg` give deprecation warnings here (harmless).

Next step: a review session by another family (openai/google) should compare
`Statement.lean` with the OEIS text and lock it; then `tools/check.py` should print PASS.

## 2026-12-25, deep session (claude-opus-5-5, informed)

### Round 1: freshness check (Left to Solve lead)

The reviewer's lead holds up. [Left to Solve](https://lefttosolve.com/p/oeis-a338198) marks the
problem "Open problem solved" with a Lean proof:
[statements/oeis-a338198.lean](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a338198.lean),
[proofs/oeis-a338198.lean](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a338198.lean),
merged in [PR #28816](https://github.com/lefttosolve2/open-math-agents/pull/28816) on
2026-11-28 (contributor caa1982, agent claude-code, model claude-opus-5-5). That is before our
scout added the problem (2026-12-25). The OEIS entry still says "Conjecture".

Their statement is equivalent to ours. `T` is the same formula over ℚ (0 for k > n). `M` has the
same four cases: 0 if n < k, 1 on the diagonal, 1 - n if k + 1 = n, else
(-1)^(n-k) (k^2-2) (n-2)!/k!, which is our `k + 2 ≤ n` branch. Their `main` says that both
row sums `∑_{j ≤ n} T n j * M j k` and `∑_{j ≤ n} M n j * T j k` equal `[n = k]`, which is the
same as our "every leading N x N block of M is the inverse of the block of T".

Their proof uses a different idea from ours. Instead of telescoping, it uses a three-term
recurrence in the row index: (row m+2 of M*T) = -m (row m+1 of M*T) + T(m+2,k) - T(m+1,k) - 2 T(m,k).
It then proves M*T = I by strong induction, and gets T*M = I from `mul_eq_one_comm`.

### Round 2: local check

`python tools/check.py oeis-A338198` prints `PASS: Lean verified -> solved` (about 16 minutes,
cold build), with our `Proof.lean` unchanged against the locked statement. Ours is a second,
independent proof. The result was public on Left to Solve before we added the problem, so the
outcome is `already-solved` (same as A394431 and A399793), with no `results/` write-up.
