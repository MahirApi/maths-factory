import Mathlib
import MathsFactory.OeisA358016.Statement

/-!
# Proof of the OEIS A358016 comment

For `n ≥ 3`, `a n > 1` iff `x^2 = 1` has a solution other than `±1` in `ZMod n` iff
`(ZMod n)ˣ` is not cyclic. A cyclic group has at most two square roots of `1`; conversely,
by `ZMod.isCyclic_units_iff` a non-cyclic `n` is either `4c` with `c ≥ 2` (root `2c + 1`) or a
product `A * B` of coprime factors `A, B ≥ 3` (CRT root `(1, -1)`).
-/

namespace MathsFactory.OeisA358016

lemma one_mem (n : ℕ) (hn : 3 ≤ n) : (1 : ℕ) ^ 2 % n = 1 := by
  rw [one_pow, Nat.mod_eq_of_lt (by omega)]

lemma a_le (n : ℕ) : a n ≤ n - 2 := Nat.findGreatest_le _

lemma a_spec (n : ℕ) (hn : 3 ≤ n) : a n ^ 2 % n = 1 :=
  Nat.findGreatest_spec (P := fun k => k ^ 2 % n = 1) (m := 1) (by omega) (one_mem n hn)

lemma natCast_ne (n k : ℕ) (hk1 : 2 ≤ k) (hk2 : k + 2 ≤ n) :
    (k : ZMod n) ≠ 1 ∧ (k : ZMod n) ≠ -1 := by
  constructor
  · intro h
    have h' : ((k : ℕ) : ZMod n) = ((1 : ℕ) : ZMod n) := by rw [h, Nat.cast_one]
    rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt (by omega),
      Nat.mod_eq_of_lt (by omega)] at h'
    omega
  · intro h
    have h' : ((k + 1 : ℕ) : ZMod n) = 0 := by
      rw [Nat.cast_add, h, Nat.cast_one]; ring
    rw [ZMod.natCast_eq_zero_iff] at h'
    have := Nat.le_of_dvd (by omega) h'
    omega

/-- For `n ≥ 3`, `1 < a n` iff there is a nontrivial square root of `1` in `ZMod n`. -/
lemma one_lt_a_iff (n : ℕ) (hn : 3 ≤ n) :
    1 < a n ↔ ∃ x : ZMod n, x ^ 2 = 1 ∧ x ≠ 1 ∧ x ≠ -1 := by
  constructor
  · intro h
    have hk := a_spec n hn
    have hle := a_le n
    refine ⟨(a n : ZMod n), ?_, natCast_ne n (a n) (by omega) (by omega)⟩
    have h2 : ((a n ^ 2 % n : ℕ) : ZMod n) = ((a n ^ 2 : ℕ) : ZMod n) := ZMod.natCast_mod _ _
    rw [hk, Nat.cast_pow, Nat.cast_one] at h2
    exact h2.symm
  · rintro ⟨x, hsq, h1, hm1⟩
    haveI : NeZero n := ⟨by omega⟩
    have hx : ((x.val : ℕ) : ZMod n) = x := ZMod.natCast_zmod_val x
    have hlt : x.val < n := ZMod.val_lt x
    have hmod : x.val ^ 2 % n = 1 := by
      have h' : ((x.val ^ 2 : ℕ) : ZMod n) = ((1 : ℕ) : ZMod n) := by
        rw [Nat.cast_pow, hx, hsq, Nat.cast_one]
      rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt (by omega : 1 < n)] at h'
      exact h'
    have h0 : x.val ≠ 0 := by
      intro h; rw [h] at hmod; simp at hmod
    have h1' : x.val ≠ 1 := by
      intro h; apply h1; rw [← hx, h, Nat.cast_one]
    have hn1 : x.val ≠ n - 1 := by
      intro h; apply hm1; rw [← hx, h, Nat.cast_sub (by omega), ZMod.natCast_self, Nat.cast_one,
        zero_sub]
    have : x.val ≤ a n := Nat.le_findGreatest (P := fun k => k ^ 2 % n = 1) (by omega) hmod
    omega

