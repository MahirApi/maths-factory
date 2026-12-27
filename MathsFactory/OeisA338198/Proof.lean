import MathsFactory.OeisA338198.Statement

/-!
# Proof of the A338198 inverse conjecture

We show `M * T = 1` for every truncation; since the truncations are square, this makes the
truncation of `M` the inverse of the truncation of `T` (`Matrix.inv_eq_left_inv`).

Row `n` of `M * T`, column `k`: for `k > n` every term vanishes, the cases `k = n` and
`k = n - 1` are direct, and for `n = k + m + 2` the sum over `k ≤ j ≤ n - 2` splits into two
telescoping sums with antiderivatives `phiA` and `psiB` (in the variable `i = j - k`):
* `phiA k (i+1) - phiA k i = (-1)^i * ((k+i)^2 - 2) * 2^i / (k+i)!`,
* `psiB k (i+1) - psiB k i = ((k+i)^2 - 2) / (k+i)!`.
-/

namespace MathsFactory.OeisA338198

open Finset

/-! ### Values of `T` and `M` -/

lemma T_zero_of_lt {j k : ℕ} (h : j < k) : T j k = 0 := by
  unfold T
  rw [if_neg (by omega)]

lemma T_add (k a : ℕ) :
    T (k + a) k = (((k : ℚ) + 1) * 2 ^ a - ((k : ℚ) - 2) * (-1) ^ a) / 3 := by
  unfold T
  rw [if_pos (by omega), Nat.add_sub_cancel_left]

lemma T_diag (n : ℕ) : T n n = 1 := by
  unfold T
  rw [if_pos le_rfl, Nat.sub_self]
  ring

lemma M_diag (n : ℕ) : M n n = 1 := by
  unfold M
  rw [if_pos rfl]

lemma M_sub_one (j : ℕ) : M (j + 1) j = -((j : ℚ)) := by
  unfold M
  rw [if_neg (by omega), if_pos rfl]
  push_cast
  ring

lemma M_add (k a : ℕ) :
    M (k + a + 2) k =
      (-1) ^ (a + 2) * ((k : ℚ) ^ 2 - 2) * ((k + a).factorial : ℚ) / (k.factorial : ℚ) := by
  unfold M
  rw [if_neg (by omega), if_neg (by omega), if_pos (by omega),
    show k + a + 2 - k = a + 2 by omega, show k + a + 2 - 2 = k + a by omega]

lemma M_zero_of_lt {n j : ℕ} (h : n < j) : M n j = 0 := by
  unfold M
  rw [if_neg (by omega), if_neg (by omega), if_neg (by omega)]

/-! ### The two telescoping sums -/

/-- Antiderivative for the `2^j`-part. -/
def phiA (k i : ℕ) : ℚ :=
  (-1) ^ i * ((k + i : ℕ) : ℚ) * (2 - ((k + i : ℕ) : ℚ)) * 2 ^ i / ((k + i).factorial : ℚ)

/-- Antiderivative for the `(-1)^j`-part. -/
def psiB (k i : ℕ) : ℚ :=
  -(((k + i : ℕ) : ℚ) + 1) * ((k + i : ℕ) : ℚ) / ((k + i).factorial : ℚ)

lemma phiA_step (k i : ℕ) :
    phiA k (i + 1) - phiA k i =
      (-1) ^ i * (((k + i : ℕ) : ℚ) ^ 2 - 2) * 2 ^ i / ((k + i).factorial : ℚ) := by
  unfold phiA
  rw [show k + (i + 1) = (k + i) + 1 from rfl, Nat.factorial_succ]
  have h : ((k + i).factorial : ℚ) ≠ 0 := by positivity
  have h2 : (k : ℚ) + i + 1 ≠ 0 := by positivity
  push_cast
  field_simp
  ring

lemma psiB_step (k i : ℕ) :
    psiB k (i + 1) - psiB k i = (((k + i : ℕ) : ℚ) ^ 2 - 2) / ((k + i).factorial : ℚ) := by
  unfold psiB
  rw [show k + (i + 1) = (k + i) + 1 from rfl, Nat.factorial_succ]
  have h : ((k + i).factorial : ℚ) ≠ 0 := by positivity
  have h2 : (k : ℚ) + i + 1 ≠ 0 := by positivity
  push_cast
  field_simp
  ring

lemma sumA (k m : ℕ) :
    ∑ i ∈ range m, (-1) ^ i * (((k + i : ℕ) : ℚ) ^ 2 - 2) * 2 ^ i / ((k + i).factorial : ℚ)
      = phiA k m - phiA k 0 := by
  rw [← Finset.sum_range_sub (phiA k)]
  exact Finset.sum_congr rfl fun i _ => (phiA_step k i).symm

lemma sumB (k m : ℕ) :
    ∑ i ∈ range m, (((k + i : ℕ) : ℚ) ^ 2 - 2) / ((k + i).factorial : ℚ)
      = psiB k m - psiB k 0 := by
  rw [← Finset.sum_range_sub (psiB k)]
  exact Finset.sum_congr rfl fun i _ => (psiB_step k i).symm

