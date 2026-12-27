import MathsFactory.OeisA401119.Statement

/-! An unconditional lower bound for A401119 in positive even degree. -/

namespace MathsFactory.OeisA401119

section
variable {K : Type*} [Field K] [CharP K 2]

private lemma cleared {x u v : K} (hx : x ≠ 0) (hxu : x + u ≠ 0)
    (h : (x + u)⁻¹ + x⁻¹ = v) : v * (x * (x + u)) = u := by
  rw [← h, add_mul, ← mul_assoc, mul_comm (x + u)⁻¹, mul_assoc, inv_mul_cancel₀ hxu,
    mul_one, ← mul_assoc, inv_mul_cancel₀ hx, one_mul, ← add_assoc, CharTwo.add_self_eq_zero,
    zero_add]

/-- Away from 0 and -u, clearing denominators gives a quadratic.
Once a root x exists, the only possible other root is -x-u. -/
theorem inverse_bound (u v : K) (hu : u ≠ 0) :
    {x : K | (x + u)⁻¹ + x⁻¹ = v}.ncard ≤ 4 := by
  classical
  let S := {x : K | (x + u)⁻¹ + x⁻¹ = v}
  have small (x : K) : ({(0 : K), -u, x, -x-u} : Set K).ncard ≤ 4 := by
    exact (Set.ncard_insert_le _ _).trans (by
      have h := Set.ncard_insert_le (-u) ({x, -x-u} : Set K)
      have h' := Set.ncard_insert_le x ({-x-u} : Set K)
      rw [Set.ncard_singleton] at h'
      omega)
  suffices ∃ x : K, S ⊆ {0, -u, x, -x-u} by
    obtain ⟨x, hx⟩ := this
    exact (Set.ncard_le_ncard hx (by simp)).trans (small x)
  by_cases h : ∃ x ∈ S, x ≠ 0 ∧ x + u ≠ 0
  · obtain ⟨x, hx, hx0, hx1⟩ := h
    have hxu := cleared hx0 hx1 hx
    have hv : v ≠ 0 := by
      intro h0
      rw [h0, zero_mul] at hxu
      exact hu hxu.symm
    refine ⟨x, ?_⟩
    intro y hy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
    by_cases hy0 : y = 0
    · exact Or.inl hy0
    by_cases hy1 : y + u = 0
    · exact Or.inr (Or.inl (eq_neg_of_add_eq_zero_left hy1))
    have he : y * (y + u) = x * (x + u) :=
      mul_left_cancel₀ hv ((cleared hy0 hy1 hy).trans hxu.symm)
    have hf : (y - x) * (y - (-x-u)) = 0 := by linear_combination he
    exact Or.inr (Or.inr (by simpa only [mul_eq_zero, sub_eq_zero] using hf))
  · refine ⟨0, ?_⟩
    intro y hy
    by_cases hy0 : y = 0
    · simp [hy0]
    have hy1 : y + u = 0 := by
      by_contra h1
      exact h ⟨y, hy, hy0, h1⟩
    simp [eq_neg_of_add_eq_zero_left hy1]

private lemma cube_sum {w : K} (hw : w ^ 3 = 1) (hne : w ≠ 1) :
    w ^ 2 + w = 1 := by
  have h : (w - 1) * (w ^ 2 + w + 1) = 0 := by linear_combination hw
  have h' := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hne)
  exact CharTwo.add_eq_zero.mp h'

