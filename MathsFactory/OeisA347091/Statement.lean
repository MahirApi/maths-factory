import Mathlib

/-!
# OEIS A347091: the zeros of A332844 + (its Dirichlet inverse)

Source: https://oeis.org/A347091 (Antti Karttunen, Aug 2021).

* A347091: "Sum of A332844 and its Dirichlet inverse." Offset 1.
  Formula on the page: "a(n) = A332844(n) + A347090(n)."
  Comment on the page: "Apparently, A030059 gives the positions of all zeros."
* A332844 (https://oeis.org/A332844): "Dirichlet g.f.: zeta(s) * zeta(s-1) * zeta(2*s)."
  The PARI program on A347091: `A332844(n) = sumdiv(n,d, issquare(n/d) * sigma(d))`.
* A347090 (https://oeis.org/A347090): "Dirichlet inverse of A332844." The PARI program computes
  it by the usual recursion `u(1) = 1/v(1)`, `u(n) = -u(1) * Sum_{d|n, d<n} v(n/d) * u(d)`,
  with `v = A332844` (here `v(1) = 1`, so `u(1) = 1`).
* A030059 (https://oeis.org/A030059): "Numbers that are the product of an odd number of
  distinct primes."

The claim: for every `n ≥ 1`, `a(n) = 0` if and only if `n` is in A030059.

The recursion for A347090 is written with a fuel argument (`A347090Aux k n`) so that it is
structural; `A347090Aux k n` equals the recursion's value whenever `k ≥ n` (every proper divisor
`d` of `n` satisfies `d ≤ n - 1`), and `A347090 n := A347090Aux n n`.
-/

namespace MathsFactory.OeisA347091

open ArithmeticFunction

/-- A332844(n) = Sum_{d | n} [n/d is a square] * sigma(d). -/
def A332844 (n : ℕ) : ℤ :=
  ∑ d ∈ n.divisors, if IsSquare (n / d) then (sigma 1 d : ℤ) else 0

/-- The PARI recursion for the Dirichlet inverse of A332844, with fuel `k`:
`u(1) = 1`, `u(n) = -Sum_{d | n, d < n} A332844(n/d) * u(d)`. -/
def A347090Aux : ℕ → ℕ → ℤ
  | 0, _ => 0
  | k + 1, n =>
    if n = 1 then 1
    else -∑ d ∈ n.properDivisors, A332844 (n / d) * A347090Aux k d

/-- A347090: Dirichlet inverse of A332844. -/
def A347090 (n : ℕ) : ℤ := A347090Aux n n

/-- A347091(n) = A332844(n) + A347090(n). -/
def A347091 (n : ℕ) : ℤ := A332844 n + A347090 n

/-- A030059: numbers that are the product of an odd number of distinct primes. -/
def A030059 (n : ℕ) : Prop := Squarefree n ∧ Odd n.primeFactors.card

/-- Karttunen's observation on A347091: the zeros are exactly the terms of A030059. -/
def Claim : Prop := ∀ n : ℕ, 1 ≤ n → (A347091 n = 0 ↔ A030059 n)

/-! Sanity checks against the OEIS data (kernel evaluation; `Nat.sqrt` and `Nat.minSqFac`
are defined by well-founded recursion, so the elaborator's `decide` cannot unfold them). -/

-- A332844: 1, 3, 4, 8, 6, 12, 8, 18, 14, 18, 12, 32
example : (List.range 12).map (fun i => A332844 (i + 1)) =
    [1, 3, 4, 8, 6, 12, 8, 18, 14, 18, 12, 32] := by decide +kernel

-- A347090: 1, -3, -4, 1, -6, 12, -8, 3, 2, 18, -12, -4
example : (List.range 12).map (fun i => A347090 (i + 1)) =
    [1, -3, -4, 1, -6, 12, -8, 3, 2, 18, -12, -4] := by decide +kernel

-- A347091: 2, 0, 0, 9, 0, 24, 0, 21, 16, 36, 0, 28
example : (List.range 12).map (fun i => A347091 (i + 1)) =
    [2, 0, 0, 9, 0, 24, 0, 21, 16, 36, 0, 28] := by decide +kernel

-- A030059 starts 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 30, 31; 1, 4, 6 are not terms.
example : A030059 30 := by unfold A030059; decide +kernel
example : ¬ A030059 6 := by unfold A030059; decide +kernel
example : ¬ A030059 4 := by unfold A030059; decide +kernel
example : ¬ A030059 1 := by unfold A030059; decide +kernel

end MathsFactory.OeisA347091
