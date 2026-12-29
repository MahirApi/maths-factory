import Mathlib
import MathsFactory.OeisA395009.Statement

/-!
# Proof of the A395009 formula

`a(n) = 0` iff `n = F(2m+1)`. Write `d j = phi * F(j) - F(j+1) = -psi^j`. For odd `j`, `d j > 0`
and `d (j+1) < 0`, and Cassini gives `F(j) F(j+2) - F(j+1)^2 = 1`. So every pair `(k, p)` of
integers is `u (F j, F(j+1)) + v (F(j+1), F(j+2))` with integers `u, v`, and
`phi k - p = u d j + v d (j+1)`. For `0 < k < F(j+2)` and `phi k - p >= 0` a case split on the sign
of `v` gives `phi k - p >= d j`, with equality only for `k = F j`.
-/

namespace MathsFactory.OeisA395009

open Real

/-- Cassini's identity, in the form `F n * F (n+2) - F (n+1)^2 = (-1)^(n+1)`. -/
lemma cassini (n : ℕ) :
    (Nat.fib n : ℤ) * Nat.fib (n + 2) - (Nat.fib (n + 1) : ℤ) ^ 2 = (-1) ^ (n + 1) := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    have h3 : (Nat.fib (n + 3) : ℤ) = Nat.fib (n + 1) + Nat.fib (n + 2) := by
      rw [show n + 3 = (n + 1) + 2 by ring, Nat.fib_add_two]; push_cast; ring
    have h2 : (Nat.fib (n + 2) : ℤ) = Nat.fib n + Nat.fib (n + 1) := by
      rw [Nat.fib_add_two]; push_cast; ring
    rw [show n + 1 + 2 = n + 3 by ring, show n + 1 + 1 = n + 2 by ring]
    linear_combination (Nat.fib (n + 1) : ℤ) * h3 - (Nat.fib (n + 2) : ℤ) * h2 - ih

/-- `phi * F j - F (j+1) = -psi^j`. -/
lemma d_eq (j : ℕ) : goldenRatio * Nat.fib j - Nat.fib (j + 1) = -goldenConj ^ j := by
  linarith [fib_succ_sub_goldenRatio_mul_fib j]

lemma d_odd_pos (m : ℕ) : 0 < goldenRatio * Nat.fib (2 * m + 1) - Nat.fib (2 * m + 1 + 1) := by
  rw [d_eq]
  have : goldenConj ^ (2 * m + 1) < 0 := Odd.pow_neg ⟨m, rfl⟩ goldenConj_neg
  linarith

lemma d_even_neg (m : ℕ) :
    goldenRatio * Nat.fib (2 * m + 1 + 1) - Nat.fib (2 * m + 1 + 1 + 1) < 0 := by
  rw [d_eq]
  have : 0 < goldenConj ^ (2 * m + 1 + 1) := Even.pow_pos ⟨m + 1, by ring⟩ goldenConj_ne_zero
  linarith

lemma d_odd_lt_one (m : ℕ) : goldenRatio * Nat.fib (2 * m + 1) - Nat.fib (2 * m + 1 + 1) < 1 := by
  rw [d_eq]
  have habs : |goldenConj| < 1 := by
    rw [abs_lt]; constructor
    · exact neg_one_lt_goldenConj
    · linarith [goldenConj_neg]
  have h1 : |goldenConj| ^ (2 * m + 1) < 1 := pow_lt_one₀ (abs_nonneg _) habs (by omega)
  rw [← abs_pow] at h1
  linarith [neg_abs_le (goldenConj ^ (2 * m + 1))]

