import Mathlib

/-!
# Example: the product of two consecutive naturals is even

Template problem showing the Maths Factory file layout. Not a research problem.
-/

namespace MathsFactory.ExampleEvenProduct

/-- The claim to be proved (or disproved). -/
def Claim : Prop := ∀ n : ℕ, Even (n * (n + 1))

end MathsFactory.ExampleEvenProduct