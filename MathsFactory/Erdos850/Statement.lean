import Mathlib

/-!
# Erdős Problem 850

Adapted from formal-conjectures FormalConjectures/ErdosProblems/850.lean (Apache-2.0).

*Reference:* [erdosproblems.com/850](https://www.erdosproblems.com/850)

The upstream theorem `erdos_850` is stated as an existential over natural numbers; `Claim` is
exactly that statement. Note `Nat.primeFactors 0 = ∅ = Nat.primeFactors 1` in Mathlib.
-/

namespace MathsFactory.Erdos850

/--
Can there exist two distinct integers $x$ and $y$ such that $x,y$ have the same prime factors,
$x+1,y+1$ have the same prime factors, and $x+2,y+2$ also have the same prime factors?
-/
def Claim : Prop :=
  ∃ x y : ℕ, x ≠ y ∧ x.primeFactors = y.primeFactors
    ∧ (x + 1).primeFactors = (y + 1).primeFactors
    ∧ (x + 2).primeFactors = (y + 2).primeFactors

/-- Sanity check: the pair `(2, 8)` satisfies the first two conditions (but not the third). -/
example : (2 : ℕ).primeFactors = (8 : ℕ).primeFactors ∧
    (2 + 1 : ℕ).primeFactors = (8 + 1 : ℕ).primeFactors ∧
    (2 + 2 : ℕ).primeFactors ≠ (8 + 2 : ℕ).primeFactors := by
  norm_num +contextual [Nat.primeFactors, Nat.primeFactorsList]
  decide

end MathsFactory.Erdos850
