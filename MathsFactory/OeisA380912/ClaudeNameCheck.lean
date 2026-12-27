import MathsFactory.OeisA380912.Proof

/-!
Helper (claude family): a sanity check on the definition of A089942 in `Statement.lean`.

`Statement.lean` defines A089942 by Philippe Deléham's recurrence (a comment in the entry).
The entry's name is "Inverse binomial matrix applied to A039599". This file proves that the
two agree: `A089942(n,k) = Σ_{j=0..n} (-1)^(n-j) C(n,j) A039599(j,k)`, with A039599 given by
its formula `T(n,k) = (2k+1) * binomial(2n,n-k) / (n+k+1)` (Deutsch; Deléham), zero for `k > n`.

Idea: `1 + x + x^2 = (1+x)^2 - x`, so by the binomial theorem
`t(n, n+k) = Σ_j (-1)^(n-j) C(n,j) C(2j, j+k)`, and
`C(2j, j+k) - C(2j, j+k+1) = A039599(j,k)`.
-/

namespace MathsFactory.OeisA380912

open Polynomial Finset

/-- A039599 by the formula `T(n,k) = (2k+1) * binomial(2n, n-k) / (n+k+1)` (Deutsch, Deléham),
with `T(n,k) = 0` for `k > n`. -/
noncomputable def A039599 (n k : ℕ) : ℚ :=
  if k ≤ n then (2 * k + 1) * ((2 * n).choose (n - k) : ℚ) / (n + k + 1) else 0

example : A039599 3 1 = 9 := by norm_num [A039599, Nat.choose]
example : A039599 4 2 = 20 := by norm_num [A039599, Nat.choose]

/-- `t(n, n+k) = Σ_j (-1)^(n-j) C(n,j) C(2j, j+k)`, from `1 + x + x^2 = (1+x)^2 - x`. -/
theorem t_eq_sum (n k : ℕ) :
    t n (n + k) = ∑ j ∈ range (n + 1), (-1) ^ (n - j) * (n.choose j : ℤ) * ((2 * j).choose (j + k) : ℤ) := by
  have hq : (1 + X + X ^ 2 : ℤ[X]) = (1 + X) ^ 2 + (-X) := by ring
  rw [t, hq, add_pow, finsetSum_coeff]
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj : j ≤ n := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
  have e : ((1 + X) ^ 2) ^ j * (-X) ^ (n - j) * (n.choose j : ℤ[X])
      = C ((-1) ^ (n - j) * (n.choose j : ℤ)) * ((1 + X) ^ (2 * j) * X ^ (n - j)) := by
    rw [← pow_mul, neg_pow, C_mul, C_pow, C_neg, C_1, map_natCast]
    ring
  rw [e, coeff_C_mul, show n + k = (j + k) + (n - j) by omega, coeff_mul_X_pow,
    coeff_one_add_X_pow]

/-- `C(2n, n+k) - C(2n, n+k+1) = A039599(n, k)`. -/
theorem choose_sub_choose (n k : ℕ) :
    ((2 * n).choose (n + k) : ℚ) - ((2 * n).choose (n + k + 1) : ℚ) = A039599 n k := by
  unfold A039599
  split_ifs with hk
  · have hs : (2 * n).choose (n - k) = (2 * n).choose (n + k) :=
      Nat.choose_symm_of_eq_add (by omega)
    have hr := Nat.choose_succ_right_eq (2 * n) (n + k)
    rw [show 2 * n - (n + k) = n - k by omega] at hr
    have hr' : ((2 * n).choose (n + k + 1) : ℚ) * (n + k + 1)
        = ((2 * n).choose (n + k) : ℚ) * (n - k) := by
      have := congrArg (Nat.cast : ℕ → ℚ) hr
      push_cast [Nat.cast_sub hk] at this
      exact this
    rw [hs, eq_div_iff (by positivity)]
    linear_combination (-1 : ℚ) * hr'
  · rw [Nat.choose_eq_zero_of_lt (by omega), Nat.choose_eq_zero_of_lt (by omega)]
    simp

/-- A089942 is the inverse binomial matrix applied to A039599 (the name of A089942):
`A089942(n,k) = Σ_j (-1)^(n-j) C(n,j) A039599(j,k)`. -/
theorem A089942_eq_inverse_binomial (n k : ℕ) :
    (A089942 n k : ℚ) = ∑ j ∈ range (n + 1), (-1) ^ (n - j) * (n.choose j : ℚ) * A039599 j k := by
  have h := A089942_eq_D n k
  rw [D, t_eq_sum, show n + k + 1 = n + (k + 1) by omega, t_eq_sum, ← Finset.sum_sub_distrib] at h
  have h' : (A089942 n k : ℚ) = ((A089942 n k : ℤ) : ℚ) := by norm_cast
  rw [h', h]
  push_cast
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← choose_sub_choose, show j + (k + 1) = j + k + 1 by omega]
  ring

end MathsFactory.OeisA380912
