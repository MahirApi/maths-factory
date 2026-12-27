import Mathlib

/-!
Adapted from formal-conjectures FormalConjectures/ErdosProblems/677.lean (Apache-2.0).
The definition comes from FormalConjecturesForMathlib/Algebra/GCDMonoid/Finset.lean
(Copyright 2025 The Formal Conjectures Authors, Apache-2.0).
-/

namespace MathsFactory.Erdos677

open Finset

/-- The least common multiple of ${n+1, \dotsc, n+k}$. -/
def lcmInterval {α : Type*} [CommSemiring α] [NormalizedGCDMonoid α]
    [Preorder α] [LocallyFiniteOrder α] (n k : α) : α := (Finset.Ioc n (n + k)).lcm id

def Claim : Prop :=
    ∀ (m n k : ℕ), k > 0 → m ≥ n + k → lcmInterval m k ≠ lcmInterval n k

end MathsFactory.Erdos677
