import Mathlib

/-!
# OEIS A392203: residues mod 8

Source: https://oeis.org/A392203 (Paul D. Hanna, Jan 03 2026), offset 2.

Name: "G.f. A(x) satisfies A(x - A(x)) = x^2 + x*A(x)."
Data: 1, 3, 17, 131, 1209, 12603, 143705, ... (a(2), a(3), ...), with
"G.f. A(x) = Sum_{n>=2} a(n)*x^n".

Comment (the conjecture): "It appears that a(2*n) == 1 (mod 8) and a(2*n+1) == 3 (mod 8)
for n >= 1."

Formalization. Since the offset is 2, the g.f. is a power series over `ℤ` whose coefficients of
`x^0` and `x^1` vanish. The composition `A(x - A(x))` is Mathlib's `PowerSeries.subst`:
`A.subst B` is `A(B(x))` (substituting `B`, which has zero constant term, for the variable of
`A`). The claim states that such a g.f. exists, and that every such g.f. has the stated
residues mod 8 (`Int.emod`, so `% 8` lies in `0..7`).
-/

namespace MathsFactory.OeisA392203

open PowerSeries

/-- `A = Sum_{n>=2} a(n) x^n` satisfies `A(x - A(x)) = x^2 + x*A(x)`. -/
def IsGF (A : PowerSeries ℤ) : Prop :=
  coeff 0 A = 0 ∧ coeff 1 A = 0 ∧ A.subst (X - A) = X ^ 2 + X * A

/-- Sanity check of the orientation of `subst`: `(x^2).subst (x - x^2) = (x - x^2)^2`. -/
example : (X ^ 2 : PowerSeries ℤ).subst (X - X ^ 2 : PowerSeries ℤ) = (X - X ^ 2) ^ 2 := by
  have ha : HasSubst (X - X ^ 2 : PowerSeries ℤ) :=
    HasSubst.of_constantCoeff_zero' (by simp)
  rw [subst_pow ha, subst_X ha]

/-- The conjecture of A392203: the g.f. exists, and `a(2n) ≡ 1`, `a(2n+1) ≡ 3 (mod 8)` for
`n ≥ 1`. -/
def Claim : Prop :=
  (∃ A : PowerSeries ℤ, IsGF A) ∧
  ∀ A : PowerSeries ℤ, IsGF A → ∀ n : ℕ, 1 ≤ n →
    coeff (2 * n) A % 8 = 1 ∧ coeff (2 * n + 1) A % 8 = 3

end MathsFactory.OeisA392203
