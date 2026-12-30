import Mathlib
import MathsFactory.OeisA331206.Statement

/-!
# Disproof of the literal A331206 comment

`3` is a term of A331206, because `A053985(3) = 1 - 2 = -1` divides `3`. But the ratio in the
comment, `A053985(3) / 3 = -1/3`, is not `1`, `-1`, `3` or `-3`. So the comment, read
literally, is false. (The reciprocal `3 / A053985(3) = -3` is in the list: the true,
intended reading is proved in `ClaudeReciprocal.lean`.)
-/

namespace MathsFactory.OeisA331206

theorem A053985_three : A053985 3 = -1 := by norm_num [A053985, Nat.ofDigits]

theorem three_mem : 3 ∈ A331206 := ⟨by norm_num, by rw [A053985_three]; norm_num⟩

theorem proof : ¬ Claim := by
  intro h
  have h3 := h 3 three_mem
  rw [A053985_three] at h3
  norm_num at h3

end MathsFactory.OeisA331206
