import Mathlib
import MathsFactory.Mo510810.Statement

/-!
# MathOverflow 510810: the claim for small `m` (claude helper)

A partial result: the draft `Claim` holds for every `m` with `1 ≤ m ≤ 12`.

`walk m n x` follows the `T m`-orbit of `x` for `n` steps, checking that it avoids `(0,0,0)`
before step `n` and lands on `(0,0,0)` at step `n`. `period_of_walk` turns a successful walk of
length `m^3 - 1` from `T m (0,0,0)` into `minimalPeriod (T m) (0,0,0) = m^3`. The walks for
the individual `m` are evaluated by the kernel (`decide +kernel`).
-/

namespace MathsFactory.Mo510810.ClaudeSmall

open MathsFactory.Mo510810

/-- Follow the orbit of `x` for `n` steps: `true` iff `(0,0,0)` is first reached at step `n`. -/
def walk (m : ℕ) : ℕ → ℕ × ℕ × ℕ → Bool
  | 0, x => decide (x = (0, 0, 0))
  | n + 1, x => !decide (x = (0, 0, 0)) && walk m n (T m x)

theorem walk_spec (m : ℕ) : ∀ (n : ℕ) (x : ℕ × ℕ × ℕ), walk m n x = true →
    (T m)^[n] x = (0, 0, 0) ∧ ∀ k < n, (T m)^[k] x ≠ (0, 0, 0)
  | 0, x, h => by
      simp only [walk, decide_eq_true_eq] at h
      exact ⟨h, fun k hk => absurd hk (Nat.not_lt_zero _)⟩
  | n + 1, x, h => by
      simp only [walk, Bool.and_eq_true, Bool.not_eq_true', decide_eq_false_iff_not] at h
      obtain ⟨hx, hw⟩ := h
      obtain ⟨h1, h2⟩ := walk_spec m n (T m x) hw
      refine ⟨by rw [Function.iterate_succ_apply]; exact h1, ?_⟩
      intro k hk
      cases k with
      | zero => simpa using hx
      | succ k => rw [Function.iterate_succ_apply]; exact h2 k (by omega)

theorem period_of_walk (m : ℕ) (hm : 1 ≤ m)
    (h : walk m (m ^ 3 - 1) (T m (0, 0, 0)) = true) :
    Function.minimalPeriod (T m) (0, 0, 0) = m ^ 3 := by
  obtain ⟨h1, h2⟩ := walk_spec m _ _ h
  have hpos : 0 < m ^ 3 := by positivity
  have hper : Function.IsPeriodicPt (T m) (m ^ 3) (0, 0, 0) := by
    show (T m)^[m ^ 3] (0, 0, 0) = (0, 0, 0)
    have : m ^ 3 = (m ^ 3 - 1) + 1 := by omega
    rw [this, Function.iterate_succ_apply]
    exact h1
  have hle := Function.IsPeriodicPt.minimalPeriod_le hpos hper
  have hmpos : 0 < Function.minimalPeriod (T m) (0, 0, 0) :=
    Function.minimalPeriod_pos_of_mem_periodicPts ⟨m ^ 3, hpos, hper⟩
  by_contra hne
  have hlt : Function.minimalPeriod (T m) (0, 0, 0) < m ^ 3 := lt_of_le_of_ne hle hne
  have hp := Function.iterate_minimalPeriod (f := T m) (x := ((0, 0, 0) : ℕ × ℕ × ℕ))
  obtain ⟨q, hq⟩ : ∃ q, Function.minimalPeriod (T m) (0, 0, 0) = q + 1 :=
    ⟨Function.minimalPeriod (T m) (0, 0, 0) - 1, by omega⟩
  rw [hq, Function.iterate_succ_apply] at hp
  exact h2 q (by omega) hp

/-- The draft claim holds for `1 ≤ m ≤ 12` (verified by kernel evaluation of the walks). -/
theorem claim_le_twelve (m : ℕ) (h1 : 1 ≤ m) (h2 : m ≤ 12) :
    Function.minimalPeriod (T m) (0, 0, 0) = m ^ 3 := by
  interval_cases m
  all_goals exact period_of_walk _ (by norm_num) (by decide +kernel)

end MathsFactory.Mo510810.ClaudeSmall
