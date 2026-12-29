import Mathlib

/-!
# OEIS A392203: helper lemmas (claude)

Congruence lemmas for power-series substitution, used to show that the functional equation
`A(X - A) = X^2 + X*A` determines `A` coefficient by coefficient.
-/

namespace MathsFactory.OeisA392203.Claude

open PowerSeries

variable {R : Type*} [CommRing R]

/-- `Φ A = A(X - A)`. -/
noncomputable def Φ (A : R⟦X⟧) : R⟦X⟧ := A.subst (X - A)

lemma X_pow_dvd_sub_trunc (m : ℕ) (f : R⟦X⟧) :
    (X : R⟦X⟧) ^ m ∣ f - (trunc m f : R⟦X⟧) := by
  rw [X_pow_dvd_iff]
  intro k hk
  simp [coeff_trunc, hk]

lemma constantCoeff_subst_eq {u : R⟦X⟧} (hu : constantCoeff u = 0) (f : R⟦X⟧) :
    constantCoeff (f.subst u) = constantCoeff f := by
  have := constantCoeff_subst_of_constantCoeff_zero (R := R) (S := R) (a := u) hu f
  simp only [Algebra.algebraMap_self, RingHom.id_apply] at this
  exact this

/-- Substitution respects congruences modulo `X^m`. -/
lemma X_pow_dvd_subst_sub {u v : R⟦X⟧} (hu : constantCoeff u = 0) (hv : constantCoeff v = 0)
    {m : ℕ} (h : (X : R⟦X⟧) ^ m ∣ u - v) (f : R⟦X⟧) :
    (X : R⟦X⟧) ^ m ∣ f.subst u - f.subst v := by
  have hu' : HasSubst u := HasSubst.of_constantCoeff_zero' hu
  have hv' : HasSubst v := HasSubst.of_constantCoeff_zero' hv
  obtain ⟨g, hg⟩ := X_pow_dvd_sub_trunc m f
  have hf : f = (trunc m f : R⟦X⟧) + X ^ m * g := by rw [← hg]; ring
  have hXu : (X : R⟦X⟧) ∣ u := X_dvd_iff.mpr hu
  have hXv : (X : R⟦X⟧) ∣ v := X_dvd_iff.mpr hv
  rw [hf, subst_add hu', subst_add hv', subst_mul hu', subst_mul hv', subst_pow hu',
    subst_pow hv', subst_X hu', subst_X hv', subst_coe hu', subst_coe hv']
  have h1 : u - v ∣ Polynomial.aeval u (trunc m f) - Polynomial.aeval v (trunc m f) := by
    simpa [Polynomial.aeval_def, Polynomial.eval₂_eq_eval_map] using
      Polynomial.sub_dvd_eval_sub u v ((trunc m f).map (algebraMap R R⟦X⟧))
  have h2 : (X : R⟦X⟧) ^ m ∣ u ^ m := pow_dvd_pow_of_dvd hXu m
  have h3 : (X : R⟦X⟧) ^ m ∣ v ^ m := pow_dvd_pow_of_dvd hXv m
  have e : Polynomial.aeval u (trunc m f) + u ^ m * g.subst u
      - (Polynomial.aeval v (trunc m f) + v ^ m * g.subst v)
      = (Polynomial.aeval u (trunc m f) - Polynomial.aeval v (trunc m f))
        + u ^ m * g.subst u - v ^ m * g.subst v := by ring
  rw [e]
  exact dvd_sub (dvd_add (h.trans h1) (dvd_mul_of_dvd_left h2 _)) (dvd_mul_of_dvd_left h3 _)

/-- The key lemma: if `A ≡ B (mod X^n)` (both divisible by `X^2`, `n ≥ 1`), then
`Φ A - Φ B ≡ A - B (mod X^(n+1))`. -/
lemma key {A B : R⟦X⟧} (hA : (X : R⟦X⟧) ^ 2 ∣ A) (hB : (X : R⟦X⟧) ^ 2 ∣ B) {n : ℕ}
    (h : (X : R⟦X⟧) ^ n ∣ A - B) :
    (X : R⟦X⟧) ^ (n + 1) ∣ Φ A - Φ B - (A - B) := by
  obtain ⟨E, hE⟩ := h
  obtain ⟨A', hA'⟩ := hA
  obtain ⟨C, hC⟩ := hB
  have hAeq : A = X ^ 2 * C + X ^ n * E := by rw [← hC, ← hE]; ring
  have huc : constantCoeff (X - A : R⟦X⟧) = 0 := by rw [hA']; simp
  have hvc : constantCoeff (X - B : R⟦X⟧) = 0 := by rw [hC]; simp
  have hu : HasSubst (X - A : R⟦X⟧) := HasSubst.of_constantCoeff_zero' huc
  have hv : HasSubst (X - B : R⟦X⟧) := HasSubst.of_constantCoeff_zero' hvc
  have hsub : ∀ (u : R⟦X⟧), HasSubst u →
      (X ^ 2 * C + X ^ n * E).subst u = u ^ 2 * C.subst u + u ^ n * E.subst u := by
    intro u hu
    rw [subst_add hu, subst_mul hu, subst_mul hu, subst_pow hu, subst_pow hu, subst_X hu]
  have hΦA : Φ A = (X - A) ^ 2 * C.subst (X - A) + (X - A) ^ n * E.subst (X - A) := by
    have := hsub (X - A) hu
    rw [← hAeq] at this
    exact this
  have hΦB : Φ B = (X - B) ^ 2 * C.subst (X - B) := by
    have : (X ^ 2 * C).subst (X - B) = (X - B) ^ 2 * C.subst (X - B) := by
      rw [subst_mul hv, subst_pow hv, subst_X hv]
    rw [← hC] at this
    exact this
  rw [hΦA, hΦB, hE]
  have hw : X - A = X * (1 - X * A') := by rw [hA']; ring
  have huv : (X : R⟦X⟧) ^ n ∣ (X - A) - (X - B) :=
    ⟨-E, by linear_combination (-1 : R⟦X⟧) * hE⟩
  have hG := X_pow_dvd_subst_sub huc hvc huv C
  have hX1 : (X : R⟦X⟧) ∣ (1 - X * A') ^ n * E.subst (X - A) - E :=
    X_dvd_iff.mpr (by simp [constantCoeff_subst_eq huc])
  have hXs : (X : R⟦X⟧) ∣ (X - A) + (X - B) :=
    X_dvd_iff.mpr (by rw [map_add, huc, hvc, add_zero])
  have e : (X - A) ^ 2 * C.subst (X - A) + (X - A) ^ n * E.subst (X - A)
      - (X - B) ^ 2 * C.subst (X - B) - X ^ n * E
      = X ^ n * ((1 - X * A') ^ n * E.subst (X - A) - E)
        + ((X - A) - (X - B)) * ((X - A) + (X - B)) * C.subst (X - A)
        + (X - B) ^ 2 * (C.subst (X - A) - C.subst (X - B)) := by
    have : (X - A) ^ n = X ^ n * (1 - X * A') ^ n := by rw [hw, mul_pow]
    rw [this]; ring
  rw [e]
  refine dvd_add (dvd_add ?_ ?_) ?_
  · rw [pow_succ]; exact mul_dvd_mul_left _ hX1
  · rw [pow_succ]; exact dvd_mul_of_dvd_left (mul_dvd_mul huv hXs) _
  · have h2 : (X : R⟦X⟧) ^ 2 ∣ (X - B) ^ 2 := pow_dvd_pow_of_dvd (X_dvd_iff.mpr hvc) 2
    have h3 := mul_dvd_mul h2 hG
    rw [← pow_add] at h3
    exact (pow_dvd_pow X (by omega : n + 1 ≤ 2 + n)).trans h3

lemma X_sq_dvd_Φ {A : R⟦X⟧} (hA : (X : R⟦X⟧) ^ 2 ∣ A) : (X : R⟦X⟧) ^ 2 ∣ Φ A := by
  obtain ⟨A', hA'⟩ := hA
  have huc : constantCoeff (X - A : R⟦X⟧) = 0 := by rw [hA']; simp
  have hu : HasSubst (X - A : R⟦X⟧) := HasSubst.of_constantCoeff_zero' huc
  have e : Φ A = (X - A) ^ 2 * A'.subst (X - A) := by
    have h : (X ^ 2 * A').subst (X - A) = (X - A) ^ 2 * A'.subst (X - A) := by
      rw [subst_mul hu, subst_pow hu, subst_X hu]
    rw [← hA'] at h
    exact h
  rw [e]
  exact dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd (X_dvd_iff.mpr huc) 2) _

/-- Uniqueness: the functional equation has at most one solution divisible by `X^2`. -/
lemma unique {A B : R⟦X⟧} (hA : (X : R⟦X⟧) ^ 2 ∣ A) (hB : (X : R⟦X⟧) ^ 2 ∣ B)
    (hΦA : Φ A = X ^ 2 + X * A) (hΦB : Φ B = X ^ 2 + X * B) : A = B := by
  have hall : ∀ n, (X : R⟦X⟧) ^ n ∣ A - B := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have h1 := key hA hB ih
      have h2 : (X : R⟦X⟧) ^ (n + 1) ∣ Φ A - Φ B := by
        rw [hΦA, hΦB, show (X : R⟦X⟧) ^ 2 + X * A - (X ^ 2 + X * B) = X * (A - B) by ring,
          pow_succ']
        exact mul_dvd_mul_left _ ih
      have h3 := dvd_sub h2 h1
      rwa [sub_sub_cancel] at h3
  rw [← sub_eq_zero]
  ext k
  rw [map_zero]
  exact X_pow_dvd_iff.mp (hall (k + 1)) k (Nat.lt_succ_self k)

/-- The coefficients of the solution, by strong recursion. -/
noncomputable def seq (n : ℕ) : R :=
  if h : n < 2 then 0 else
    (if n = 2 then 1 else 0) + seq (n - 1)
      - coeff n (Φ (∑ i : Fin n, monomial (i : ℕ) (seq (i : ℕ))))
termination_by n
decreasing_by
  all_goals first | omega | exact i.isLt | (simp_wf; omega)

/-- Partial sums. -/
noncomputable def T (n : ℕ) : R⟦X⟧ := ∑ i ∈ Finset.range n, monomial i (seq (R := R) i)

lemma T_eq (n : ℕ) :
    (∑ i : Fin n, monomial (i : ℕ) (seq (R := R) (i : ℕ))) = T (R := R) n :=
  Fin.sum_univ_eq_sum_range (fun i => monomial i (seq (R := R) i)) n

lemma seq_zero : seq (R := R) 0 = 0 := by
  rw [seq]; simp

lemma seq_one : seq (R := R) 1 = 0 := by
  rw [seq]; simp

lemma seq_eq (n : ℕ) (hn : 2 ≤ n) :
    seq (R := R) n = (if n = 2 then 1 else 0) + seq (n - 1) - coeff n (Φ (T (R := R) n)) := by
  conv_lhs => rw [seq]
  rw [dif_neg (by omega), T_eq]

lemma coeff_T (n k : ℕ) : coeff k (T (R := R) n) = if k < n then seq k else 0 := by
  simp [T, map_sum, coeff_monomial]

lemma X_sq_dvd_mk : (X : R⟦X⟧) ^ 2 ∣ mk (seq (R := R)) := by
  rw [X_pow_dvd_iff]
  intro k hk
  rw [coeff_mk]
  interval_cases k
  · exact seq_zero
  · exact seq_one

lemma X_sq_dvd_T (n : ℕ) : (X : R⟦X⟧) ^ 2 ∣ T (R := R) n := by
  rw [X_pow_dvd_iff]
  intro k hk
  rw [coeff_T]
  split_ifs
  · interval_cases k
    · exact seq_zero
    · exact seq_one
  · rfl

lemma X_pow_dvd_mk_sub_T (n : ℕ) : (X : R⟦X⟧) ^ n ∣ mk (seq (R := R)) - T n := by
  rw [X_pow_dvd_iff]
  intro k hk
  rw [map_sub, coeff_mk, coeff_T, if_pos hk, sub_self]

/-- Existence: `mk seq` solves the functional equation. -/
theorem Φ_mk : Φ (mk (seq (R := R))) = X ^ 2 + X * mk (seq (R := R)) := by
  have hA := X_sq_dvd_mk (R := R)
  ext n
  by_cases hn : n < 2
  · have h1 : coeff n (Φ (mk (seq (R := R)))) = 0 := X_pow_dvd_iff.mp (X_sq_dvd_Φ hA) n hn
    rw [h1]
    interval_cases n
    · simp
    · simp [coeff_X_pow, seq_zero]
  · push_neg at hn
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    have hk := key hA (X_sq_dvd_T (m + 1)) (X_pow_dvd_mk_sub_T (m + 1))
    have hc := X_pow_dvd_iff.mp hk (m + 1) (Nat.lt_succ_self _)
    simp only [map_sub] at hc
    rw [coeff_T, if_neg (lt_irrefl _), coeff_mk] at hc
    have hs := seq_eq (R := R) (m + 1) hn
    simp only [Nat.add_sub_cancel] at hs
    rw [map_add, coeff_succ_X_mul, coeff_X_pow, coeff_mk]
    linear_combination hc + hs

end MathsFactory.OeisA392203.Claude
