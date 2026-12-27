import MathsFactory.OeisA399793.Statement
import MathsFactory.OeisA399793.ClaudeDisproof

/-!
OEIS A399793: the printed conjecture ("equality for n >= 13") is false.
The bad set {1, 2, 9, 10, 11, 12, 13} gives a(13) >= 7, while the formula gives 6.
See `ClaudeDisproof.lean`.
-/

namespace MathsFactory.OeisA399793

theorem proof : ¬ Claim := claude_not_claim

end MathsFactory.OeisA399793
