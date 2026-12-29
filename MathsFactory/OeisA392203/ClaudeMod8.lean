import Mathlib
import MathsFactory.OeisA392203.Statement
import MathsFactory.OeisA392203.ClaudeLemmas

/-!
# OEIS A392203: the mod-8 step (claude)

Over `ZMod 8`, the series `Rm = x^2 (1 + 3x) / (1 - x^2) = x^2 + 3x^3 + x^4 + 3x^5 + ...`
solves `A(x - A(x)) = x^2 + x*A(x)`. By uniqueness (`Claude.unique`), the reduction mod 8 of
the integer solution is `Rm`, which gives the residues.
-/

namespace MathsFactory.OeisA392203.Claude

open PowerSeries

/-- `x^2 (1 + 3x) / (1 - x^2)` over `ZMod 8`. -/
noncomputable def Rm : (ZMod 8)⟦X⟧ :=
  mk (fun n => if n < 2 then 0 else if n % 2 = 0 then 1 else 3)

lemma coeff_Rm (n : ℕ) :
    coeff n Rm = (if n < 2 then 0 else if n % 2 = 0 then 1 else 3 : ZMod 8) := by
  unfold Rm
  exact coeff_mk _ _

lemma Rm_eq : Rm = X ^ 2 + X ^ 3 + X ^ 3 + X ^ 3 + X ^ 2 * Rm := by
  ext n
  simp only [map_add, coeff_X_pow, coeff_X_pow_mul', coeff_Rm]
  split_ifs <;> first | (exfalso; omega) | decide | norm_num

lemma X_sq_dvd_Rm : (X : (ZMod 8)⟦X⟧) ^ 2 ∣ Rm :=
  X_pow_dvd_iff.mpr (fun k hk => by rw [coeff_Rm, if_pos hk])

lemma eight_eq_zero : (8 : (ZMod 8)⟦X⟧) = 0 := by
  have e : ((8 : ℕ) : (ZMod 8)⟦X⟧) = C ((8 : ℕ) : ZMod 8) := (map_natCast C 8).symm
  rw [ZMod.natCast_self, map_zero] at e
  exact_mod_cast e

lemma Φ_Rm : Φ Rm = X ^ 2 + X * Rm := by
  have hR : Rm * (1 - X ^ 2) = X ^ 2 + 3 * X ^ 3 := by linear_combination Rm_eq
  have h8 := eight_eq_zero
  have huc : constantCoeff (X - Rm : (ZMod 8)⟦X⟧) = 0 := by
    obtain ⟨c, hc⟩ := X_sq_dvd_Rm
    rw [hc]; simp
  have hus : HasSubst (X - Rm : (ZMod 8)⟦X⟧) := HasSubst.of_constantCoeff_zero' huc
  -- `P = Rm(u)` satisfies `P = u^2 + 3u^3 + u^2 P`.
  have hsub : (X ^ 2 + X ^ 3 + X ^ 3 + X ^ 3 + X ^ 2 * Rm : (ZMod 8)⟦X⟧).subst (X - Rm)
      = (X - Rm) ^ 2 + (X - Rm) ^ 3 + (X - Rm) ^ 3 + (X - Rm) ^ 3
        + (X - Rm) ^ 2 * Rm.subst (X - Rm) := by
    simp only [subst_add hus, subst_mul hus, subst_pow hus, subst_X hus]
  rw [← Rm_eq] at hsub
  have hP : Φ Rm = (X - Rm) ^ 2 + (X - Rm) ^ 3 + (X - Rm) ^ 3 + (X - Rm) ^ 3
      + (X - Rm) ^ 2 * Φ Rm := hsub
  -- `Q = x^2 + x Rm` satisfies `Q (1 - u^2) = u^2 + 3u^3`.
  have hq : (1 - X ^ 2) * (X ^ 2 + X * Rm) = X ^ 2 + X ^ 3 + 2 * X ^ 4 := by
    linear_combination X * hR
  have hu' : (1 - X ^ 2) * (X - Rm) = X - X ^ 2 - 4 * X ^ 3 := by
    linear_combination (-1 : (ZMod 8)⟦X⟧) * hR
  have hD : IsUnit (1 - X ^ 2 : (ZMod 8)⟦X⟧) := isUnit_iff_constantCoeff.mpr (by simp)
  have hQ : (1 - X ^ 2) ^ 3 * ((X ^ 2 + X * Rm) * (1 - (X - Rm) ^ 2))
      = (1 - X ^ 2) ^ 3 * ((X - Rm) ^ 2 + 3 * (X - Rm) ^ 3) := by
    calc (1 - X ^ 2) ^ 3 * ((X ^ 2 + X * Rm) * (1 - (X - Rm) ^ 2))
        = ((1 - X ^ 2) * (X ^ 2 + X * Rm))
          * ((1 - X ^ 2) ^ 2 - ((1 - X ^ 2) * (X - Rm)) ^ 2) := by ring
      _ = (X ^ 2 + X ^ 3 + 2 * X ^ 4) * ((1 - X ^ 2) ^ 2 - (X - X ^ 2 - 4 * X ^ 3) ^ 2) := by
          rw [hq, hu']
      _ = (1 - X ^ 2) * (X - X ^ 2 - 4 * X ^ 3) ^ 2 + 3 * (X - X ^ 2 - 4 * X ^ 3) ^ 3 := by
          linear_combination (2 * X ^ 4 + 2 * X ^ 5 - 11 * X ^ 6 - 12 * X ^ 7 + 19 * X ^ 8
            + 20 * X ^ 9 - 4 * X ^ 10 : (ZMod 8)⟦X⟧) * h8
      _ = (1 - X ^ 2) ^ 3 * ((X - Rm) ^ 2 + 3 * (X - Rm) ^ 3) := by
          rw [← hu']; ring
  have hQ' := (hD.pow 3).mul_left_cancel hQ
  have h1u : IsUnit (1 - (X - Rm) ^ 2 : (ZMod 8)⟦X⟧) :=
    isUnit_iff_constantCoeff.mpr (by rw [map_sub, map_one, map_pow, huc]; simp)
  have hPQ : Φ Rm * (1 - (X - Rm) ^ 2) = (X ^ 2 + X * Rm) * (1 - (X - Rm) ^ 2) := by
    linear_combination hP - hQ'
  exact h1u.mul_right_cancel hPQ

/-- Reduction mod 8 of any solution over `ℤ` is `Rm`. -/
lemma map_eq (A : ℤ⟦X⟧) (hA : IsGF A) : map (Int.castRingHom (ZMod 8)) A = Rm := by
  obtain ⟨h0, h1, h3⟩ := hA
  have hX2A : (X : ℤ⟦X⟧) ^ 2 ∣ A := X_pow_dvd_iff.mpr (by
    intro k hk
    interval_cases k
    · exact h0
    · exact h1)
  have hB : (X : (ZMod 8)⟦X⟧) ^ 2 ∣ map (Int.castRingHom (ZMod 8)) A := X_pow_dvd_iff.mpr (by
    intro k hk
    rw [coeff_map]
    interval_cases k
    · rw [h0, map_zero]
    · rw [h1, map_zero])
  have huc : constantCoeff (X - A : ℤ⟦X⟧) = 0 := by
    obtain ⟨c, hc⟩ := hX2A
    rw [hc]; simp
  have hus : HasSubst (X - A : ℤ⟦X⟧) := HasSubst.of_constantCoeff_zero' huc
  have hm := map_subst hus (h := Int.castRingHom (ZMod 8)) A
  have hΦ : Φ (map (Int.castRingHom (ZMod 8)) A)
      = X ^ 2 + X * map (Int.castRingHom (ZMod 8)) A := by
    calc Φ (map (Int.castRingHom (ZMod 8)) A)
        = (map (Int.castRingHom (ZMod 8)) A).subst
            (map (Int.castRingHom (ZMod 8)) (X - A)) := by
          unfold Φ; rw [map_sub, map_X]
      _ = map (Int.castRingHom (ZMod 8)) (A.subst (X - A) : ℤ⟦X⟧) := hm.symm
      _ = map (Int.castRingHom (ZMod 8)) (X ^ 2 + X * A) := by rw [h3]
      _ = X ^ 2 + X * map (Int.castRingHom (ZMod 8)) A := by
          rw [map_add, map_mul, map_pow, map_X]
  exact unique hB X_sq_dvd_Rm hΦ Φ_Rm

theorem claim : Claim := by
  refine ⟨⟨mk (seq (R := ℤ)), ?_, ?_, ?_⟩, ?_⟩
  · rw [coeff_mk]; exact seq_zero
  · rw [coeff_mk]; exact seq_one
  · exact Φ_mk
  · intro A hA n hn
    have hE := map_eq A hA
    have c1 : ((coeff (2 * n) A : ℤ) : ZMod 8) = 1 := by
      have h := congrArg (coeff (2 * n)) hE
      rw [coeff_map, eq_intCast, coeff_Rm, if_neg (by omega), if_pos (by omega)] at h
      exact h
    have c3 : ((coeff (2 * n + 1) A : ℤ) : ZMod 8) = 3 := by
      have h := congrArg (coeff (2 * n + 1)) hE
      rw [coeff_map, eq_intCast, coeff_Rm, if_neg (by omega), if_neg (by omega)] at h
      exact h
    have d1 : ((coeff (2 * n) A - 1 : ℤ) : ZMod 8) = 0 := by
      push_cast; rw [c1, sub_self]
    have d3 : ((coeff (2 * n + 1) A - 3 : ℤ) : ZMod 8) = 0 := by
      push_cast; rw [c3, sub_self]
    rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at d1 d3
    push_cast at d1 d3
    constructor <;> omega

end MathsFactory.OeisA392203.Claude
