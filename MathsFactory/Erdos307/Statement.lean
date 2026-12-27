import Mathlib

/-!
Adapted from formal-conjectures FormalConjectures/ErdosProblems/307.lean (Apache-2.0).
-/

namespace MathsFactory.Erdos307

open scoped Finset

def Claim : Prop := ∃ P Q : Finset ℕ, (∀ p ∈ P, p.Prime) ∧ (∀ q ∈ Q, q.Prime) ∧
    1 = (∑ p ∈ P, (p : ℚ)⁻¹) * (∑ q ∈ Q, (q : ℚ)⁻¹)

end MathsFactory.Erdos307
