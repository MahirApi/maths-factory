import Mathlib

/-!
# MathOverflow 518031: a divisibility criterion for integer polynomials

Source: https://mathoverflow.net/questions/518031/a-divisibility-criterion-for-integer-polynomials
(asked by Dattier, 2026-11-20). Exact wording of the question:

"For $P\in\mathbb Q[x]$, $\|P\|$ denotes the sum of the absolute values of its coefficients.
Let $P,Q\in\mathbb{Z}[x]$, and $P(n)\mid Q(n)$ for every integer
$n\in[0,(\deg(P)+1)\times\|P\|+(\deg(Q)+1)\times\|Q\|]$.
(with the convention $0\mid m\iff m=0$)
Question. Is it true that $P\mid Q$ in $\mathbb{Q}[x]$?"

Formalization choices:
* `deg` is `Polynomial.natDegree` (so the zero polynomial has degree `0`; for `P = 0` or `Q = 0`
  the claim is trivially true either way).
* `‖P‖` is `norm1 P`, the sum of `|P.coeff i|` over `i ≤ natDegree P` (all other coefficients
  are zero).
* Divisibility of values is `Int` divisibility, where `0 ∣ m ↔ m = 0`, matching the convention.
* `P ∣ Q` in `ℚ[x]` is divisibility of the images under `ℤ → ℚ`.
-/

namespace MathsFactory.Mo518031

open Polynomial

/-- `‖P‖`: the sum of the absolute values of the coefficients of `P`. -/
noncomputable def norm1 (P : ℤ[X]) : ℤ :=
  ∑ i ∈ Finset.range (P.natDegree + 1), |P.coeff i|

/-- The right end of the range: `(deg P + 1) ‖P‖ + (deg Q + 1) ‖Q‖`. -/
noncomputable def bound (P Q : ℤ[X]) : ℤ :=
  ((P.natDegree : ℤ) + 1) * norm1 P + ((Q.natDegree : ℤ) + 1) * norm1 Q

/-- The question of MathOverflow 518031, as a yes/no claim. -/
def Claim : Prop :=
  ∀ P Q : ℤ[X],
    (∀ n : ℤ, 0 ≤ n → n ≤ bound P Q → P.eval n ∣ Q.eval n) →
    P.map (Int.castRingHom ℚ) ∣ Q.map (Int.castRingHom ℚ)

/-- Sanity check: `‖x + 2‖ = 3`. -/
example : norm1 (X + C 2) = 3 := by
  have hP : (X + C 2 : ℤ[X]).natDegree = 1 := natDegree_X_add_C 2
  rw [norm1, hP]
  simp [Finset.sum_range_succ, coeff_X]

/-- Sanity check: `‖x^14 - x^2‖ = 2`. -/
example : norm1 (X ^ 14 - X ^ 2 : ℤ[X]) = 2 := by
  have h : (X ^ 14 - X ^ 2 : ℤ[X]).natDegree = 14 := by
    rw [natDegree_sub_eq_left_of_natDegree_lt] <;> simp
  simp [norm1, h, Finset.sum_range_succ, coeff_X_pow]

/-- Sanity check: for the asker's example `P = x + 2`, `Q = x^14 - x^2`, the bound is
`2 * 3 + 15 * 2 = 36`. -/
example : bound (X + C 2) (X ^ 14 - X ^ 2 : ℤ[X]) = 36 := by
  have h : (X ^ 14 - X ^ 2 : ℤ[X]).natDegree = 14 := by
    rw [natDegree_sub_eq_left_of_natDegree_lt] <;> simp
  have hP : (X + C 2 : ℤ[X]).natDegree = 1 := natDegree_X_add_C 2
  rw [bound, norm1, norm1, h, hP]
  simp [Finset.sum_range_succ, coeff_X, coeff_X_pow]

end MathsFactory.Mo518031
