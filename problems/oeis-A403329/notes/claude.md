# oeis-A403329: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the entry (Stefano Spezia, created 2026-12-09, revision 22 of 2026-12-14) still
says "Conjecture: a(n) = 4*a(n-1) - 2*a(n-2) for n >= 4 (verified for n <= 16). - Fatih Sik".
A web search found no proof. The arXiv paper "Proofs of several OEIS conjectures on
determinants and permanents" (arXiv:2606.09913) predates the entry, so it can't cover it.

Probe: [probe.py](../../../experiments/oeis-A403329/claude/probe.py), about 6 s by default.
* The composition formula below equals the permanent computed from the definition (n <= 6).
* Brute force over all (n+1)! assignments: the minimum equals A_n for 2 <= n <= 9, and for
  3 <= n <= 9 the only minimizer is t_{-1} = 1, t_k = k + 2. (n = 2 has four minimizers;
  a(1) = 1 < A_1 = 2, which is why the recurrence starts at n = 4.)
* Base cases of the t_0 = 1 step (m <= 6) hold.

### Setup

Matrix entry (i, j) = t_{j-i} for j >= i - 1, and 0 below the subdiagonal. Write s = t_{-1}.
Expanding along the first row (the minor after deleting row 1 and column j is block
triangular, with s on the diagonal of a (j-1)x(j-1) block and the (n-j)-size matrix of the
same shape) gives

  per = P_n,  P_0 = 1,  P_m = sum_{j=1..m} w_j P_{m-j},  w_j = t_{j-1} s^{j-1},

that is, P_n = sum over compositions (c_1, ..., c_k) of n of prod_i w_{c_i}.
Let A_m be the value for w_j = j + 1 (s = 1, t_k = k + 2): A_0 = 1, A_1 = 2, A_2 = 7,
A_3 = 24, ... with g.f. (1-x)^2/(1-4x+2x^2), so A_m = 4A_{m-1} - 2A_{m-2} for m >= 3.
The conjecture is equivalent to: for n >= 2, every assignment has P_n >= A_n (equality is
attained), because a(n) = A_n for n >= 2 gives the recurrence for n >= 4.

### Informal proof (complete)

**Lemma A.** Let w_1, w_2, ... be positive numbers such that for every m the i-th smallest
of w_1, ..., w_m is at least i + 1 (true if they are distinct integers >= 2). Then
P_m(w) >= A_m for all m.
*Proof.* Induction on m. P_m = sum_j w_j P_{m-j} >= sum_j w_j A_{m-j}. A is increasing
(A_k >= 2A_{k-1}), so A_{m-j} decreases in j. By the rearrangement inequality the sum is at
least sum_i w_(i) A_{m-i} (sorted w paired with decreasing A), which is at least
sum_i (i+1) A_{m-i} = A_m. ∎

**Case s = 1.** Then w_j = t_{j-1} are distinct integers in {2, ..., n+1}; Lemma A applies.

