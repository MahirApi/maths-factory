import Mathlib

/-!
# MathOverflow 507196, Statement 2

Source: Marcel K. Goh, "Which (if any) of these sumset inequalities hold?",
https://mathoverflow.net/questions/507196/which-if-any-of-these-sumset-inequalities-hold

Exact wording (Statement 2): "For all finite subsets $A$ and $B$ of ${\bf R}$ we have
$$|(A+B)\cdot A| \ge |B\cdot A|.$$"

Here `A + B = {a + b}` and `X * Y = {x * y}` are the pointwise sum and product of finite
sets (Mathlib's `Pointwise` operations on `Finset ℝ`), and `|·|` is `Finset.card`.
-/

namespace MathsFactory.Mo507196

open scoped Pointwise

/-- Statement 2 of MathOverflow 507196: `|(A+B)·A| ≥ |B·A|` for all finite `A, B ⊆ ℝ`. -/
def Claim : Prop :=
  ∀ A B : Finset ℝ, ((A + B) * A).card ≥ (B * A).card

/-- Sanity check of the notation: `({1} + {2}) * {3, 4} = {9, 12}`. -/
example : (({1} + {2}) * {3, 4} : Finset ℝ) = {9, 12} := by
  rw [Finset.singleton_add_singleton, Finset.insert_eq, Finset.mul_union,
    Finset.singleton_mul_singleton, Finset.singleton_mul_singleton, ← Finset.insert_eq]
  norm_num

end MathsFactory.Mo507196
