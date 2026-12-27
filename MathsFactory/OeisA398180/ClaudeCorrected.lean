import MathsFactory.OeisA398180.Statement

/-!
Helper (claude-opus-5-5): the five identities of OEIS A398180 with the row-sum offset
corrected, fully proved. This is NOT the locked claim: `Statement.lean` follows the entry
literally, and its row-sum clause ("A193657(n) = row sums of row n", rows from 1) is false.
Here the row-sum identity is the one that actually holds: the sum of row `n + 1` is
A193657(n). `literal_rowsum_ne` shows the literal identity fails for every row `n ≥ 1`.

Idea. Write row `N + 1` as `T(N+1, k+2) = N * Sum_{m=1..N} T(m, k+1)`. Then
* `T(m, k) = 0` for `1 ≤ m < k` (induction on `k`), so diagonal and subdiagonal entries only see
  one or two nonzero terms of the sum, and column 2 is `N * N`;
* for any weight `c`, the weighted row sum `V c n = Sum_{k=1..n} c^k T(n, k)` satisfies
  `V c (N+1) = c + c * N * Sum_{m=1..N} V c m`. With `c = 1` this gives the row sums
  (the prefix sums are A002627), and with `c = -1` a three-term recurrence that matches A000255.
-/

namespace MathsFactory.OeisA398180.ClaudeCorrected

open MathsFactory.OeisA398180

open Finset

/-- Sums over `Icc 1 n` as sums over `range n`. -/
theorem sum_Icc_one {M : Type*} [AddCommMonoid M] (f : ℕ → M) (n : ℕ) :
    ∑ k ∈ Icc 1 n, f k = ∑ k ∈ range n, f (k + 1) := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_Icc_succ_top (by omega), ih, sum_range_succ]

/-- The recurrence for row `N + 1`, with the sum reindexed as `Sum_{m=1..N} T(m, k+1)`. -/
theorem T_succ_add_two (N k : ℕ) :
    T (N + 1) (k + 2) = N * ∑ m ∈ range N, T (m + 1) (k + 1) := by
  rw [T, Nat.add_sub_cancel, sum_Icc_one]
  congr 1
  have h := sum_range_reflect (fun m => T (m + 1) (k + 1)) N
  rw [← h]
  apply sum_congr rfl
  intro i hi
  have : i < N := mem_range.mp hi
  congr 1
  omega

/-- Entries to the right of the diagonal vanish: `T(m+1, k+1) = 0` for `m < k`. -/
theorem T_eq_zero (k : ℕ) : ∀ m, m < k → T (m + 1) (k + 1) = 0 := by
  induction k with
  | zero => intro m hm; omega
  | succ k ih =>
    intro m hm
    rw [T_succ_add_two]
    apply mul_eq_zero_of_right
    apply sum_eq_zero
    intro j hj
    exact ih j (by have := mem_range.mp hj; omega)

/-- Column 2: `T(n+1, 2) = n^2`. -/
theorem col2 (n : ℕ) : T (n + 1) 2 = n ^ 2 := by
  rw [T_succ_add_two n 0]
  have h1 : ∀ m, T (m + 1) (0 + 1) = 1 := fun _ => rfl
  simp only [h1, sum_const, card_range, smul_eq_mul, mul_one, sq]

/-- Diagonal: `T(n+1, n+1) = n!`. -/
theorem diag (n : ℕ) : T (n + 1) (n + 1) = n.factorial := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [T_succ_add_two, sum_range_succ, ih,
      sum_eq_zero (fun j hj => T_eq_zero n j (mem_range.mp hj)), Nat.factorial_succ]
    ring

