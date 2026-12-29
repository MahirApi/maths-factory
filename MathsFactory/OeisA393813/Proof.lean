import Mathlib
import MathsFactory.OeisA393813.Statement

/-!
# Proof of the A393813 formula

Idea: let A = F(k) with k odd be the largest odd-index Fibonacci number <= n. Among
1 <= u <= n, `{phi u}` is smallest exactly at u = A (one-sided best approximation; proved
with the unimodular basis (F k, F (k+1)), (F (k+1), F (k+2)) via Cassini). Then
a(n) = n - A, because {phi n} - {phi j} = {phi (n - j)} whenever {phi j} < {phi n}.
-/

namespace MathsFactory.OeisA393813

open Real

theorem cassini (n : ℕ) :
    (Nat.fib n : ℤ) * Nat.fib (n + 2) - (Nat.fib (n + 1) : ℤ) ^ 2 = (-1) ^ (n + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h1 : (Nat.fib (n + 2) : ℤ) = Nat.fib n + Nat.fib (n + 1) := by
      rw [Nat.fib_add_two]; push_cast; ring
    have h2 : (Nat.fib (n + 1 + 2) : ℤ) = Nat.fib (n + 1) + Nat.fib (n + 2) := by
      rw [Nat.fib_add_two]; push_cast; ring
    have h3 : Nat.fib (n + 1 + 1) = Nat.fib (n + 2) := rfl
    rw [h2, h3, h1, pow_succ]
    rw [h1] at ih
    linear_combination (-1 : ℤ) * ih

theorem core (k u : ℕ) (p : ℤ) (hk : Odd k) (hu1 : 1 ≤ u) (huC : u < Nat.fib (k + 2))
    (hx : 0 ≤ goldenRatio * u - p) :
    -goldenConj ^ k ≤ goldenRatio * u - p ∧
    (u ≠ Nat.fib k → -goldenConj ^ k < goldenRatio * u - p) := by
  have hC : Nat.fib (k + 2) = Nat.fib k + Nat.fib (k + 1) := Nat.fib_add_two
  have hcas : (Nat.fib k : ℤ) * Nat.fib (k + 2) - (Nat.fib (k + 1) : ℤ) ^ 2 = 1 := by
    rw [cassini k]
    obtain ⟨r, hr⟩ := hk
    exact Even.neg_one_pow ⟨r + 1, by omega⟩
  have ht : 0 < -goldenConj ^ k := by
    have := hk.pow_neg goldenConj_neg
    linarith
  have ht' : 0 < goldenConj ^ (k + 1) := by
    obtain ⟨r, hr⟩ := hk
    exact Even.pow_pos ⟨r + 1, by omega⟩ goldenConj_ne_zero
  have hA : goldenRatio * Nat.fib k - Nat.fib (k + 1) = -goldenConj ^ k := by
    have := fib_succ_sub_goldenRatio_mul_fib k
    linarith
  have hB : goldenRatio * Nat.fib (k + 1) - Nat.fib (k + 2) = -goldenConj ^ (k + 1) := by
    have := fib_succ_sub_goldenRatio_mul_fib (k + 1)
    rw [show k + 1 + 1 = k + 2 by ring] at this
    linarith
  obtain ⟨a, ha⟩ : ∃ a : ℤ, a = u * Nat.fib (k + 2) - p * Nat.fib (k + 1) := ⟨_, rfl⟩
  obtain ⟨b, hb⟩ : ∃ b : ℤ, b = p * Nat.fib k - u * Nat.fib (k + 1) := ⟨_, rfl⟩
  have hua : (u : ℤ) = a * Nat.fib k + b * Nat.fib (k + 1) := by
    linear_combination (-(u : ℤ)) * hcas - (Nat.fib k : ℤ) * ha - (Nat.fib (k + 1) : ℤ) * hb
  have hpa : p = a * Nat.fib (k + 1) + b * Nat.fib (k + 2) := by
    linear_combination (-p) * hcas - (Nat.fib (k + 1) : ℤ) * ha - (Nat.fib (k + 2) : ℤ) * hb
  have hua' : (u : ℝ) = a * Nat.fib k + b * Nat.fib (k + 1) := by exact_mod_cast hua
  have hpa' : (p : ℝ) = a * Nat.fib (k + 1) + b * Nat.fib (k + 2) := by exact_mod_cast hpa
  have hxe : goldenRatio * u - p = a * (-goldenConj ^ k) - b * goldenConj ^ (k + 1) := by
    linear_combination goldenRatio * hua' - hpa' + (a : ℝ) * hA + (b : ℝ) * hB
  have hu1Z : (1 : ℤ) ≤ u := by exact_mod_cast hu1
  have huCZ : (u : ℤ) < Nat.fib k + Nat.fib (k + 1) := by
    rw [hC] at huC; exact_mod_cast huC
  have hA0 : (0 : ℤ) ≤ Nat.fib k := by positivity
  have hB0 : (0 : ℤ) ≤ Nat.fib (k + 1) := by positivity
  rw [hxe] at hx ⊢
  rcases le_or_gt a 0 with ha0 | ha0
  · rcases le_or_gt b 0 with hb0 | hb0
    · exfalso; nlinarith
    · exfalso
      have ha0' : (a : ℝ) ≤ 0 := by exact_mod_cast ha0
      have hb1 : (1 : ℤ) ≤ b := by omega
      have hb0' : (1 : ℝ) ≤ b := by exact_mod_cast hb1
      nlinarith
  · have ha1 : (1 : ℤ) ≤ a := by omega
    have ha1' : (1 : ℝ) ≤ a := by exact_mod_cast ha1
    rcases le_or_gt b 0 with hb0 | hb0
    · have hb0' : (b : ℝ) ≤ 0 := by exact_mod_cast hb0
      constructor
      · nlinarith
      · intro hne
        have hcase : 2 ≤ a ∨ b ≤ -1 := by
          by_contra hcon
          push_neg at hcon
          have e1 : a = 1 := by omega
          have e2 : b = 0 := by omega
          apply hne
          have : (u : ℤ) = Nat.fib k := by rw [hua, e1, e2]; ring
          exact_mod_cast this
        rcases hcase with h | h
        · have h' : (2 : ℝ) ≤ a := by exact_mod_cast h
          nlinarith
        · have h' : (b : ℝ) ≤ -1 := by exact_mod_cast h
          nlinarith
    · exfalso
      have hb1 : (1 : ℤ) ≤ b := by omega
      nlinarith

theorem fracPhi_eq (u : ℕ) : fracPhi u = goldenRatio * u - ⌊goldenRatio * (u : ℝ)⌋ := rfl

theorem fracPhi_lt_one (u : ℕ) : fracPhi u < 1 := Int.fract_lt_one _

theorem fracPhi_nonneg (u : ℕ) : 0 ≤ fracPhi u := Int.fract_nonneg _

theorem fracPhi_add (i j : ℕ) :
    fracPhi (i + j) = fracPhi i + fracPhi j ∨ fracPhi (i + j) = fracPhi i + fracPhi j - 1 := by
  have h : fracPhi (i + j) = Int.fract (goldenRatio * (i : ℝ) + goldenRatio * (j : ℝ)) := by
    unfold fracPhi; congr 1; push_cast; ring
  rw [h]
  obtain ⟨z, hz⟩ := Int.fract_add (goldenRatio * (i : ℝ)) (goldenRatio * (j : ℝ))
  have h1 := Int.fract_nonneg (goldenRatio * (i : ℝ))
  have h2 := Int.fract_lt_one (goldenRatio * (i : ℝ))
  have h3 := Int.fract_nonneg (goldenRatio * (j : ℝ))
  have h4 := Int.fract_lt_one (goldenRatio * (j : ℝ))
  have h5 := Int.fract_nonneg (goldenRatio * (i : ℝ) + goldenRatio * (j : ℝ))
  have h6 := Int.fract_lt_one (goldenRatio * (i : ℝ) + goldenRatio * (j : ℝ))
  have hz0 : (-2 : ℝ) < z := by linarith
  have hz1 : (z : ℝ) < 1 := by linarith
  have hz0' : (-2 : ℤ) < z := by exact_mod_cast hz0
  have hz1' : z < 1 := by exact_mod_cast hz1
  have hz01 : z = 0 ∨ z = -1 := by omega
  unfold fracPhi
  rcases hz01 with rfl | rfl
  · left; push_cast at hz; linarith
  · right; push_cast at hz; linarith

theorem key (k u : ℕ) (hk : Odd k) (hu1 : 1 ≤ u) (huC : u < Nat.fib (k + 2)) :
    0 < fracPhi (Nat.fib k) ∧ fracPhi (Nat.fib k) ≤ fracPhi u ∧
    (u ≠ Nat.fib k → fracPhi (Nat.fib k) < fracPhi u) := by
  have hkpos : 0 < k := by obtain ⟨r, hr⟩ := hk; omega
  have hA1 : 1 ≤ Nat.fib k := Nat.fib_pos.mpr hkpos
  have hAC : Nat.fib k < Nat.fib (k + 2) := by
    rw [Nat.fib_add_two]
    have := Nat.fib_pos.mpr (show 0 < k + 1 by omega)
    omega
  have ht : 0 < -goldenConj ^ k := by
    have := hk.pow_neg goldenConj_neg
    linarith
  have hfA : fracPhi (Nat.fib k) = -goldenConj ^ k := by
    apply le_antisymm
    · rw [fracPhi_eq]
      have hb := fib_succ_sub_goldenRatio_mul_fib k
      have h1 : ((Nat.fib (k + 1) : ℕ) : ℤ) ≤ ⌊goldenRatio * (Nat.fib k : ℝ)⌋ :=
        Int.le_floor.mpr (by push_cast; linarith)
      have h2 : (Nat.fib (k + 1) : ℝ) ≤ (⌊goldenRatio * (Nat.fib k : ℝ)⌋ : ℝ) := by
        exact_mod_cast h1
      linarith
    · rw [fracPhi_eq]
      exact (core k (Nat.fib k) ⌊goldenRatio * (Nat.fib k : ℝ)⌋ hk hA1 hAC
        (Int.fract_nonneg _)).1
  have hc := core k u ⌊goldenRatio * (u : ℝ)⌋ hk hu1 huC (Int.fract_nonneg _)
  rw [hfA, fracPhi_eq]
  exact ⟨ht, hc.1, hc.2⟩

theorem charA (k n : ℕ) (hk : Odd k) (hn1 : 1 ≤ n) (hAn : Nat.fib k ≤ n)
    (hnC : n < Nat.fib (k + 2)) :
    IsA n (n - Nat.fib k) ∧ ∀ j, IsA n j → j = n - Nat.fib k := by
  have hmin : ∀ u, 1 ≤ u → u ≤ n → fracPhi (Nat.fib k) ≤ fracPhi u ∧
      (u ≠ Nat.fib k → fracPhi (Nat.fib k) < fracPhi u) :=
    fun u h1 h2 => (key k u hk h1 (by omega)).2
  have hpos := (key k n hk hn1 hnC).1
  have hA1 : 1 ≤ Nat.fib k := Nat.fib_pos.mpr (by obtain ⟨r, hr⟩ := hk; omega)
  have hsplit : fracPhi n = fracPhi (n - Nat.fib k) + fracPhi (Nat.fib k) := by
    have := fracPhi_add (n - Nat.fib k) (Nat.fib k)
    rw [Nat.sub_add_cancel hAn] at this
    rcases this with h | h
    · exact h
    · exfalso
      have := fracPhi_lt_one (n - Nat.fib k)
      have := (hmin n hn1 le_rfl).1
      linarith
  have hIsA : IsA n (n - Nat.fib k) := by
    refine ⟨by omega, by linarith, ?_⟩
    intro j hj hjn
    have := fracPhi_add j (n - j)
    rw [Nat.add_sub_of_le hj.le] at this
    have hm := (hmin (n - j) (by omega) (by omega)).1
    rcases this with h | h
    · linarith
    · have := fracPhi_lt_one (n - j); linarith
  refine ⟨hIsA, ?_⟩
  rintro j ⟨hj, hjn, hmax⟩
  have hge := hmax (n - Nat.fib k) (by omega) hIsA.2.1
  have := fracPhi_add j (n - j)
  rw [Nat.add_sub_of_le hj.le] at this
  rcases this with h | h
  · by_contra hne
    have := (hmin (n - j) (by omega) (by omega)).2 (by omega)
    linarith
  · have := fracPhi_lt_one (n - j); linarith

theorem fib_lt_fib_add_two (j : ℕ) : Nat.fib j < Nat.fib (j + 2) := by
  rw [Nat.fib_add_two]
  have := Nat.fib_pos.mpr (show 0 < j + 1 by omega)
  omega

theorem bracket (n : ℕ) (hn : 1 ≤ n) :
    ∃ m, Nat.fib (2 * m + 1) ≤ n ∧ n < Nat.fib (2 * m + 1 + 2) := by
  induction n, hn using Nat.le_induction with
  | base => exact ⟨0, by norm_num, by norm_num⟩
  | succ n hn ih =>
    obtain ⟨m, h1, h2⟩ := ih
    by_cases h : n + 1 < Nat.fib (2 * m + 1 + 2)
    · exact ⟨m, by omega, h⟩
    · have e : 2 * (m + 1) + 1 = 2 * m + 1 + 2 := by ring
      have := fib_lt_fib_add_two (2 * m + 1 + 2)
      refine ⟨m + 1, ?_, ?_⟩
      · rw [e]; omega
      · rw [e]; omega

theorem inA_iff (n m : ℕ) (h1 : Nat.fib (2 * m + 1) ≤ n) (h2 : n < Nat.fib (2 * m + 1 + 2)) :
    InA001519 n ↔ n = Nat.fib (2 * m + 1) := by
  constructor
  · rintro ⟨m', rfl⟩
    rcases lt_trichotomy m' m with h | h | h
    · exfalso
      have e1 := fib_lt_fib_add_two (2 * m' + 1)
      have e2 : Nat.fib (2 * m' + 1 + 2) ≤ Nat.fib (2 * m + 1) := Nat.fib_mono (by omega)
      omega
    · rw [h]
    · exfalso
      have e2 : Nat.fib (2 * m + 1 + 2) ≤ Nat.fib (2 * m' + 1) := Nat.fib_mono (by omega)
      omega
  · intro h
    exact ⟨m, h⟩

theorem proof : Claim := by
  refine ⟨?_, ?_, ?_⟩
  · intro n hn
    obtain ⟨m, h1, h2⟩ := bracket n hn
    exact ⟨_, (charA (2 * m + 1) n (odd_two_mul_add_one m) hn h1 h2).1⟩
  · intro n hn k hk
    obtain ⟨m, h1, h2⟩ := bracket n hn
    have := (charA (2 * m + 1) n (odd_two_mul_add_one m) hn h1 h2).2 k hk
    rw [inA_iff n m h1 h2]
    omega
  · intro n hn hnot k k' hk hk'
    obtain ⟨m, h1, h2⟩ := bracket n (by omega)
    have hne : n ≠ Nat.fib (2 * m + 1) := fun h => hnot ((inA_iff n m h1 h2).2 h)
    have e1 := (charA (2 * m + 1) n (odd_two_mul_add_one m) (by omega) h1 h2).2 k hk
    have e2 := (charA (2 * m + 1) (n - 1) (odd_two_mul_add_one m) (by omega) (by omega)
      (by omega)).2 k' hk'
    omega

end MathsFactory.OeisA393813
