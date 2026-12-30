import Mathlib

/-! Scratch checks (claude): which tactic evaluates `Nat.ofDigits (-2) (Nat.digits 2 n)`. -/

namespace MathsFactory.OeisA331206.Scratch

def A053985 (n : ℕ) : ℤ := Nat.ofDigits (-2 : ℤ) (Nat.digits 2 n)

example : A053985 15 = -5 := by norm_num [A053985, Nat.ofDigits]

example : A053985 9 = -7 := by simp [A053985, Nat.ofDigits]

end MathsFactory.OeisA331206.Scratch