/-- The key one-sided best-approximation lemma. -/
lemma key (m : ℕ) (k p : ℤ) (hk0 : 0 < k) (hk1 : k < (Nat.fib (2 * m + 1 + 2) : ℤ))
    (hval : 0 ≤ goldenRatio * k - p) :
    goldenRatio * Nat.fib (2 * m + 1) - Nat.fib (2 * m + 1 + 1) ≤ goldenRatio * k - p ∧
    (k ≠ (Nat.fib (2 * m + 1) : ℤ) →
      goldenRatio * Nat.fib (2 * m + 1) - Nat.fib (2 * m + 1 + 1) < goldenRatio * k - p) := by
  set j := 2 * m + 1 with hj
  set A : ℤ := (Nat.fib j : ℤ) with hA
  set B : ℤ := (Nat.fib (j + 1) : ℤ) with hB
  set C : ℤ := (Nat.fib (j + 2) : ℤ) with hC
  have hA0 : 0 ≤ A := by positivity
  have hB0 : 0 ≤ B := by positivity
  have hABC : C = A + B := by
    rw [hA, hB, hC, Nat.fib_add_two]; push_cast; ring
  have hcass : A * C - B ^ 2 = 1 := by
    rw [hA, hB, hC, cassini j]
    rw [hj, show 2 * m + 1 + 1 = 2 * (m + 1) by ring, pow_mul]; norm_num
  set u : ℤ := C * k - B * p with hu
  set v : ℤ := A * p - B * k with hv
  have hku : u * A + v * B = k := by rw [hu, hv]; linear_combination k * hcass
  have hpu : u * B + v * C = p := by rw [hu, hv]; linear_combination p * hcass
  have d1pos := d_odd_pos m
  have d2neg := d_even_neg m
  rw [← hj] at d1pos d2neg
  set d1 : ℝ := goldenRatio * Nat.fib j - Nat.fib (j + 1) with hd1
  set d2 : ℝ := goldenRatio * Nat.fib (j + 1) - Nat.fib (j + 1 + 1) with hd2
  have hvalue : goldenRatio * k - p = (u : ℝ) * d1 + (v : ℝ) * d2 := by
    have e1 : (k : ℝ) = (u : ℝ) * A + (v : ℝ) * B := by exact_mod_cast hku.symm
    have e2 : (p : ℝ) = (u : ℝ) * B + (v : ℝ) * C := by exact_mod_cast hpu.symm
    rw [e1, e2, hd1, hd2, hA, hB, hC]
    push_cast
    ring
  rw [hvalue] at hval ⊢
  rcases lt_trichotomy v 0 with hv0 | hv0 | hv0
  · -- v < 0: then u ≥ 1
    have hu1 : 1 ≤ u := by
      by_contra hcon
      push_neg at hcon
      nlinarith
    have hu1' : (1 : ℝ) ≤ u := by exact_mod_cast hu1
    have hv1' : (v : ℝ) ≤ -1 := by exact_mod_cast (show v ≤ -1 by omega)
    have : d1 < (u : ℝ) * d1 + (v : ℝ) * d2 := by nlinarith
    exact ⟨this.le, fun _ => this⟩
  · -- v = 0: k = u A, so u ≥ 1
    rw [hv0] at hku ⊢
    have hu1 : 1 ≤ u := by
      by_contra hcon
      push_neg at hcon
      nlinarith
    have hu1' : (1 : ℝ) ≤ u := by exact_mod_cast hu1
    refine ⟨by push_cast; nlinarith, fun hne => ?_⟩
    have hu2 : 2 ≤ u := by
      rcases eq_or_lt_of_le hu1 with h | h
      · exfalso; apply hne; rw [← hku, ← h]; ring
      · omega
    have hu2' : (2 : ℝ) ≤ u := by exact_mod_cast hu2
    push_cast
    nlinarith
  · -- v > 0: then u ≤ 0 and the value is negative
    have hu0 : u ≤ 0 := by
      by_contra hcon
      push_neg at hcon
      nlinarith
    have hu0' : (u : ℝ) ≤ 0 := by exact_mod_cast hu0
    have hv1' : (1 : ℝ) ≤ v := by exact_mod_cast (show 1 ≤ v by omega)
    exfalso
    nlinarith

lemma fracPhi_eq (k : ℕ) : fracPhi k = goldenRatio * k - ⌊goldenRatio * (k : ℝ)⌋ := by
  unfold fracPhi; rfl

