import MathsFactory.OeisA384162.Statement

/-!
claude-opus-5-5, 2026-12-24: the printed conjecture fails at n = 2, checked against the
draft statement. a(2) = 6 by `decide`, while 2 * A342168(1) = 2 * U(1, 2) = 2 * 4 = 8.
-/

namespace MathsFactory.OeisA384162

theorem claude_not_claim : ¬ Claim := by
  intro h
  have h2 := h 2 (by norm_num)
  have ha : a 2 = 6 := by decide
  rw [ha] at h2
  simp [A342168, Polynomial.Chebyshev.U_one] at h2
  norm_num at h2

end MathsFactory.OeisA384162