/-- Subdiagonal: `T(m+2, m+1) = m * m! + |s(m+2, 2)|`. -/
theorem subdiag (m : ℕ) :
    T (m + 2) (m + 1) = m * m.factorial + Nat.stirlingFirst (m + 2) 2 := by
  induction m with
  | zero => decide
  | succ m ih =>
    have hs1 : Nat.stirlingFirst (m + 2) 1 = (m + 1).factorial := Nat.stirlingFirst_one_right (m + 1)
    have hs2 : Nat.stirlingFirst (m + 1 + 2) 2 =
        (m + 2) * Nat.stirlingFirst (m + 2) 2 + Nat.stirlingFirst (m + 2) 1 :=
      Nat.stirlingFirst_succ_succ (m + 2) 1
    rw [T_succ_add_two, sum_range_succ, sum_range_succ, ih, diag,
      sum_eq_zero (fun j hj => T_eq_zero m j (mem_range.mp hj)), hs2, hs1, Nat.factorial_succ]
    ring

/-- Weighted row sum `V c n = Sum_{k=1..n} c^k T(n, k)`. -/
def V (c : ℤ) (n : ℕ) : ℤ :=
  ∑ k ∈ range n, c ^ (k + 1) * (T n (k + 1) : ℤ)

/-- Summing row `m + 1` over more columns than it has changes nothing. -/
theorem sum_row_extend (c : ℤ) (m N : ℕ) (h : m < N) :
    ∑ k ∈ range N, c ^ (k + 1) * (T (m + 1) (k + 1) : ℤ) = V c (m + 1) := by
  unfold V
  symm
  apply sum_subset (range_subset_range.mpr h)
  intro k _ hk
  rw [mem_range] at hk
  rw [T_eq_zero k m (by omega)]
  simp

