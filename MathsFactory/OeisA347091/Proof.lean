import MathsFactory.OeisA347091.Statement
import MathsFactory.OeisA347091.ClaudeAux

/-!
# OEIS A347091: the zeros are exactly A030059

The proof is in `MathsFactory.OeisA347091.ClaudeAux`: A347090 (the Dirichlet inverse of
A332844) is multiplicative with prime-power values `-(p+1), p-1, p+1, -p, 0, 0, ...`; for
squarefree `n` with `k` prime factors `A347090 n = (-1)^k A332844 n`, and otherwise
`|A347090 n| < A332844 n`.
-/

namespace MathsFactory.OeisA347091

theorem proof : Claim := ClaudeAux.claim_true

end MathsFactory.OeisA347091
