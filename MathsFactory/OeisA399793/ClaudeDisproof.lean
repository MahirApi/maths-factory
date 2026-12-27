import MathsFactory.OeisA399793.Statement

/-!
claude-opus-5-5, 2026-12-25: the printed conjecture fails at n = 13, checked against the
draft statement. The 7-element set {1, 2, 9, 10, 11, 12, 13} ⊆ {1, ..., 13} is bad (all 128
sign choices give |sum| ≥ 2), so a(13) ≥ 7, while bound 13 = floor(13/2) = 6.
-/

namespace MathsFactory.OeisA399793

/-- The witness set. -/
def W : Finset ℕ := {1, 2, 9, 10, 11, 12, 13}

theorem W_sum (f : ℕ → ℤ) :
    ∑ x ∈ W, (x : ℤ) * f x =
      f 1 + 2 * f 2 + 9 * f 9 + 10 * f 10 + 11 * f 11 + 12 * f 12 + 13 * f 13 := by
  simp [W, Finset.sum_insert]
  ring

theorem W_bad : ¬ Good W := by
  rintro ⟨f, hf, hs⟩
  rw [W_sum] at hs
  rcases hf 1 (by decide) with h1 | h1 <;>
  rcases hf 2 (by decide) with h2 | h2 <;>
  rcases hf 9 (by decide) with h9 | h9 <;>
  rcases hf 10 (by decide) with h10 | h10 <;>
  rcases hf 11 (by decide) with h11 | h11 <;>
  rcases hf 12 (by decide) with h12 | h12 <;>
  rcases hf 13 (by decide) with h13 | h13 <;>
  · rw [h1, h2, h9, h10, h11, h12, h13] at hs
    norm_num [abs_le] at hs

theorem seven_le_a13 : 7 ≤ a 13 := by
  apply le_csSup
  · refine ⟨13, ?_⟩
    rintro k ⟨S, hS, -, rfl⟩
    calc S.card ≤ (Finset.Icc 1 13).card := Finset.card_le_card hS
      _ = 13 := by simp
  · exact ⟨W, by decide, W_bad, by decide⟩

theorem claude_not_claim : ¬ Claim := by
  intro h
  have h13 := h 13 (by norm_num)
  have hb : bound 13 = 6 := by decide
  have := seven_le_a13
  omega

end MathsFactory.OeisA399793
