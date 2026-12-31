import Mathlib

/-!
# MathOverflow 510810: gluing lemmas for first-return maps (claude helper)

General facts about a map `f : α → α`, a subset `S`, a candidate first-return map `r` on `S`
and return times `t`. They are the glue of the planned proof of the claim (see
`problems/mo-510810/notes/claude.md`, deep rounds 1-3): the antidiagonal fibres form `S`,
`r` is the explicit return map `R`, and `t` the explicit return times.

* `FirstReturn f r t S`: from each `s ∈ S`, `f` first comes back to `S` after `t s ≥ 1` steps,
  at `r s`.
* `minimalPeriod_eq_psum`: if `y ∈ S` has `r`-period `k`, then the `f`-period of `y` is the sum
  of the return times along its `r`-cycle.
* `minimalPeriod_eq_sum`: if moreover the `r`-cycle of `y` is all of a finite `S`, the
  `f`-period of `y` is `∑ s ∈ S, t s`.
* `iterate_run`: a generic "run" lemma, `g^[n] x = d^[n] x` when `g` agrees with `d` along
  the `d`-orbit of `x`.
-/

namespace MathsFactory.Mo510810.ClaudeGlue

open Function

variable {α : Type*}

/-- Partial sums of the return times along the `r`-orbit of `y`. -/
def psum (r : α → α) (t : α → ℕ) (y : α) : ℕ → ℕ
  | 0 => 0
  | j + 1 => psum r t y j + t (r^[j] y)

theorem psum_eq_sum (r : α → α) (t : α → ℕ) (y : α) (j : ℕ) :
    psum r t y j = ∑ l ∈ Finset.range j, t (r^[l] y) := by
  induction j with
  | zero => simp [psum]
  | succ j ih => rw [psum, ih, Finset.sum_range_succ]

/-- First-return data: from `s ∈ S`, the map `f` first returns to `S` after `t s` steps, at
`r s`. -/
structure FirstReturn (f r : α → α) (t : α → ℕ) (S : Set α) : Prop where
  pos : ∀ s ∈ S, 0 < t s
  hit : ∀ s ∈ S, f^[t s] s = r s
  mem : ∀ s ∈ S, r s ∈ S
  avoid : ∀ s ∈ S, ∀ j, 0 < j → j < t s → f^[j] s ∉ S

section

variable {f r : α → α} {t : α → ℕ} {S : Set α}