/-! ### Rows of `M * T` -/

lemma sum_below_zero (n k : ℕ) : ∑ j ∈ range k, M n j * T j k = 0 := by
  apply Finset.sum_eq_zero
  intro j hj
  rw [Finset.mem_range] at hj
  rw [T_zero_of_lt hj, mul_zero]

/-- The middle part of row `n = k + m + 2`: columns `k ≤ j ≤ n - 2`. -/
lemma sum_middle (k m : ℕ) :
    ∑ j ∈ range (k + m + 1), M (k + m + 1 + 1) j * T j k
      = (-1) ^ m * ((k + m).factorial : ℚ) / 3 *
        (((k : ℚ) + 1) * (phiA k (m + 1) - phiA k 0)
          - ((k : ℚ) - 2) * (psiB k (m + 1) - psiB k 0)) := by
  rw [show k + m + 1 = k + (m + 1) by ring, Finset.sum_range_add, sum_below_zero, zero_add,
    ← sumA, ← sumB, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mem_range] at hi
  obtain ⟨d, rfl⟩ : ∃ d, m = i + d := ⟨m - i, by omega⟩
  rw [show k + (i + d + 1) + 1 = k + i + d + 2 by ring, M_add, T_add,
    show k + i + d = k + (i + d) by ring]
  rcases neg_one_pow_eq_or ℚ i with h | h <;> rcases neg_one_pow_eq_or ℚ d with h' | h' <;>
    · simp only [pow_add, h, h']
      ring

/-- Row `n` of `M * T` is the `n`-th unit row. -/
theorem row_mul (n k : ℕ) : ∑ j ∈ range (n + 1), M n j * T j k = if n = k then 1 else 0 := by
  rcases lt_or_ge n k with h | h
  · rw [if_neg (by omega)]
    apply Finset.sum_eq_zero
    intro j hj
    rw [Finset.mem_range] at hj
    rw [T_zero_of_lt (by omega), mul_zero]
  · obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_le h
    rcases a with _ | _ | m
    · -- n = k
      rw [add_zero, if_pos rfl, Finset.sum_range_succ, sum_below_zero, M_diag, T_diag]
      ring
    · -- n = k + 1
      show ∑ j ∈ range (k + 1 + 1), M (k + 1) j * T j k = if k + 1 = k then 1 else 0
      rw [if_neg (by omega), Finset.sum_range_succ, Finset.sum_range_succ, sum_below_zero,
        M_diag, M_sub_one, T_diag, T_add k 1]
      ring
    · -- n = k + m + 2
      show ∑ j ∈ range (k + m + 1 + 1 + 1), M (k + m + 1 + 1) j * T j k
          = if k + m + 1 + 1 = k then 1 else 0
      have hT1 : T (k + m + 1) k
          = (((k : ℚ) + 1) * 2 ^ (m + 1) - ((k : ℚ) - 2) * (-1) ^ (m + 1)) / 3 := by
        rw [show k + m + 1 = k + (m + 1) by ring]
        exact T_add k (m + 1)
      have hT2 : T (k + m + 1 + 1) k
          = (((k : ℚ) + 1) * 2 ^ (m + 1 + 1) - ((k : ℚ) - 2) * (-1) ^ (m + 1 + 1)) / 3 := by
        rw [show k + m + 1 + 1 = k + (m + 1 + 1) by ring]
        exact T_add k (m + 1 + 1)
      rw [if_neg (by omega), Finset.sum_range_succ, Finset.sum_range_succ, sum_middle,
        M_diag, M_sub_one, hT1, hT2]
      unfold phiA psiB
      rw [show k + (m + 1) = k + m + 1 by ring, add_zero, Nat.factorial_succ]
      have hf : ((k + m).factorial : ℚ) ≠ 0 := by positivity
      have hk : (k.factorial : ℚ) ≠ 0 := by positivity
      have hkm : (k : ℚ) + m + 1 ≠ 0 := by positivity
      push_cast
      rcases neg_one_pow_eq_or ℚ m with h | h <;>
        · simp only [pow_succ (-1 : ℚ), h]
          field_simp
          ring

/-! ### The conjecture -/

theorem proof : Claim := by
  intro N
  apply Matrix.inv_eq_left_inv
  ext i k
  rw [Matrix.mul_apply, Matrix.one_apply]
  simp only [Matrix.of_apply]
  rw [Fin.sum_univ_eq_sum_range (fun j => M i j * T j k) N,
    ← Finset.sum_subset (Finset.range_subset_range.mpr (show (i : ℕ) + 1 ≤ N from i.isLt)) ?_,
    row_mul]
  · by_cases hik : i = k
    · subst hik
      simp
    · rw [if_neg hik, if_neg (fun h => hik (Fin.ext h))]
  · intro j _ hj
    rw [Finset.mem_range] at hj
    rw [M_zero_of_lt (by omega), zero_mul]

end MathsFactory.OeisA338198