/-- A nontrivial square root of `1` rules out cyclicity. -/
lemma not_cyclic_of_root (n : ℕ) (hn : 3 ≤ n) (x : ZMod n) (hsq : x ^ 2 = 1) (h1 : x ≠ 1)
    (hm1 : x ≠ -1) : ¬ IsCyclic (ZMod n)ˣ := by
  intro hcyc
  haveI : NeZero n := ⟨by omega⟩
  haveI : Fact (2 < n) := ⟨by omega⟩
  have hxx : x * x = 1 := by rw [← pow_two, hsq]
  let u : (ZMod n)ˣ := ⟨x, x, hxx, hxx⟩
  have hu1 : u ≠ 1 := by
    intro h; apply h1; have := congrArg Units.val h; simpa [u] using this
  have hum1 : u ≠ -1 := by
    intro h; apply hm1; have := congrArg Units.val h; simpa [u] using this
  have h1m1 : (1 : (ZMod n)ˣ) ≠ -1 := by
    intro h; have := congrArg Units.val h
    simp only [Units.val_one, Units.val_neg] at this
    exact ZMod.neg_one_ne_one this.symm
  have hle := IsCyclic.card_pow_eq_one_le (α := (ZMod n)ˣ) (n := 2) (by norm_num)
  have hsub : ({1, -1, u} : Finset (ZMod n)ˣ) ⊆ Finset.univ.filter (fun g => g ^ 2 = 1) := by
    intro g hg
    simp only [Finset.mem_insert, Finset.mem_singleton] at hg
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    rcases hg with rfl | rfl | rfl
    · simp
    · simp
    · ext; simp [u, hsq]
  have h3 : ({1, -1, u} : Finset (ZMod n)ˣ).card = 3 :=
    Finset.card_eq_three.mpr ⟨1, -1, u, h1m1, hu1.symm, hum1.symm, rfl⟩
  have := Finset.card_le_card hsub
  omega

lemma root_four_mul (c : ℕ) (hc : 2 ≤ c) : ∃ x : ZMod (4 * c), x ^ 2 = 1 ∧ x ≠ 1 ∧ x ≠ -1 := by
  refine ⟨((2 * c + 1 : ℕ) : ZMod (4 * c)), ?_, natCast_ne (4 * c) (2 * c + 1) (by omega)
    (by omega)⟩
  have e : (2 * c + 1) ^ 2 = 1 + (c + 1) * (4 * c) := by ring
  rw [← Nat.cast_pow, e, Nat.cast_add, Nat.cast_mul, ZMod.natCast_self, mul_zero, add_zero,
    Nat.cast_one]

lemma root_coprime (A B : ℕ) (h : A.Coprime B) (hA : 3 ≤ A) (hB : 3 ≤ B) :
    ∃ x : ZMod (A * B), x ^ 2 = 1 ∧ x ≠ 1 ∧ x ≠ -1 := by
  haveI : Fact (2 < A) := ⟨by omega⟩
  haveI : Fact (2 < B) := ⟨by omega⟩
  let e := ZMod.chineseRemainder h
  refine ⟨e.symm (1, -1), ?_, ?_, ?_⟩
  · rw [← map_pow]
    have : ((1, -1) : ZMod A × ZMod B) ^ 2 = 1 := by
      ext <;> simp
    rw [this, map_one]
  · intro hx
    have := congrArg e hx
    rw [RingEquiv.apply_symm_apply, map_one] at this
    have h2 := congrArg Prod.snd this
    exact ZMod.neg_one_ne_one h2
  · intro hx
    have := congrArg e hx
    rw [RingEquiv.apply_symm_apply, map_neg, map_one] at this
    have h2 := congrArg Prod.fst this
    exact ZMod.neg_one_ne_one h2.symm

/-- A non-cyclic unit group has a nontrivial square root of `1`. -/
lemma root_of_not_cyclic (n : ℕ) (hn : 3 ≤ n) (hc : ¬ IsCyclic (ZMod n)ˣ) :
    ∃ x : ZMod n, x ^ 2 = 1 ∧ x ≠ 1 ∧ x ≠ -1 := by
  rw [ZMod.isCyclic_units_iff] at hc
  push_neg at hc
  obtain ⟨h0, -, h2, h4, hpm⟩ := hc
  by_cases h4d : 4 ∣ n
  · obtain ⟨c, rfl⟩ := h4d
    exact root_four_mul c (by omega)
  · obtain ⟨k, m, hm, hnm⟩ := Nat.exists_eq_two_pow_mul_odd h0
    have hm1 : m ≠ 1 := by
      rintro rfl
      rw [mul_one] at hnm
      rcases k with _ | _ | k
      · simp at hnm; omega
      · simp at hnm; omega
      · apply h4d; rw [hnm]; exact ⟨2 ^ k, by ring⟩
    have hp : m.minFac.Prime := Nat.minFac_prime hm1
    have hpm' : m.minFac ∣ n := hnm ▸ Dvd.dvd.mul_left (Nat.minFac_dvd m) _
    have hp2 : m.minFac ≠ 2 := by
      intro h
      have : 2 ∣ m := h ▸ Nat.minFac_dvd m
      exact (Nat.not_even_iff_odd.mpr hm) (even_iff_two_dvd.mpr this)
    have hp3 : 3 ≤ m.minFac := by
      have := hp.two_le; omega
    set p := m.minFac with hpdef
    set e := n.factorization p with hedef
    have he : 1 ≤ e := hp.factorization_pos_of_dvd h0 hpm'
    have hAB : p ^ e * (n / p ^ e) = n := Nat.ordProj_mul_ordCompl_eq_self n p
    have hcop : (p ^ e).Coprime (n / p ^ e) := (Nat.coprime_ordCompl hp h0).pow_left e
    have hA : 3 ≤ p ^ e := le_trans hp3 (Nat.le_self_pow (by omega) p)
    have hB0 : n / p ^ e ≠ 0 := by
      intro h; rw [h, mul_zero] at hAB; omega
    have hB1 : n / p ^ e ≠ 1 := by
      intro h; rw [h, mul_one] at hAB
      exact (hpm p e hp (hp.odd_of_ne_two hp2) he).1 hAB.symm
    have hB2 : n / p ^ e ≠ 2 := by
      intro h; rw [h, mul_comm] at hAB
      exact (hpm p e hp (hp.odd_of_ne_two hp2) he).2 hAB.symm
    generalize n / p ^ e = B at hAB hcop hB0 hB1 hB2
    have key := root_coprime (p ^ e) B hcop hA (by omega)
    rw [hAB] at key
    exact key

