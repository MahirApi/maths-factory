import Mathlib

/-!
# OEIS A347095: zeros of Pillai's function plus its Dirichlet inverse

Source: https://oeis.org/A347095 (Antti Karttunen, Aug 18 2021), offset 1.

Name: "Sum of Pillai's arithmetical function (A018804) and its Dirichlet inverse."
Formula on the page: "a(n) = A018804(n) + A101035(n)."
Comment on the page: "Apparently, A030059 gives the positions of all zeros."

* A018804 (https://oeis.org/A018804): "Pillai's arithmetical function: Sum_{k=1..n} gcd(k, n)."
* A101035 (https://oeis.org/A101035): the Dirichlet inverse of A018804; the page's PARI
  `DirInverseCorrect` computes u(1) = 1/v(1), u(n) = -u(1) * Sum_{d|n, d<n} v(n/d) u(d),
  which is exactly Mathlib's `ArithmeticFunction.dirichletInverseFun` recursion.
* A030059 (https://oeis.org/A030059): "Numbers that are the product of an odd number of
  distinct primes."

The claim: for every n ≥ 1, A018804(n) + A101035(n) = 0 if and only if n is a product of an
odd number of distinct primes.
-/

namespace MathsFactory.OeisA347095

open ArithmeticFunction

/-- A018804, Pillai's arithmetical function: `P n = ∑_{k=1}^{n} gcd(k, n)`, as an arithmetic
function over `ℤ` (the empty sum gives `P 0 = 0`). -/
def pillai : ArithmeticFunction ℤ :=
  ⟨fun n => ∑ k ∈ Finset.Icc 1 n, ((Nat.gcd k n : ℕ) : ℤ), by simp⟩

theorem pillai_apply (n : ℕ) :
    pillai n = ∑ k ∈ Finset.Icc 1 n, ((Nat.gcd k n : ℕ) : ℤ) := rfl

theorem pillai_one : pillai 1 = 1 := by
  simp [pillai_apply]

/-- `P 1 = 1` is invertible (needed to form the Dirichlet inverse). -/
def pillaiOneInvertible : Invertible (pillai 1) := by
  rw [pillai_one]
  exact invertibleOne

/-- A101035: the Dirichlet inverse of Pillai's function. -/
def pillaiInv : ArithmeticFunction ℤ :=
  dirichletInverse pillai pillaiOneInvertible

/-- A030059: `n` is the product of an odd number of distinct primes. -/
def InA030059 (n : ℕ) : Prop :=
  ∃ s : Finset ℕ, (∀ p ∈ s, p.Prime) ∧ Odd s.card ∧ n = ∏ p ∈ s, p

/-- The zeros of A347095 = A018804 + A101035 (offset 1) are exactly the terms of A030059. -/
def Claim : Prop :=
  ∀ n : ℕ, 1 ≤ n → (pillai n + pillaiInv n = 0 ↔ InA030059 n)

/-! Sanity checks against the source data. -/

-- A018804 begins 1, 3, 5, 8, 9, 15, 13, 20, 21, 27, ...
example : pillai 4 = 8 := by decide
example : pillai 6 = 15 := by decide
example : pillai 9 = 21 := by decide

-- A030059 contains 2, 30 (= 2·3·5) and 1 is not the product of an odd number of primes.
example : InA030059 2 := ⟨{2}, by decide, by decide, by decide⟩
example : InA030059 30 := ⟨{2, 3, 5}, by decide, by decide, by decide⟩

end MathsFactory.OeisA347095
