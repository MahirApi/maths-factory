import Mathlib

/-!
# OEIS A331206: the quotients k / A053985(k)

Source: https://oeis.org/A331206 (Alon Ran, Jan 12 2020).

Name of A331206, quoted: "Numbers k such that A053985(k) divides k." (offset 1)

Name of A053985 (https://oeis.org/A053985), quoted: "Replace 2^i with (-2)^i in binary
expansion of n." So A053985(n) is the binary digit list of `n` read in base -2; the
PARI program of A331206 tests `k % fromdigits(binary(k), -2) == 0`.

Comment of A331206, quoted: "It appears that A053985(a(n)) / a(n) is always either 1, -1, 3
or -3."

The ratio in the comment is written upside down: for `k = 3` we have `A053985(3) = -1`, so
`A053985(3)/3 = -1/3`, while the entry's example "15 is divisible by -5" gives `15 / (-5) = -3`.
The intended statement, formalized here, is that the integer quotient `k / A053985(k)` is
one of `1, -1, 3, -3` for every term `k` of A331206.

Data (first terms): 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 21, 24, 30, 32, 34, 40, ...
-/

namespace MathsFactory.OeisA331206

/-- `A053985 n`: the binary digits of `n` (least significant first, `Nat.digits 2 n`)
read in base `-2`, i.e. each `2^i` in the binary expansion of `n` replaced by `(-2)^i`. -/
def A053985 (n : ℕ) : ℤ := Nat.ofDigits (-2 : ℤ) (Nat.digits 2 n)

/-- A331206: the numbers `k ≥ 1` such that `A053985 k` divides `k`. -/
def A331206 : Set ℕ := {k | 1 ≤ k ∧ A053985 k ∣ (k : ℤ)}

/-- For every term `k` of A331206, the quotient `k / A053985(k)` is `1`, `-1`, `3` or `-3`.
(Integer division here is exact, because `A053985 k` divides `k`.) -/
def Claim : Prop :=
  ∀ k ∈ A331206,
    (k : ℤ) / A053985 k = 1 ∨ (k : ℤ) / A053985 k = -1 ∨
      (k : ℤ) / A053985 k = 3 ∨ (k : ℤ) / A053985 k = -3

/-! ### Sanity checks against the data of A053985 and A331206 -/

/-- A053985(15) = 1 - 2 + 4 - 8 = -5 (the example of A331206). -/
example : A053985 15 = -5 := by norm_num [A053985, Nat.ofDigits]

/-- A053985(9) = 1 - 8 = -7, so 9 is not a term. -/
example : A053985 9 = -7 := by norm_num [A053985, Nat.ofDigits]

/-- A053985(6) = -2 + 4 = 2. -/
example : A053985 6 = 2 := by norm_num [A053985, Nat.ofDigits]

/-- 15 is a term (15 / (-5) = -3). -/
example : 15 ∈ A331206 := ⟨by norm_num, by norm_num [A053985, Nat.ofDigits]⟩

/-- 7 is not a term: A053985(7) = 1 - 2 + 4 = 3 does not divide 7. -/
example : 7 ∉ A331206 := by
  rintro ⟨-, h⟩
  norm_num [A053985, Nat.ofDigits] at h

end MathsFactory.OeisA331206