lemma one_lt_a_iff_not_cyclic (n : ℕ) (hn : 3 ≤ n) : 1 < a n ↔ ¬ IsCyclic (ZMod n)ˣ := by
  rw [one_lt_a_iff n hn]
  constructor
  · rintro ⟨x, h1, h2, h3⟩
    exact not_cyclic_of_root n hn x h1 h2 h3
  · exact root_of_not_cyclic n hn

lemma bigIndex_iff (n : ℕ) : BigIndex n ↔ NoPrimitiveRoot n := by
  constructor
  · rintro ⟨hn, h⟩
    exact ⟨by omega, (one_lt_a_iff_not_cyclic n hn).mp h⟩
  · rintro ⟨hn, h⟩
    have hn3 : 3 ≤ n := by
      by_contra hlt
      interval_cases n
      · exact h ZMod.isCyclic_units_one
      · exact h ZMod.isCyclic_units_two
    exact ⟨hn3, (one_lt_a_iff_not_cyclic n hn3).mpr h⟩

lemma bigIndex_eq : BigIndex = NoPrimitiveRoot := by
  funext n; exact propext (bigIndex_iff n)

lemma infinite_noPrimitiveRoot : {n : ℕ | NoPrimitiveRoot n}.Infinite := by
  apply Set.infinite_of_forall_exists_gt
  intro b
  refine ⟨4 * (b + 2), ⟨by omega, ?_⟩, by omega⟩
  rw [ZMod.isCyclic_units_four_mul_iff]
  omega

lemma a_eq_lns (N : ℕ) (hN : 3 ≤ N) (h : 1 < a N) : a N = largestNontrivialSqrtOne N := by
  have hle := a_le N
  have hsp := a_spec N hN
  have hQ : a N ^ 2 % N = 1 ∧ a N ≠ 1 ∧ a N ≠ N - 1 := ⟨hsp, by omega, by omega⟩
  apply le_antisymm
  · exact Nat.le_findGreatest
      (P := fun x => x ^ 2 % N = 1 ∧ x ≠ 1 ∧ x ≠ N - 1) (by omega) hQ
  · have hy := Nat.findGreatest_spec
      (P := fun x => x ^ 2 % N = 1 ∧ x ≠ 1 ∧ x ≠ N - 1) (m := a N) (n := N - 1) (by omega) hQ
    have hyle := Nat.findGreatest_le (P := fun x => x ^ 2 % N = 1 ∧ x ≠ 1 ∧ x ≠ N - 1) (N - 1)
    unfold largestNontrivialSqrtOne
    exact Nat.le_findGreatest (P := fun k => k ^ 2 % N = 1) (by omega) hy.1

theorem proof : Claim := by
  have hinf : {n : ℕ | BigIndex n}.Infinite := by
    rw [bigIndex_eq]; exact infinite_noPrimitiveRoot
  refine ⟨hinf, fun m _ => ?_⟩
  have hmem : BigIndex (Nat.nth BigIndex (m - 1)) := Nat.nth_mem_of_infinite hinf _
  unfold A277777 A033949
  rw [← bigIndex_eq]
  exact a_eq_lns _ hmem.1 hmem.2

end MathsFactory.OeisA358016
