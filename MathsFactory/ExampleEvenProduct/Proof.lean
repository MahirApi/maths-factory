import MathsFactory.ExampleEvenProduct.Statement

/-!
# Proof for the example problem

`proof : Claim` (or `proof : ¬ Claim` for a disproof). Checked by `python tools/check.py`.
-/

namespace MathsFactory.ExampleEvenProduct

theorem proof : Claim := fun n => Nat.even_mul_succ_self n

end MathsFactory.ExampleEvenProduct