/-- The weighted row-sum recurrence `V c (N+1) = c + c * N * Sum_{m=1..N} V c m`. -/
theorem V_succ (c : ℤ) (N : ℕ) :
    V c (N + 1) = c + c * N * ∑ m ∈ range N, V c (m + 1) := by
  have h1 : ∀ m ∈ range N,
      V c (m + 1) = ∑ k ∈ range N, c ^ (k + 1) * (T (m + 1) (k + 1) : ℤ) :=
    fun m hm => (sum_row_extend c m N (mem_range.mp hm)).symm
  rw [sum_congr rfl h1, sum_comm, mul_sum, V, sum_range_succ']
  have hT1 : T (N + 1) (0 + 1) = 1 := rfl
  rw [hT1, add_comm]
  congr 1
  · simp
  · apply sum_congr rfl
    intro k _
    rw [T_succ_add_two]
    push_cast
    rw [← mul_sum]
    ring

/-- Prefix sums of the row sums are A002627. -/
theorem prefix_one (n : ℕ) : ∑ m ∈ range n, V 1 (m + 1) = A002627 n := by
  induction n with
  | zero => simp [A002627]
  | succ n ih =>
    rw [sum_range_succ, ih, V_succ, ih]
    simp only [A002627]
    push_cast
    ring

/-- Row sums: the sum of row `n + 1` is A193657(n). -/
theorem rowsum (n : ℕ) : ((∑ k ∈ Icc 1 (n + 1), T (n + 1) k : ℕ) : ℤ) = A193657 n := by
  have hV : ((∑ k ∈ Icc 1 (n + 1), T (n + 1) k : ℕ) : ℤ) = V 1 (n + 1) := by
    rw [sum_Icc_one, V]
    push_cast
    simp
  rw [hV, V_succ, prefix_one, A193657]
  simp only [A002627]
  push_cast
  ring

/-- The alternating row sums satisfy a three-term recurrence. -/
theorem U_rec (N : ℕ) :
    V (-1) (N + 3) = -(N : ℤ) * V (-1) (N + 2) + ((N : ℤ) - 1) * V (-1) (N + 1) := by
  have h1 := V_succ (-1) N
  have h2 : V (-1) (N + 2) = -1 + -1 * ((N : ℤ) + 1) *
      (∑ m ∈ range N, V (-1) (m + 1) + V (-1) (N + 1)) := by
    rw [V_succ, sum_range_succ]
    push_cast
    ring
  have h3 : V (-1) (N + 3) = -1 + -1 * ((N : ℤ) + 2) *
      (∑ m ∈ range N, V (-1) (m + 1) + V (-1) (N + 1) + V (-1) (N + 2)) := by
    rw [V_succ, sum_range_succ, sum_range_succ]
    push_cast
    ring
  linear_combination h3 - 2 * h2 + h1

/-- `V (-1) (n + 3) = (-1)^n * A000255(n)`, proved together with the next case. -/
theorem alt_main (n : ℕ) :
    V (-1) (n + 3) = (-1) ^ n * A000255 n ∧
      V (-1) (n + 4) = (-1) ^ (n + 1) * A000255 (n + 1) := by
  induction n with
  | zero => constructor <;> decide
  | succ n ih =>
    refine ⟨ih.2, ?_⟩
    have h := U_rec (n + 2)
    have hA : (A000255 (n + 2) : ℤ) = (n + 2) * A000255 (n + 1) + (n + 1) * A000255 n := by
      simp only [A000255]
      push_cast
      ring
    have e1 : V (-1) (n + 1 + 4) = V (-1) (n + 2 + 3) := rfl
    have e2 : V (-1) (n + 4) = V (-1) (n + 2 + 2) := rfl
    have e3 : V (-1) (n + 3) = V (-1) (n + 2 + 1) := rfl
    rw [e1, h, ← e2, ← e3, ih.1, ih.2, show n + 1 + 1 = n + 2 from rfl, hA]
    push_cast
    ring

/-- The literal row-sum identity of the entry ("A193657(n) = row sums of row n", rows from 1)
fails for every row `n ≥ 1`: row `n` sums to A193657(n-1), and A193657 is strictly increasing. -/
theorem literal_rowsum_ne (n : ℕ) (hn : 1 ≤ n) :
    ((∑ k ∈ Icc 1 n, T n k : ℕ) : ℤ) ≠ A193657 n := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rw [rowsum m]
  unfold A193657
  simp only [A002627]
  push_cast
  have ha : (0 : ℤ) ≤ A002627 m := Int.natCast_nonneg _
  have hm : (0 : ℤ) ≤ m := Int.natCast_nonneg _
  intro h
  nlinarith [mul_nonneg (mul_nonneg hm hm) ha, mul_nonneg hm ha]

/-- The five identities with the row-sum offset corrected (row `n + 1`, i.e. rows counted
from 0). The other four clauses are exactly those of `Claim`. -/
def CorrectedClaim : Prop :=
  (∀ n : ℕ, T (n + 1) (n + 1) = n.factorial) ∧
  (∀ n : ℕ, 1 ≤ n → T (n + 1) n = A125062 n) ∧
  (∀ n : ℕ, 1 ≤ n → T (n + 1) 2 = n ^ 2) ∧
  (∀ n : ℕ, ((∑ k ∈ Icc 1 (n + 1), T (n + 1) k : ℕ) : ℤ) = A193657 n) ∧
  (∀ n : ℕ, (A000255 n : ℤ) = ∑ k ∈ Icc 1 (n + 3), (T (n + 3) k : ℤ) * (-1) ^ (n + k))

theorem corrected : CorrectedClaim := by
  refine ⟨diag, ?_, fun n _ => col2 n, rowsum, ?_⟩
  · intro n hn
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    rw [subdiag]
    simp [A125062]
  · intro n
    have h : ∑ k ∈ Icc 1 (n + 3), (T (n + 3) k : ℤ) * (-1) ^ (n + k) =
        (-1) ^ n * V (-1) (n + 3) := by
      rw [sum_Icc_one, V, mul_sum]
      apply sum_congr rfl
      intro k _
      rw [pow_add]
      ring
    have hsq : ((-1 : ℤ) ^ n) * (-1) ^ n = 1 := by
      rw [← mul_pow]
      norm_num
    rw [h, (alt_main n).1]
    linear_combination (-(A000255 n : ℤ)) * hsq

end MathsFactory.OeisA398180.ClaudeCorrected
