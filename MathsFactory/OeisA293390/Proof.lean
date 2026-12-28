import Mathlib
import MathsFactory.OeisA293390.Statement

/-!
# Proof for OEIS A293390: `a(n) = popcount(n)` iff `n = 0` or `n ∈ A100290`

For `n > 0` with `w` one bits, `a(n) ≥ w` (pigeonhole), and `a(n) = w` iff the `w` exponents are
pairwise distinct mod `w`, i.e. their residues are `0, …, w-1`.

* Distinct residues give `n ≡ 2^0 + ⋯ + 2^(w-1) = 2^w - 1 ≡ 0 (mod 2^w - 1)`.
* Conversely, if `2^w - 1 ∣ n`, the multiset `R` of residues has `∑ 2^r ≡ 0`. Merging two equal
  residues `r, r` into `(r + 1) % w` keeps this sum mod `2^w - 1` and lowers the size by one. A
  set of distinct residues with sum a positive multiple of `2^w - 1` must be all of `[0, w)`, so
  any such multiset has at least `w` elements, and exactly `w` only if it has no repeats.
-/

namespace MathsFactory.OeisA293390

open Finset

theorem sum_range_two_pow (w : ℕ) : ∑ r ∈ range w, 2 ^ r = 2 ^ w - 1 := by
  induction w with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih, pow_succ]
    have : 1 ≤ 2 ^ k := Nat.one_le_two_pow
    omega

theorem two_pow_modEq (w i : ℕ) : 2 ^ i ≡ 2 ^ (i % w) [MOD 2 ^ w - 1] := by
  have h1 : 2 ^ w ≡ 1 [MOD 2 ^ w - 1] := by
    have e : 2 ^ w = (2 ^ w - 1) + 1 := (Nat.sub_add_cancel Nat.one_le_two_pow).symm
    generalize 2 ^ w - 1 = d at e ⊢
    rw [e]
    exact Nat.add_mod_left d 1
  have h2 := (h1.pow (i / w)).mul_right (2 ^ (i % w))
  rw [one_pow, one_mul, ← pow_mul, ← pow_add, Nat.div_add_mod] at h2
  exact h2

theorem list_sum_modEq {d : ℕ} (l : List ℕ) (f g : ℕ → ℕ)
    (h : ∀ x ∈ l, f x ≡ g x [MOD d]) : (l.map f).sum ≡ (l.map g).sum [MOD d] := by
  induction l with
  | nil => rfl
  | cons x t ih =>
    simp only [List.map_cons, List.sum_cons]
    exact (h x (by simp)).add (ih fun y hy => h y (by simp [hy]))

