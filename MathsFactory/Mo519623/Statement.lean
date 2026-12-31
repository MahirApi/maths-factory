import Mathlib

/-!
# MathOverflow 519623: positive integer solutions to a^(a+b) + b^(b+c) = c^(c+a)

Source: John1113312, "Positive integer solutions to a^(a+b)+b^(b+c)=c^(c+a)", MathOverflow
question 519623 (December 2026),
https://mathoverflow.net/questions/519623/positive-integer-solutions-to-aab-bbc-cca

Quoted question: "Does this equation have any positive integer solutions (a, b, c) in general,
or are there known obstructions/methods that resolve other natural slices (such as c = 1 or the
case where c is maximal)?"

Formalisation. We take only the first part: does the equation
`a ^ (a + b) + b ^ (b + c) = c ^ (c + a)` have a solution in positive integers `a, b, c`?
`Claim` is the existence statement; a proof of `¬ Claim` says there is no solution.
All arithmetic is in `ℕ` (only addition and powers, so no truncation issues).
-/

namespace MathsFactory.Mo519623

/-- The claim: there are positive integers `a, b, c` with `a^(a+b) + b^(b+c) = c^(c+a)`. -/
def Claim : Prop :=
  ∃ a b c : ℕ, 0 < a ∧ 0 < b ∧ 0 < c ∧ a ^ (a + b) + b ^ (b + c) = c ^ (c + a)

/-- Sanity check: `(a, b, c) = (1, 1, 2)` gives `1 + 1 = 2 ^ 3`, which fails. -/
example : (1 : ℕ) ^ (1 + 1) + 1 ^ (1 + 2) ≠ 2 ^ (2 + 1) := by decide

/-- Sanity check: `(a, b, c) = (2, 1, 3)` gives `2^3 + 1^4 = 9 ≠ 3^5 = 243`. -/
example : (2 : ℕ) ^ (2 + 1) + 1 ^ (1 + 3) = 9 ∧ (3 : ℕ) ^ (3 + 2) = 243 := by decide

end MathsFactory.Mo519623
