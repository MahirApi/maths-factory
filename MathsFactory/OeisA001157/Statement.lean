import Mathlib

/-!
Adapted from formal-conjectures FormalConjectures/OEIS/1157.lean (Apache-2.0).

Source: OEIS A001157, https://oeis.org/A001157, comment by Zhi-Wei Sun (Oct 15 2015):
"Conjecture: For each k = 2,3,..., all the rational numbers
sigma_k(n)/n^k = Sum_{d|n} 1/d^k (n = 1,2,3,...) have pairwise distinct fractional parts."
-/

namespace MathsFactory.OeisA001157

open Nat Finset ArithmeticFunction

/-- `a n` is the sum of squares of divisors of `n` (the sequence A001157 itself). -/
def a (n : ℕ) : ℕ :=
  n.divisors.sum fun d => d ^ 2

example : a 1 = 1 := by rfl
example : a 2 = 5 := by rfl
example : a 4 = 21 := by rfl

/--
Conjecture: For each k = 2,3,..., all the rational numbers
$\frac{\sigma_k(n)}{n^k} = \sum_{d|n} \frac{1}{d^k}$ (n = 1,2,3,...) have pairwise distinct
fractional parts. - Zhi-Wei Sun, Oct 15 2015
-/
def Claim : Prop :=
  ∀ k : ℕ, 2 ≤ k →
    ∀ n₁ n₂ : ℕ, 0 < n₁ → 0 < n₂ → n₁ ≠ n₂ →
      Int.fract (↑((sigma k) n₁) / (↑n₁ ^ k : ℚ)) ≠
        Int.fract (↑((sigma k) n₂) / (↑n₂ ^ k : ℚ))

end MathsFactory.OeisA001157