lemma fracPhi_fib_odd (m : ℕ) :
    fracPhi (Nat.fib (2 * m + 1)) = goldenRatio * Nat.fib (2 * m + 1) - Nat.fib (2 * m + 1 + 1) := by
  unfold fracPhi
  rw [Int.fract_eq_iff]
  refine ⟨(d_odd_pos m).le, d_odd_lt_one m, Nat.fib (2 * m + 1 + 1), ?_⟩
  push_cast
  ring

/-- For `0 < k < F(2m+3)`, `{phi k} ≥ {phi F(2m+1)}`, strictly unless `k = F(2m+1)`. -/
lemma frac_bound (m k : ℕ) (hk0 : 0 < k) (hk1 : k < Nat.fib (2 * m + 1 + 2)) :
    fracPhi (Nat.fib (2 * m + 1)) ≤ fracPhi k ∧
    (k ≠ Nat.fib (2 * m + 1) → fracPhi (Nat.fib (2 * m + 1)) < fracPhi k) := by
  have hval : 0 ≤ goldenRatio * ((k : ℤ) : ℝ) - ⌊goldenRatio * (k : ℝ)⌋ := by
    have := Int.fract_nonneg (goldenRatio * (k : ℝ))
    unfold Int.fract at this
    push_cast
    exact this
  have h := key m (k : ℤ) ⌊goldenRatio * (k : ℝ)⌋ (by exact_mod_cast hk0) (by exact_mod_cast hk1) hval
  push_cast at h
  rw [fracPhi_fib_odd, fracPhi_eq]
  refine ⟨h.1, fun hne => h.2 ?_⟩
  exact_mod_cast hne

lemma bracket (n : ℕ) (hn : 1 ≤ n) :
    ∃ m, Nat.fib (2 * m + 1) ≤ n ∧ n < Nat.fib (2 * m + 1 + 2) := by
  induction n, hn using Nat.le_induction with
  | base => exact ⟨0, by decide, by decide⟩
  | succ n hn ih =>
    obtain ⟨m, h1, h2⟩ := ih
    by_cases h : n + 1 < Nat.fib (2 * m + 1 + 2)
    · exact ⟨m, by omega, h⟩
    · refine ⟨m + 1, ?_, ?_⟩
      · rw [show 2 * (m + 1) + 1 = 2 * m + 1 + 2 by ring]; omega
      · have e : Nat.fib (2 * (m + 1) + 1 + 2) = Nat.fib (2 * m + 1 + 2) + Nat.fib (2 * m + 1 + 3) := by
          rw [show 2 * (m + 1) + 1 + 2 = (2 * m + 1 + 2) + 2 by ring, Nat.fib_add_two]
        have hpos : 0 < Nat.fib (2 * m + 1 + 3) := Nat.fib_pos.mpr (by omega)
        omega

theorem proof : Claim := by
  intro n hn
  unfold a
  rw [Nat.findGreatest_eq_zero_iff]
  constructor
  · intro h
    obtain ⟨m, h1, h2⟩ := bracket n hn
    by_contra hne
    have hne' : n ≠ Nat.fib (2 * m + 1) := fun e => hne ⟨m, e⟩
    have hlt : Nat.fib (2 * m + 1) < n := lt_of_le_of_ne h1 (Ne.symm hne')
    have hpos : 0 < Nat.fib (2 * m + 1) := Nat.fib_pos.mpr (by omega)
    have hle : Nat.fib (2 * m + 1) ≤ n - 1 := by omega
    exact h hpos hle ((frac_bound m n (by omega) h2).2 hne')
  · rintro ⟨m, rfl⟩ k hk hk2 hlt
    have hk3 : k < Nat.fib (2 * m + 1 + 2) := by
      have : Nat.fib (2 * m + 1) ≤ Nat.fib (2 * m + 1 + 2) := Nat.fib_mono (by omega)
      omega
    have := (frac_bound m k hk hk3).1
    linarith

end MathsFactory.OeisA395009