/-- The merging lemma. -/
theorem key (w : ℕ) (hw : 0 < w) : ∀ (k : ℕ) (R : Multiset ℕ), Multiset.card R = k →
    (∀ r ∈ R, r < w) → R ≠ 0 → (2 ^ w - 1) ∣ (R.map (2 ^ ·)).sum →
    w ≤ k ∧ (k = w → R.Nodup) := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
  intro R hk hlt hne hdvd
  by_cases hnd : R.Nodup
  · let F : Finset ℕ := ⟨R, hnd⟩
    have hsub : F ⊆ range w := fun r hr => Finset.mem_range.mpr (hlt r hr)
    have hsumF : ∑ r ∈ F, 2 ^ r = (R.map (2 ^ ·)).sum := rfl
    have hpos : 0 < ∑ r ∈ F, 2 ^ r := by
      obtain ⟨r, hr⟩ := Multiset.exists_mem_of_ne_zero hne
      exact Finset.sum_pos (fun i _ => by positivity) ⟨r, hr⟩
    have hle : ∑ r ∈ F, 2 ^ r ≤ 2 ^ w - 1 := by
      rw [← sum_range_two_pow]; exact Finset.sum_le_sum_of_subset hsub
    have heq : ∑ r ∈ F, 2 ^ r = 2 ^ w - 1 :=
      le_antisymm hle (Nat.le_of_dvd hpos (hsumF ▸ hdvd))
    have hFeq : F = range w := by
      by_contra hne'
      obtain ⟨x, hx⟩ : (range w \ F).Nonempty := by
        rw [Finset.sdiff_nonempty]
        intro h
        exact hne' (Finset.Subset.antisymm hsub h)
      have hsd := Finset.sum_sdiff hsub (f := fun r => 2 ^ r)
      have hx1 : 2 ^ x ≤ ∑ r ∈ range w \ F, 2 ^ r :=
        Finset.single_le_sum (f := fun r => 2 ^ r) (fun _ _ => Nat.zero_le _) hx
      have hx2 : 0 < 2 ^ x := by positivity
      rw [sum_range_two_pow] at hsd
      omega
    have hcard : Multiset.card R = w := by
      have : F.card = w := by rw [hFeq, Finset.card_range]
      exact this
    exact ⟨by omega, fun _ => hnd⟩
  · rw [Multiset.nodup_iff_count_le_one] at hnd
    push_neg at hnd
    obtain ⟨r, hr⟩ := hnd
    have hr1 : r ∈ R := Multiset.count_pos.mp (by omega)
    obtain ⟨R1, rfl⟩ := Multiset.exists_cons_of_mem hr1
    have hr2 : r ∈ R1 := by
      rw [Multiset.count_cons_self] at hr
      exact Multiset.count_pos.mp (by omega)
    obtain ⟨R0, rfl⟩ := Multiset.exists_cons_of_mem hr2
    have hk2 : Multiset.card R0 + 2 = k := by simpa using hk
    have hk' : Multiset.card (((r + 1) % w) ::ₘ R0) = k - 1 := by
      simp only [Multiset.card_cons]; omega
    have hlt' : ∀ x ∈ ((r + 1) % w) ::ₘ R0, x < w := by
      intro x hx
      rcases Multiset.mem_cons.mp hx with h | h
      · rw [h]; exact Nat.mod_lt _ hw
      · exact hlt x (by simp [h])
    have hne' : ((r + 1) % w) ::ₘ R0 ≠ 0 := Multiset.cons_ne_zero
    have hdvd' : (2 ^ w - 1) ∣ ((((r + 1) % w) ::ₘ R0).map (2 ^ ·)).sum := by
      have hm : ((r ::ₘ r ::ₘ R0).map (2 ^ ·)).sum ≡
          ((((r + 1) % w) ::ₘ R0).map (2 ^ ·)).sum [MOD 2 ^ w - 1] := by
        simp only [Multiset.map_cons, Multiset.sum_cons]
        rw [← add_assoc, ← two_mul, ← pow_succ']
        exact (two_pow_modEq w (r + 1)).add_right _
      exact Nat.modEq_zero_iff_dvd.mp (hm.symm.trans (Nat.modEq_zero_iff_dvd.mpr hdvd))
    obtain ⟨h1, _⟩ := ih (k - 1) (by omega) _ hk' hlt' hne' hdvd'
    exact ⟨by omega, fun h => by omega⟩

theorem mod_toFinset_sub (l : List ℕ) (m : ℕ) (hm : 0 < m) :
    (l.map (· % m)).toFinset ⊆ range m := by
  intro x hx
  rw [List.mem_toFinset, List.mem_map] at hx
  obtain ⟨y, _, rfl⟩ := hx
  exact Finset.mem_range.mpr (Nat.mod_lt _ hm)

theorem len_le (l : List ℕ) (m : ℕ) (hm : 0 < m) (hl : (l.map (· % m)).Nodup) :
    l.length ≤ m := by
  have hc := Finset.card_le_card (mod_toFinset_sub l m hm)
  rwa [List.toFinset_card_of_nodup hl, List.length_map, Finset.card_range] at hc

theorem map_modEq (l : List ℕ) (w : ℕ) :
    (l.map (2 ^ ·)).sum ≡ ((l.map (· % w)).map (2 ^ ·)).sum [MOD 2 ^ w - 1] := by
  rw [List.map_map]
  exact list_sum_modEq l _ _ (fun x _ => two_pow_modEq w x)

theorem fwd (l : List ℕ) (w : ℕ) (hw : 0 < w) (hlen : l.length = w)
    (hnd : (l.map (· % w)).Nodup) : (2 ^ w - 1) ∣ (l.map (2 ^ ·)).sum := by
  have hsub := mod_toFinset_sub l w hw
  have hcard : (l.map (· % w)).toFinset.card = w := by
    rw [List.toFinset_card_of_nodup hnd, List.length_map, hlen]
  have hF : (l.map (· % w)).toFinset = range w :=
    Finset.eq_of_subset_of_card_le hsub (by rw [hcard, Finset.card_range])
  have hs : ((l.map (· % w)).map (2 ^ ·)).sum = 2 ^ w - 1 := by
    rw [← List.sum_toFinset _ hnd, hF, sum_range_two_pow]
  have hm := map_modEq l w
  rw [hs] at hm
  exact Nat.modEq_zero_iff_dvd.mp (hm.trans (Nat.modEq_zero_iff_dvd.mpr dvd_rfl))

theorem bwd (l : List ℕ) (w : ℕ) (hw : 0 < w) (hlen : l.length = w)
    (hdvd : (2 ^ w - 1) ∣ (l.map (2 ^ ·)).sum) : (l.map (· % w)).Nodup := by
  have hdvd' : (2 ^ w - 1) ∣ ((l.map (· % w)).map (2 ^ ·)).sum :=
    Nat.modEq_zero_iff_dvd.mp ((map_modEq l w).symm.trans (Nat.modEq_zero_iff_dvd.mpr hdvd))
  have hne : ((l.map (· % w) : List ℕ) : Multiset ℕ) ≠ 0 := by
    rw [Ne, Multiset.coe_eq_zero]
    apply List.ne_nil_of_length_pos
    rw [List.length_map, hlen]; exact hw
  have hlt : ∀ r ∈ ((l.map (· % w) : List ℕ) : Multiset ℕ), r < w := by
    intro r hr
    rw [Multiset.mem_coe, List.mem_map] at hr
    obtain ⟨y, _, rfl⟩ := hr
    exact Nat.mod_lt _ hw
  have := key w hw w ((l.map (· % w) : List ℕ) : Multiset ℕ)
    (by rw [Multiset.coe_card, List.length_map, hlen]) hlt hne
    (by rw [Multiset.map_coe, Multiset.sum_coe]; exact hdvd')
  exact Multiset.coe_nodup.mp (this.2 rfl)

theorem mem_exps {n i : ℕ} : i ∈ exps n ↔ n.testBit i = true := by
  unfold exps
  rw [List.mem_filter, List.mem_range]
  constructor
  · exact fun h => h.2
  · intro h
    refine ⟨?_, h⟩
    have h1 : 2 ^ i ≤ n := Nat.ge_two_pow_of_testBit h
    have h2 : i < 2 ^ i := i.lt_two_pow_self
    omega

theorem exps_perm (n : ℕ) : (exps n).Perm n.bitIndices := by
  have hnd : (exps n).Nodup := List.Nodup.filter _ List.nodup_range
  rw [List.perm_ext_iff_of_nodup hnd Nat.bitIndices_nodup]
  intro i
  rw [mem_exps, Nat.mem_bitIndices]

theorem sum_exps (n : ℕ) : ((exps n).map (2 ^ ·)).sum = n := by
  rw [((exps_perm n).map _).sum_eq]
  exact Nat.sum_map_two_pow_bitIndices n

theorem proof : Claim := by
  intro n
  by_cases hn : n = 0
  · subst hn
    exact iff_of_true (by decide) (Or.inl rfl)
  · have hsum := sum_exps n
    have hw : 0 < popcount n := by
      unfold popcount
      rcases Nat.eq_zero_or_pos (exps n).length with h | h
      · exfalso
        rw [List.length_eq_zero_iff] at h
        rw [h] at hsum
        exact hn (by simpa using hsum.symm)
      · exact h
    have hD : ∀ m, DistinctMod n m ↔ 0 < m ∧ ((exps n).map (· % m)).Nodup := by
      intro m
      unfold DistinctMod
      rw [List.Nodup, List.pairwise_map]
    have ha : a n = popcount n ↔ DistinctMod n (popcount n) := by
      unfold a
      rw [if_neg hn, Nat.find_eq_iff]
      constructor
      · exact fun h => h.1
      · intro h
        refine ⟨h, fun k hk hk' => ?_⟩
        rw [hD] at hk'
        have := len_le (exps n) k hk'.1 hk'.2
        unfold popcount at hk
        omega
    rw [ha, hD]
    simp only [hn, false_or, InA100290]
    constructor
    · rintro ⟨_, h⟩
      refine ⟨Nat.pos_of_ne_zero hn, ?_⟩
      have := fwd (exps n) (popcount n) hw rfl h
      rwa [hsum] at this
    · rintro ⟨_, h⟩
      refine ⟨hw, ?_⟩
      apply bwd (exps n) (popcount n) hw rfl
      rw [hsum]
      exact h

end MathsFactory.OeisA293390
