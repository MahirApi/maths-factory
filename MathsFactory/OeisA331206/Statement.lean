import Mathlib

/-!
# OEIS A331206: the ratios A053985(a(n)) / a(n)

Source: https://oeis.org/A331206 (Alon Ran, Jan 12 2020).

Name of A331206, quoted: "Numbers k such that A053985(k) divides k." (offset 1)

Name of A053985 (https://oeis.org/A053985), quoted: "Replace 2^k with (-2)^k in binary
expansion of n." (offset 0) So A053985(n) is the binary digit list of `n` read in base -2;
the PARI program of A331206 tests `k % fromdigits(binary(k), -2) == 0`.

Comment of A331206, quoted: "It appears that A053985(a(n)) / a(n) is always either 1, -1, 3
or -3."

This file states the comment literally, in the printed order (numerator `A053985(a(n))`,
denominator `a(n)`), as an equation of rational numbers, for every term `a(n)` of A331206.
(An earlier draft used the reciprocal `a(n) / A053985(a(n))`; the review rejected it as
not literal.)

Data (first terms): 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 21, 24, 30, 32, 34, 40, ...
-/

namespace MathsFactory.OeisA331206

/-- `A053985 n`: the binary digits of `n` (least significant first, `Nat.digits 2 n`)
read in base `-2`, i.e. each `2^k` in the binary expansion of `n` replaced by `(-2)^k`. -/
def A053985 (n : ℕ) : ℤ := Nat.ofDigits (-2 : ℤ) (Nat.digits 2 n)

/-- A331206: the numbers `k ≥ 1` such that `A053985 k` divides `k`. -/
def A331206 : Set ℕ := {k | 1 ≤ k ∧ A053985 k ∣ (k : ℤ)}

/-- The comment, literally: for every term `a` of A331206, the rational number
`A053985(a) / a` is `1`, `-1`, `3` or `-3`. -/
def Claim : Prop :=
  ∀ a ∈ A331206,
    ((A053985 a : ℚ) / (a : ℚ)) = 1 ∨ ((A053985 a : ℚ) / (a : ℚ)) = -1 ∨
      ((A053985 a : ℚ) / (a : ℚ)) = 3 ∨ ((A053985 a : ℚ) / (a : ℚ)) = -3

/-! ### Sanity checks against the data of A053985 and A331206 -/

/-- A053985(15) = 1 - 2 + 4 - 8 = -5 (the example of A331206). -/
example : A053985 15 = -5 := by norm_num [A053985, Nat.ofDigits]

/-- A053985(9) = 1 - 8 = -7, so 9 is not a term. -/
example : A053985 9 = -7 := by norm_num [A053985, Nat.ofDigits]

/-- A053985(6) = -2 + 4 = 2. -/
example : A053985 6 = 2 := by norm_num [A053985, Nat.ofDigits]

/-- 15 is a term ("15 is divisible by -5"). -/
example : 15 ∈ A331206 := ⟨by norm_num, by norm_num [A053985, Nat.ofDigits]⟩

/-- 7 is not a term: A053985(7) = 1 - 2 + 4 = 3 does not divide 7. -/
example : 7 ∉ A331206 := by
  rintro ⟨-, h⟩
  norm_num [A053985, Nat.ofDigits] at h

end MathsFactory.OeisA331206