theorem FirstReturn.iter_mem (H : FirstReturn f r t S) {y : α} (hy : y ∈ S) :
    ∀ j, r^[j] y ∈ S
  | 0 => hy
  | j + 1 => by
      rw [iterate_succ_apply']
      exact H.mem _ (H.iter_mem hy j)

theorem FirstReturn.iterate_psum (H : FirstReturn f r t S) {y : α} (hy : y ∈ S) :
    ∀ j, f^[psum r t y j] y = r^[j] y
  | 0 => rfl
  | j + 1 => by
      rw [psum, add_comm, iterate_add_apply, H.iterate_psum hy j, iterate_succ_apply']
      exact H.hit _ (H.iter_mem hy j)

theorem FirstReturn.psum_lt_succ (H : FirstReturn f r t S) {y : α} (hy : y ∈ S) (j : ℕ) :
    psum r t y j < psum r t y (j + 1) := by
  rw [psum]
  have := H.pos _ (H.iter_mem hy j)
  omega

theorem FirstReturn.psum_strictMono (H : FirstReturn f r t S) {y : α} (hy : y ∈ S) :
    StrictMono (psum r t y) :=
  strictMono_nat_of_lt_succ (H.psum_lt_succ hy)

theorem FirstReturn.le_psum (H : FirstReturn f r t S) {y : α} (hy : y ∈ S) :
    ∀ j, j ≤ psum r t y j
  | 0 => le_refl _
  | j + 1 => by
      have h1 := H.le_psum hy j
      have h2 := H.psum_lt_succ hy j
      omega

/-- Every visit of the `f`-orbit of `y` to `S` happens at a partial sum of return times. -/
theorem FirstReturn.visit_eq_psum (H : FirstReturn f r t S) {y : α} (hy : y ∈ S) :
    ∀ j n, n < psum r t y j → f^[n] y ∈ S → ∃ l < j, n = psum r t y l
  | 0, n, hn, _ => absurd hn (by simp [psum])
  | j + 1, n, hn, hS => by
      by_cases hlt : n < psum r t y j
      · obtain ⟨l, hl, e⟩ := H.visit_eq_psum hy j n hlt hS
        exact ⟨l, by omega, e⟩
      · by_cases heq : n = psum r t y j
        · exact ⟨j, by omega, heq⟩
        · exfalso
          rw [psum] at hn
          have hd : n = (n - psum r t y j) + psum r t y j := by omega
          rw [hd, iterate_add_apply, H.iterate_psum hy j] at hS
          exact H.avoid _ (H.iter_mem hy j) (n - psum r t y j) (by omega) (by omega) hS

/-- The `f`-period of `y ∈ S` is the sum of the return times along the `r`-cycle of `y`. -/
theorem minimalPeriod_eq_psum (H : FirstReturn f r t S) {y : α} (hy : y ∈ S) {k : ℕ}
    (hk : 0 < k) (hcyc : r^[k] y = y) (hmin : ∀ j, 0 < j → j < k → r^[j] y ≠ y) :
    minimalPeriod f y = psum r t y k := by
  have hper : IsPeriodicPt f (psum r t y k) y := by
    show f^[psum r t y k] y = y
    rw [H.iterate_psum hy k, hcyc]
  have hpos : 0 < psum r t y k := lt_of_lt_of_le hk (H.le_psum hy k)
  have hle := hper.minimalPeriod_le hpos
  have hmpos : 0 < minimalPeriod f y := minimalPeriod_pos_of_mem_periodicPts ⟨_, hpos, hper⟩
  have hfix : f^[minimalPeriod f y] y = y := iterate_minimalPeriod
  have hlt : minimalPeriod f y < psum r t y (minimalPeriod f y + 1) :=
    lt_of_lt_of_le (Nat.lt_succ_self _) (H.le_psum hy _)
  obtain ⟨j, -, hj⟩ := H.visit_eq_psum hy _ _ hlt (by rw [hfix]; exact hy)
  have hj0 : j ≠ 0 := by
    rintro rfl
    simp [psum] at hj
    omega
  have hrj : r^[j] y = y := by rw [← H.iterate_psum hy j, ← hj, hfix]
  have hkj : k ≤ j := by
    by_contra hc
    exact hmin j (Nat.pos_of_ne_zero hj0) (by omega) hrj
  have := (H.psum_strictMono hy).monotone hkj
  omega

/-- If `r` cycles through all of the finite set `s` starting from `y`, the sum of return times
along the cycle is the sum over `s`. -/
theorem sum_cycle_eq {r : α → α} (t : α → ℕ) {s : Finset α} {y : α} (hy : y ∈ s)
    (hmem : ∀ x ∈ s, r x ∈ s) (hcyc : r^[s.card] y = y)
    (hmin : ∀ j, 0 < j → j < s.card → r^[j] y ≠ y) :
    ∑ l ∈ Finset.range s.card, t (r^[l] y) = ∑ x ∈ s, t x := by
  classical
  have hiter : ∀ j, r^[j] y ∈ s := by
    intro j
    induction j with
    | zero => exact hy
    | succ j ih => rw [iterate_succ_apply']; exact hmem _ ih
  have hinj : Set.InjOn (fun l => r^[l] y) (Finset.range s.card) := by
    intro i hi j hj hij
    simp only [Finset.coe_range, Set.mem_Iio] at hi hj
    simp only at hij
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · apply hmin (s.card - j + i) (by omega) (by omega)
      calc r^[s.card - j + i] y = r^[s.card - j] (r^[i] y) := iterate_add_apply _ _ _ _
        _ = r^[s.card - j] (r^[j] y) := by rw [hij]
        _ = r^[s.card - j + j] y := (iterate_add_apply _ _ _ _).symm
        _ = y := by rw [Nat.sub_add_cancel (by omega)]; exact hcyc
    · apply hmin (s.card - i + j) (by omega) (by omega)
      calc r^[s.card - i + j] y = r^[s.card - i] (r^[j] y) := iterate_add_apply _ _ _ _
        _ = r^[s.card - i] (r^[i] y) := by rw [hij]
        _ = r^[s.card - i + i] y := (iterate_add_apply _ _ _ _).symm
        _ = y := by rw [Nat.sub_add_cancel (by omega)]; exact hcyc
  have himg : (Finset.range s.card).image (fun l => r^[l] y) = s := by
    apply Finset.eq_of_subset_of_card_le
    · intro x hx
      obtain ⟨l, -, rfl⟩ := Finset.mem_image.mp hx
      exact hiter l
    · rw [Finset.card_image_of_injOn hinj, Finset.card_range]
  symm
  calc ∑ x ∈ s, t x = ∑ x ∈ (Finset.range s.card).image (fun l => r^[l] y), t x := by
        rw [himg]
    _ = ∑ l ∈ Finset.range s.card, t (r^[l] y) := Finset.sum_image hinj

/-- The `f`-period of `y` is `∑ x ∈ s, t x` when the first-return map `r` is a single cycle on
the finite set `s`. -/
theorem minimalPeriod_eq_sum {f r : α → α} {t : α → ℕ} {s : Finset α}
    (H : FirstReturn f r t (s : Set α)) {y : α} (hy : y ∈ s)
    (hcyc : r^[s.card] y = y) (hmin : ∀ j, 0 < j → j < s.card → r^[j] y ≠ y) :
    minimalPeriod f y = ∑ x ∈ s, t x := by
  have hk : 0 < s.card := Finset.card_pos.mpr ⟨y, hy⟩
  rw [minimalPeriod_eq_psum H (Finset.mem_coe.mpr hy) hk hcyc hmin, psum_eq_sum,
    sum_cycle_eq t hy (fun x hx => H.mem x hx) hcyc hmin]

end

/-- Generic run lemma: if `g` agrees with `d` along the first `n` points of the `d`-orbit of
`x`, then `g^[n] x = d^[n] x`. -/
theorem iterate_run (g d : α → α) (x : α) :
    ∀ n, (∀ j < n, g (d^[j] x) = d^[j + 1] x) → g^[n] x = d^[n] x
  | 0, _ => rfl
  | n + 1, h => by
      rw [iterate_succ_apply', iterate_run g d x n (fun j hj => h j (by omega))]
      exact h n (by omega)

end MathsFactory.Mo510810.ClaudeGlue
