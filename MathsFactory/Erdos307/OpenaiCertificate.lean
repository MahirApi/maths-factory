import MathsFactory.Erdos307.Statement

/-!
# Integer certificates for a family of supports in Erdős 307

A reference set R gives a modulus M and a numerator J. One multiplier m
can exclude many Q at once, knowing only bounds on the products lost
and gained on passing from R to Q.
-/

namespace MathsFactory.Erdos307

private def mass (S : Finset ℕ) : ℚ := ∑ p ∈ S, (p : ℚ)⁻¹

private theorem reduced_mass (S : Finset ℕ) (hs : ∀ p ∈ S, p.Prime) :
    ∃ n : ℕ, ((∏ p ∈ S, p : ℕ) : ℚ) * mass S = n ∧ n.Coprime (∏ p ∈ S, p) := by
  induction S using Finset.induction_on with
  | empty => exact ⟨0, by simp [mass]⟩
  | @insert p S hp ih =>
    obtain ⟨n, hn, hcop⟩ := ih (fun q hq => hs q (Finset.mem_insert_of_mem hq))
    have prime := hs p (Finset.mem_insert_self p S)
    have hpos : (p : ℚ) ≠ 0 := by exact_mod_cast prime.ne_zero
    have hprod : p.Coprime (∏ q ∈ S, q) := by
      apply Nat.Coprime.prod_right
      intro q hq
      apply (Nat.coprime_primes prime (hs q (Finset.mem_insert_of_mem hq))).mpr
      exact fun h => hp (h ▸ hq)
    refine ⟨(∏ q ∈ S, q) + p * n, ?_, ?cop⟩
    case cop =>
      rw [Finset.prod_insert hp]
      exact Nat.Coprime.mul_right ((Nat.coprime_add_mul_left_left _ _ _).mpr hprod.symm)
        (Nat.coprime_self_add_left.mpr (hprod.mul_left hcop))
    rw [Finset.prod_insert hp, Nat.cast_mul, Nat.cast_add, Nat.cast_mul, ← hn]
    unfold mass
    rw [Finset.sum_insert hp, mul_add, mul_comm (p : ℚ), mul_assoc,
      mul_inv_cancel₀ hpos, mul_one]
    ring

private theorem other_product (P Q : Finset ℕ)
    (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ p ∈ Q, p.Prime)
    (heq : 1 = mass P * mass Q) :
    ((∏ p ∈ P, p : ℕ) : ℚ) * mass P = ((∏ p ∈ Q, p : ℕ) : ℚ) := by
  obtain ⟨u, hu, cu⟩ := reduced_mass P hP
  obtain ⟨v, hv, cv⟩ := reduced_mass Q hQ
  have h : u * v = (∏ p ∈ P, p) * (∏ p ∈ Q, p) := by
    have h' : (u : ℚ) * v =
        ((∏ p ∈ P, p : ℕ) : ℚ) * ((∏ p ∈ Q, p : ℕ) : ℚ) := by
      rw [← hu, ← hv, mul_mul_mul_comm, ← heq, mul_one]
    exact_mod_cast h'
  have eq : u = ∏ p ∈ Q, p := by
    apply Nat.dvd_antisymm
    · apply cu.dvd_of_dvd_mul_left
      rw [← h]
      exact dvd_mul_right u v
    · apply cv.symm.dvd_of_dvd_mul_right
      rw [h]
      exact dvd_mul_left _ _
  rw [hu, eq]

private theorem residue_bound (J M D K W Z m : ℕ)
    (h : J * D + K + M * W = M * Z) (hm : 0 < m) (hk : 0 < K) :
    M ≤ (m * J % M) * D + m * K := by
  have h₁ : M ∣ J * D + K :=
    (Nat.dvd_add_iff_left (dvd_mul_right M W)).mpr (by rw [h]; exact dvd_mul_right M Z)
  have h₂ : M ∣ m * (J * D + K) := dvd_mul_of_dvd_right h₁ m
  rw [mul_add, ← mul_assoc, ← Nat.mod_add_div (m*J) M, add_mul, add_right_comm] at h₂
  have h₃ : M ∣ (m * J % M) * D + m * K :=
    (Nat.dvd_add_iff_left (dvd_mul_of_dvd_left (dvd_mul_right M (m*J/M)) D)).mpr h₂
  exact Nat.le_of_dvd (by positivity) h₃