**Case s >= 2, 1 = t_k with k >= 1.** Swap the values of s and t_k. The new weights are
w'_j = t_{j-1} <= t_{j-1} s^{j-1} = w_j for j - 1 != k, and w'_{k+1} = s <= s^k = w_{k+1}.
P_n has nonnegative coefficients, so P_n(w) >= P_n(w') >= A_n by the s = 1 case.

**Case s >= 2, t_0 = 1.** Now s, t_1, t_2, ... are distinct integers >= 2, w_1 = 1, and for
j >= 2, w_j = t_{j-1} s^{j-1} >= 3 * 2^(j-1) (the smallest choices are s = 2, t = 3 or
s = 3, t = 2). P_0 = P_1 = 1. Claim: P_m >= A_m for all m >= 2. Base cases m = 2, 3, 4: by
monotonicity we may replace the m values s, t_1, ..., t_{m-1} by 2, ..., m+1 in the same
order, and the probe checks every such arrangement. Step m >= 5, assuming the claim for
2 <= k < m:
  P_m >= A_{m-1} + sum_{j=2..m-2} w_j A_{m-j} + w_{m-1} + w_m,
while, using A_m = sum_{j>=1} (j+1) A_{m-j} and A_{m-1} = sum_{j>=2} j A_{m-j},
  A_m - A_{m-1} = A_{m-1} + sum_{j=2..m-2} (j+1) A_{m-j} + 2m + (m+1),
  A_{m-1} = sum_{j=2..m-2} j A_{m-j} + 2(m-1) + m.
So it suffices that w_j >= 2j + 1 (2 <= j <= m-2), w_{m-1} >= 4m - 2 and w_m >= 2m + 1.
All follow from w_j >= 3 * 2^(j-1) when m >= 5 (3 * 2^(m-2) >= 4m - 2 holds from m = 5). ∎

Hence a(n) = A_n for every n >= 2, and a(n) = 4a(n-1) - 2a(n-2) for n >= 4.

### Notes for the Statement.lean writer

* Faithful definition: `Matrix (Fin n) (Fin n) ℕ` with entry `if j + 1 ≥ i then t (j + 1 - i) else 0`,
  where `t : Fin (n+1) → ℕ` is `fun k => σ k + 1` for `σ : Equiv.Perm (Fin (n+1))`
  (index k stands for t_{k-1}). `a n` = the minimum of `Matrix.permanent` over σ, e.g. as
  `Finset.univ.inf'` over permutations. The claim:
  `∀ n ≥ 4, a n = 4 * a (n-1) - 2 * a (n-2)` (natural subtraction is safe here because
  4a(n-1) > 2a(n-2), but the reviewer should check it; stating it as
  `a n + 2 * a (n-2) = 4 * a (n-1)` avoids the question).
* Add `decide`/`norm_num` checks of a(2) = 7 and a(3) = 24 if they are cheap; `a 3` needs
  24 permutations of 4 values times 6-term permanents.
* Lean proof plan: (i) prove `permanent = P n` by expanding along the first row (Mathlib has
  `Matrix.permanent` but no Laplace expansion, so do it from the definition, or by induction
  with `Fin.cons`); this is the bulk of the work. (ii) Lemma A with
  `Finset.sum`-rearrangement (Mathlib has `MonovaryOn.sum_smul_comp_perm_le_sum_smul` style
  results). (iii) The three cases. (iv) Attainment by σ = id.

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness check, problem already solved

* OEIS history (https://oeis.org/history?seq=A403329): revision #23 (Franco Celeste,
  2026-12-15) adds the link "Lean 4 proof that A403329(n) = A003480(n) for n >= 2" to
  https://github.com/FrancoCelesteAI/a403329 and appends "[Proved in Celeste (2026)]" to the
  FORMULA line. Revision #25 (Sean A. Irvine, 2026-12-23) is still in draft, with the editor
  asking whether the proof was verified. The published page (#22) does not show the note yet.
* The repository (Apache-2.0; Lean file last changed in commit 7c3814d of 2026-12-13, head
  7e0cb99 of 2026-12-15) has one proof file, `A403329/Basic.lean`, 684 lines,
  sha256 7936719459725cd796c273f1aef0d97ef8cc5d60a0e6594708d0c58b684eb9e3. I read all of it:
  pure Mathlib, no `sorry`, `axiom`, `native_decide` or metaprogramming.
* **Checked here:** compiled with this project's toolchain (Lean v4.38.0-rc2 + our Mathlib;
  the repo pins v4.37.0-rc2) via `lake env lean` on a scratch copy (~8 min cold). It builds
  with one deprecation warning (`induction'`), and `#print axioms` shows only
  `propext, Classical.choice, Quot.sound` for `minimum_permanent` and `recurrence`.
* Their statement matches the OEIS definition:
  * Matrix `HT n s a` has `s` at `(i, j)` when `j + 1 = i`, `a (j - i)` when `i <= j`, and 0
    otherwise.
  * The entries are `s = σ(last) + 1` and `a j = σ j + 1` (j < n) for
    `σ : Perm (Fin (n+1))`, so they are exactly 1..n+1.
  * `minimum_permanent : ∀ n ≥ 2, IsLeast {per (M n σ)} (A003480 n)`.
  * `recurrence : (∀ n, IsLeast (perms n) (a n)) → ∀ n ≥ 4, a n + 2 a(n-2) = 4 a(n-1)`.
  So the conjecture is proved and machine-checked.
* Their route differs from our scout sketch. There is a general comparison lemma: if the
  partial sums of the weights v dominate those of u and u 0 >= 1, then P u n <= P v n. It is
  proved by a power-series identity plus summation by parts, and it replaces the
  rearrangement and exchange arguments. They prove the permanent expansion along the first
  column (`permanent_succ_column_zero`) through `Equiv.Perm.decomposeFin`. Both are worth
  reusing for other permanent problems.

Outcome: `already-solved`. No Statement.lean was written.
