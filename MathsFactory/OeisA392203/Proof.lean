import Mathlib
import MathsFactory.OeisA392203.Statement
import MathsFactory.OeisA392203.ClaudeMod8

/-!
# OEIS A392203: proof of the mod-8 conjecture

`a(2n) ≡ 1` and `a(2n+1) ≡ 3 (mod 8)` for `n ≥ 1`. See `ClaudeLemmas.lean` (uniqueness and
existence of the solution of the functional equation over any commutative ring) and
`ClaudeMod8.lean` (the explicit solution over `ZMod 8`).
-/

namespace MathsFactory.OeisA392203

theorem proof : Claim := Claude.claim

end MathsFactory.OeisA392203