/-- Suppose one side has sum a/d + 1/g and the other has product ag+d.
For a family of Q with known bounds on H and X, a single multiplier m
may make the right side smaller than M, excluding the whole family. -/
theorem reference_bound (R Q : Finset ℕ) (a d g J M H X m : ℕ)
    (hr : ∀ p ∈ R, p.Prime) (hq : ∀ p ∈ Q, p.Prime)
    (hd : 0 < d) (hg : 0 < g) (hm : 0 < m)
    (hM : (∏ p ∈ R, p) = M)
    (hH : (∏ p ∈ R \ Q, p) = H)
    (hX : (∏ p ∈ Q \ R, p) = X)
    (hJ : (M : ℚ) * (∑ p ∈ R, (p : ℚ)⁻¹) = J)
    (hB : (∏ p ∈ Q, p) = a * g + d)
    (heq : 1 = ((a : ℚ) / d + (g : ℚ)⁻¹) * (∑ p ∈ Q, (p : ℚ)⁻¹)) :
    M ≤ (m * J % M) * (a * H * X) + m * (d^2 * H^2) := by
  have hset : R ∪ (Q \ R) = Q ∪ (R \ Q) := by
    ext
    simp only [Finset.mem_union, Finset.mem_sdiff]
    tauto
  have hsum : mass R + mass (Q \ R) = mass Q + mass (R \ Q) := by
    unfold mass
    rw [← Finset.sum_union Finset.disjoint_sdiff, hset,
      Finset.sum_union Finset.disjoint_sdiff]
  have hprod : M * X = (a * g + d) * H := by
    rw [← hM, ← hX, ← hB, ← hH, ← Finset.prod_union Finset.disjoint_sdiff, hset,
      Finset.prod_union Finset.disjoint_sdiff]
  have hp : (M : ℚ) * X = ((a : ℚ) * g + d) * H := by exact_mod_cast hprod
  obtain ⟨u, hu, _⟩ := reduced_mass (R \ Q)
    (fun p h => hr p (Finset.mem_sdiff.mp h).1)
  obtain ⟨v, hv, _⟩ := reduced_mass (Q \ R)
    (fun p h => hq p (Finset.mem_sdiff.mp h).1)
  rw [hH] at hu
  rw [hX] at hv
  change (M : ℚ) * mass R = J at hJ
  change 1 = ((a : ℚ) / d + (g : ℚ)⁻¹) * mass Q at heq
  have hq' : ((a : ℚ) * g + d) * mass Q = (d : ℚ) * g := by
    field_simp at heq
    linarith
  have hqx : (M : ℚ) * X * mass Q = (d : ℚ) * g * H := by
    rw [hp, mul_right_comm, hq']
  have key : (J : ℚ) * (a * (H : ℚ) * X) + (d : ℚ)^2 * (H : ℚ)^2 +
      M * (a * (H : ℚ) * v) = M * (d * (H : ℚ) * X + a * (u : ℚ) * X) := by
    rw [← hJ, ← hu, ← hv]
    linear_combination (M : ℚ) * a * H * X * hsum + (a : ℚ) * H * hqx - (d : ℚ) * H * hp
  apply residue_bound J M (a * H * X) (d^2 * H^2) (a * H * v)
    (d * H * X + a * u * X) m _ hm
  · have h : 0 < H := by
      rw [← hH]
      exact Finset.prod_pos (fun p h => (hr p (Finset.mem_sdiff.mp h).1).pos)
    positivity
  · exact_mod_cast key

/-- The residue inequality directly from a solution with P = insert g S.
Here d and a are the product and reciprocal-sum numerator of S. -/
theorem solution_reference_bound (S Q R : Finset ℕ) (g d a J M H X m : ℕ)
    (hs : ∀ p ∈ S, p.Prime) (hg : g.Prime) (hgs : g ∉ S)
    (hq : ∀ p ∈ Q, p.Prime) (hr : ∀ p ∈ R, p.Prime) (hm : 0 < m)
    (hd : (∏ p ∈ S, p) = d) (ha : (d : ℚ) * (∑ p ∈ S, (p : ℚ)⁻¹) = a)
    (hM : (∏ p ∈ R, p) = M) (hJ : (M : ℚ) * (∑ p ∈ R, (p : ℚ)⁻¹) = J)
    (hH : (∏ p ∈ R \ Q, p) = H) (hX : (∏ p ∈ Q \ R, p) = X)
    (heq : 1 = (∑ p ∈ insert g S, (p : ℚ)⁻¹) * (∑ p ∈ Q, (p : ℚ)⁻¹)) :
    M ≤ (m * J % M) * (a * H * X) + m * (d^2 * H^2) := by
  have hP : ∀ p ∈ insert g S, p.Prime := by
    intro p hp
    rcases Finset.mem_insert.mp hp with rfl | h
    · exact hg
    · exact hs p h
  have hB := other_product _ _ hP hq heq
  have hd' : 0 < d := hd ▸ Finset.prod_pos (fun p hp => (hs p hp).pos)
  have hg' := hg.pos
  have hsum : mass (insert g S) = (a : ℚ) / d + (g : ℚ)⁻¹ := by
    unfold mass
    rw [Finset.sum_insert hgs, ← ha, mul_div_cancel_left₀ _ (by positivity), add_comm]
  apply reference_bound R Q a d g J M H X m hr hq hd' hg' hm hM hH hX hJ
  · rw [Finset.prod_insert hgs, hd, hsum, Nat.cast_mul] at hB
    have : ((∏ p ∈ Q, p : ℕ) : ℚ) = (a : ℚ) * g + d := by
      rw [← hB]
      field_simp
    exact_mod_cast this
  · change 1 = mass (insert g S) * mass Q at heq
    rw [hsum] at heq
    exact heq

/-- The two-prime tail test, with the interval expressed in units of 1/scale.
The integer q₀ is one more than the quotient of scale by high. -/
theorem two_tail_bound (q z low high scale cap : ℕ) (c δ : ℚ)
    (hq : 0 < q) (hqz : q ≤ z) (hscale : 0 < scale) (hhigh : 0 < high)
    (hc : 0 < c) (hc' : c < (z : ℚ)⁻¹)
    (heq : δ = (q : ℚ)⁻¹ + (z : ℚ)⁻¹ + c)
    (hl : (low : ℚ) ≤ δ * scale) (hu : δ * scale ≤ (high : ℚ))
    (q₀ : ℕ) (h₀ : q₀ = scale / high + 1)
    (hcert : 6 * scale^2 * q₀ < cap * low * (low * q₀ - scale)) :
    q * z < cap := by
  have hz : 0 < z := hq.trans_le hqz
  have hq' : 0 < (q : ℚ) := by positivity
  have hz' : 0 < (z : ℚ) := by positivity
  have hs : 0 < (scale : ℚ) := by positivity
  have hqm : scale < q * high := by
    have hi : (q : ℚ)⁻¹ * scale < high := by
      apply lt_of_lt_of_le _ hu
      apply mul_lt_mul_of_pos_right _ hs
      rw [heq]
      have : 0 < (z : ℚ)⁻¹ := by positivity
      linarith
    rw [inv_mul_lt_iff₀ hq'] at hi
    exact_mod_cast hi
  have hmin : q₀ ≤ q := h₀ ▸ (Nat.div_lt_iff_lt_mul hhigh).mpr hqm
  have h₀pos : 0 < q₀ := by rw [h₀]; exact Nat.succ_pos _
  have he : scale < low * q₀ := by
    by_contra! hab
    rw [Nat.sub_eq_zero_of_le hab, mul_zero] at hcert
    omega
  have h1 : (low : ℚ) * q < 3 * scale := by
    have hh := inv_anti₀ hq' (show (q : ℚ) ≤ z by exact_mod_cast hqz)
    have hi : δ < 3 * (q : ℚ)⁻¹ := by linarith
    have hh' := hl.trans_lt (mul_lt_mul_of_pos_right hi hs)
    field_simp at hh'
    linarith
  have h2 : ((low : ℚ) * q₀ - scale) * z < 2 * scale * q₀ := by
    have hh := inv_anti₀ (show 0 < (q₀ : ℚ) by positivity)
      (show (q₀ : ℚ) ≤ q by exact_mod_cast hmin)
    have hi : δ < (q₀ : ℚ)⁻¹ + 2 * (z : ℚ)⁻¹ := by linarith
    have hh' := hl.trans_lt (mul_lt_mul_of_pos_right hi hs)
    field_simp at hh'
    linarith
  have he' : (scale : ℚ) < (low : ℚ) * q₀ := by exact_mod_cast he
  have hcq : 6 * (scale : ℚ)^2 * q₀ < (cap : ℚ) * low * ((low : ℚ) * q₀ - scale) := by
    have hcast : ((6 * scale^2 * q₀ : ℕ) : ℚ) <
        ((cap * low * (low * q₀ - scale) : ℕ) : ℚ) := Nat.cast_lt.mpr hcert
    rw [Nat.cast_mul (cap * low), Nat.cast_sub he.le] at hcast
    push_cast at hcast
    exact hcast
  have hp := mul_lt_mul h1 h2.le (mul_pos (sub_pos.mpr he') hz') (by positivity)
  have hlow : 0 < (low : ℚ) := by
    by_contra! h
    exact (hs.trans he').not_ge (mul_nonpos_of_nonpos_of_nonneg h (by positivity))
  have hm := mul_pos hlow (sub_pos.mpr he')
  have hh : (q : ℚ) * z < cap := by
    apply lt_of_mul_lt_mul_right _ hm.le
    linarith
  exact_mod_cast hh

end MathsFactory.Erdos307