/-- Every eligible exponent in even degree has four solutions at step
and target one, from the four-element subfield. -/
theorem four_at_one [Fintype K] (h3 : 3 ∣ Fintype.card K - 1)
    {d : ℕ} (hd : 0 < d) (hc : d.Coprime (Fintype.card K - 1)) :
    4 ≤ solutions d (1 : K) 1 := by
  classical
  have hu : 3 ∣ Fintype.card Kˣ := by rwa [Fintype.card_units]
  obtain ⟨z, hz⟩ := exists_prime_orderOf_dvd_card 3 hu
  let w : K := z
  have hw : w ^ 3 = 1 := by
    have h : z ^ 3 = 1 := hz ▸ pow_orderOf_eq_one z
    simpa [w] using congrArg (fun t : Kˣ => (t : K)) h
  have hne : w ≠ 1 := by
    intro h
    have he : z = 1 := Units.ext h
    simp [he] at hz
  have hw0 : w ≠ 0 := z.ne_zero
  have hwd : w ^ d ≠ 1 := by
    intro h
    have h' : z ^ d = 1 := Units.ext (by simpa [w] using h)
    have hdiv := orderOf_dvd_iff_pow_eq_one.mpr h'
    rw [hz] at hdiv
    have := Nat.dvd_gcd hdiv h3
    rw [hc] at this
    omega
  have hw2 : w + 1 = w ^ 2 := by
    rw [← cube_sum hw hne, ← add_assoc, add_comm w (w ^ 2), add_assoc,
      CharTwo.add_self_eq_zero, add_zero]
  have hstep : (w + 1) ^ d + w ^ d = 1 := by
    rw [hw2, pow_right_comm]
    exact cube_sum (by rw [pow_right_comm, hw, one_pow]) hwd
  have hlast : w + 1 + 1 = w := by rw [add_assoc, CharTwo.add_self_eq_zero, add_zero]
  have hc0 : w + 1 ≠ 0 := fun h => hne (CharTwo.add_eq_zero.mp h)
  have hc1 : w + 1 ≠ 1 := by simpa using hw0
  have hcw : w + 1 ≠ w := by simp
  let T : Set K := {w + 1, w, 1, 0}
  have hcard : T.ncard = 4 := by
    simp [T, Set.ncard_insert_of_notMem, hcw, hc1, hc0, hne, hw0]
  have hsub : T ⊆ {x : K | (x + 1) ^ d + x ^ d = 1} := by
    intro x hx
    simp only [T, Set.mem_insert_iff, Set.mem_singleton_iff] at hx
    change (x + 1) ^ d + x ^ d = 1
    rcases hx with rfl | rfl | rfl | rfl
    · rw [hlast, add_comm, hstep]
    · exact hstep
    · simp [CharTwo.add_self_eq_zero, zero_pow hd.ne']
    · simp [zero_pow hd.ne']
  exact hcard.symm.le.trans (Set.ncard_le_ncard hsub)

theorem inverse_four [Fintype K] (h3 : 3 ∣ Fintype.card K - 1)
    (hq : 4 ≤ Fintype.card K) : FourUniform K (Fintype.card K - 2) := by
  have hd : 0 < Fintype.card K - 2 := by omega
  have hc : (Fintype.card K - 2).Coprime (Fintype.card K - 1) := by
    rw [show Fintype.card K - 1 = Fintype.card K - 2 + 1 by omega]
    simp
  have hinv (x : K) : x ^ (Fintype.card K - 2) = x⁻¹ := by
    by_cases hx : x = 0
    · simp [hx, zero_pow hd.ne']
    apply mul_right_cancel₀ hx
    rw [inv_mul_cancel₀ hx, ← pow_succ,
      show Fintype.card K - 2 + 1 = Fintype.card K - 1 by omega]
    exact FiniteField.pow_card_sub_one_eq_one x hx
  have upper (u : K) (hu : u ≠ 0) (v : K) :
      solutions (Fintype.card K - 2) u v ≤ 4 := by
    simp only [solutions, hinv]
    exact inverse_bound u v hu
  exact ⟨upper, 1, one_ne_zero, 1, le_antisymm (upper 1 one_ne_zero 1)
    (four_at_one h3 hd hc)⟩

end

/-- The inversion orbit contributes at least one for every positive even n. -/
theorem one_le_a (n : ℕ) (hn : 0 < n) (he : Even n) : 1 ≤ a n := by
  classical
  let _ : NeZero n := ⟨hn.ne'⟩
  let _ := Fintype.ofFinite (GaloisField 2 n)
  have hcard : Fintype.card (GaloisField 2 n) = 2 ^ n := by
    rw [← Nat.card_eq_fintype_card]
    exact GaloisField.card 2 n hn.ne'
  have hq : 4 ≤ 2 ^ n := by
    have hn2 : 2 ≤ n := by
      obtain ⟨k, hk⟩ := he
      omega
    exact Nat.pow_le_pow_right (by decide : 0 < 2) hn2
  have h3 : 3 ∣ 2 ^ n - 1 := by
    obtain ⟨k, hk⟩ := he
    rw [hk, ← two_mul, pow_mul]
    have hm : 4 ^ k ≡ 1 [MOD 3] := by
      simpa using Nat.ModEq.pow k (by decide : 4 ≡ 1 [MOD 3])
    change 4 ^ k % 3 = 1 % 3 at hm
    change 3 ∣ 4 ^ k - 1
    omega
  have good : FourUniform (GaloisField 2 n) (2 ^ n - 2) := by
    rw [← hcard] at h3 hq ⊢
    exact inverse_four h3 hq
  have hc : (2 ^ n - 2).Coprime (2 ^ n - 1) := by
    rw [show 2 ^ n - 1 = 2 ^ n - 2 + 1 by omega]
    simp
  unfold a orbitCount
  apply Finset.card_pos.mpr
  exact ⟨_, Finset.mem_image_of_mem _ (Finset.mem_filter.mpr
    ⟨Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨by omega, le_rfl⟩, hc⟩, good⟩)⟩

end MathsFactory.OeisA401119
