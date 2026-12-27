import Mathlib
import MathsFactory.OeisA372313.Statement

/-!
A generalization of the A372313 conjecture, as Kevin Ryde suggested in the OEIS edit discussion
(revision #23, May 2024, https://oeis.org/history?seq=A372313): "100" is not special.

Let `c = A(n,1) = 2n - 1`. If `4 ∣ M` and `M ∣ 3c + 1`, then every term of row `n` is
`≡ c (mod M)`. The A372313 conjecture is the case `M = 100`, since `c ≡ 33 (mod 100)` gives
`3c + 1 ≡ 100 ≡ 0 (mod 100)`. For every odd `n`, the modulus `M = 3(2n - 1) + 1` works.

The step is the same as in `Proof.lean`: if `x ≡ c (mod M)`, then `x + c ≡ 2c ≡ 2 (mod 4)`
(as `c ≡ 1 (mod 4)`), so `A372289(x + c) = 2(x + c) + 1 ≡ 4c + 1 = c + (3c + 1) ≡ c (mod M)`.
-/

namespace MathsFactory.OeisA372313

/-- A number `≡ 2 (mod 4)` has 2-adic valuation exactly 1. -/
theorem claude_padicValNat_two_of_mod_four {s : ℕ} (hs : s % 4 = 2) : padicValNat 2 s = 1 := by
  obtain ⟨t, rfl⟩ : ∃ t, s = 2 * t := ⟨s / 2, by omega⟩
  have ht0 : t ≠ 0 := by omega
  have ht : ¬ 2 ∣ t := by omega
  rw [Nat.padicValNat_def, multiplicity_base_mul (by norm_num) ht0]
  simp [Nat.multiplicity_eq_zero_iff, ht]

/-- The induction step for a general modulus `M` with `4 ∣ M` and `M ∣ 3c + 1`. -/
theorem claude_step {M c x : ℕ} (hM4 : 4 ∣ M) (hM : M ∣ 3 * c + 1) (hx : x ≡ c [MOD M]) :
    a372289 (x + c) ≡ c [MOD M] := by
  have hx4 : x % 4 = c % 4 := Nat.ModEq.of_dvd hM4 hx
  have h4 : 4 ∣ 3 * c + 1 := dvd_trans hM4 hM
  have hs : (x + c) % 4 = 2 := by omega
  rw [a372289, claude_padicValNat_two_of_mod_four hs]
  have h1 : 2 * (x + c) + 1 ≡ 2 * (c + c) + 1 [MOD M] :=
    ((hx.add_right c).mul_left 2).add_right 1
  have h2 : c + (3 * c + 1) ≡ c + 0 [MOD M] :=
    (Nat.modEq_zero_iff_dvd.2 hM).add_left c
  have h3 : 2 * (c + c) + 1 = c + (3 * c + 1) := by ring
  have h5 : (x + c) * 2 ^ 1 + (4 ^ 1 - 1) / 3 = 2 * (x + c) + 1 := by norm_num; ring
  rw [h5]
  rw [h3] at h1
  simpa using h1.trans h2

/-- Ryde's generalization: if `4 ∣ M` and `M ∣ 3(2n - 1) + 1`, every term of row `n` is
`≡ 2n - 1 (mod M)`. -/
theorem claude_row_mod_general (n M : ℕ) (hM4 : 4 ∣ M) (hM : M ∣ 3 * (2 * n - 1) + 1) :
    ∀ k : ℕ, 1 ≤ k → A n k ≡ 2 * n - 1 [MOD M] := by
  intro k hk
  induction k with
  | zero => omega
  | succ k ih =>
    rcases k with _ | k
    · exact Nat.ModEq.refl _
    · exact claude_step hM4 hM (ih (by omega))

/-- For odd `n`, every term of row `n` is `≡ 2n - 1 (mod 3(2n - 1) + 1)`. -/
theorem claude_odd_row (n : ℕ) (hn : n % 2 = 1) :
    ∀ k : ℕ, 1 ≤ k → A n k ≡ 2 * n - 1 [MOD 3 * (2 * n - 1) + 1] :=
  claude_row_mod_general n _ (by omega) dvd_rfl

/-- The A372313 conjecture again, now as the case `M = 100` of the generalization. -/
theorem claude_claim_via_general : Claim := by
  intro n _ h1 k hk
  have h1' : (2 * n - 1) % 100 = 33 := h1
  have hrow := claude_row_mod_general n 100 (by norm_num) (by omega) k hk
  exact hrow.trans h1

end MathsFactory.OeisA372313
