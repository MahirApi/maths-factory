import Mathlib
import MathsFactory.Mo507196.Statement

/-!
# MathOverflow 507196, Statement 2 is false

Counterexample (found by simulated annealing, experiments/mo-507196/claude/):
`A = {-1, 1, 2}` and a 24-element set `B` of integers. Then `|(A+B)·A| < |B·A|`
(the margin is `-1`). The cardinalities are computed over `ℤ` by `decide` and moved
to `ℝ` along the injective ring map `ℤ → ℝ`.
-/

namespace MathsFactory.Mo507196

open scoped Pointwise

/-- The set `A` of the counterexample, over `ℤ`. -/
def Az : Finset ℤ := {-1, 1, 2}

/-- The set `B` of the counterexample, over `ℤ`. -/
def Bz : Finset ℤ :=
  {-27, -25, -24, -23, -22, -21, -20, -19, -18, -17, -16, -15, -14, -9, -7, -6, -5, -4,
    1, 3, 4, 5, 11, 13}

theorem key : ((Az + Bz) * Az).card < (Bz * Az).card := by decide +kernel

theorem proof : ¬ Claim := by
  intro h
  have hinj : Function.Injective (Int.castRingHom ℝ) := Int.cast_injective
  have hc := h (Az.image (Int.castRingHom ℝ)) (Bz.image (Int.castRingHom ℝ))
  rw [← Finset.image_add, ← Finset.image_mul, ← Finset.image_mul,
    Finset.card_image_of_injective _ hinj, Finset.card_image_of_injective _ hinj] at hc
  exact absurd hc (not_le.mpr key)

end MathsFactory.Mo507196
