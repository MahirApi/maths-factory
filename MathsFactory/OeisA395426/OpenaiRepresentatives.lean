import MathsFactory.OeisA395426.Statement

/-! Count translation classes by sliding each nonempty pattern up and left. -/

namespace MathsFactory.OeisA395426

open Finset

/-- The part of the board starting at row a and column b (zero-based). -/
def box (n k : ℕ) (a b : ℤ) : Pattern :=
  Ico a (n : ℤ) ×ˢ Ico b (k : ℤ)

/-- Patterns meeting row zero and column zero, possibly at different dots. -/
def edges (n k : ℕ) : Finset Pattern :=
  (grid n k).powerset \ ((box n k 1 0).powerset ∪ (box n k 0 1).powerset)

variable {n k : ℕ} {s t : Pattern} {p : Dot} {a b : ℤ}

theorem mem_grid : p ∈ grid n k ↔
    (0 ≤ p.1 ∧ p.1 < (n : ℤ)) ∧ (0 ≤ p.2 ∧ p.2 < (k : ℤ)) := by
  simp only [grid, mem_product, mem_Ico]

theorem mem_box : p ∈ box n k a b ↔
    (a ≤ p.1 ∧ p.1 < (n : ℤ)) ∧ (b ≤ p.2 ∧ p.2 < (k : ℤ)) := by
  simp only [box, mem_product, mem_Ico]

theorem mem_edges : s ∈ edges n k ↔
    s ⊆ grid n k ∧ ¬ s ⊆ box n k 1 0 ∧ ¬ s ⊆ box n k 0 1 := by
  simp only [edges, mem_sdiff, mem_union, mem_powerset, not_or]

theorem blank_not_mem_edges (n k : ℕ) : ∅ ∉ edges n k := by
  simp [mem_edges]

/-- Move by the negatives of the two independent minima. -/
theorem slide (hs : s ⊆ grid n k) (hne : s.Nonempty) :
    ∃ t ∈ edges n k, rooted t = rooted s := by
  obtain ⟨r, hr, hrow⟩ := exists_min_image s Prod.fst hne
  obtain ⟨c, hc, hcol⟩ := exists_min_image s Prod.snd hne
  have hr' := mem_grid.mp (hs hr)
  have hc' := mem_grid.mp (hs hc)
  let v : Dot := (-r.1, -c.2)
  refine ⟨shift s v, mem_edges.mpr ⟨?_, ?_, ?_⟩, rooted_shift s v⟩
  · intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hy
    have hx' := mem_grid.mp (hs hx)
    have h₁ := hrow x hx
    have h₂ := hcol x hx
    simp only [mem_grid, v, Prod.fst_add, Prod.snd_add]
    omega
  · intro h
    have hb := (mem_box.mp (h (mem_image_of_mem (· + v) hr))).1.1
    change 1 ≤ r.1 + -r.1 at hb
    omega
  · intro h
    have hb := (mem_box.mp (h (mem_image_of_mem (· + v) hc))).2.1
    change 1 ≤ c.2 + -c.2 at hb
    omega

/-- A legal translation from an edge representative cannot move up or left. -/
theorem legal_nonneg (hs : s ∈ edges n k) {v : Dot} (hv : shift s v ⊆ grid n k) :
    0 ≤ v.1 ∧ 0 ≤ v.2 := by
  obtain ⟨h, hr, hc⟩ := mem_edges.mp hs
  have bounds (x : Dot) (hx : x ∈ s) : 0 ≤ x.1 + v.1 ∧ 0 ≤ x.2 + v.2 := by
    have hx' := mem_grid.mp (hv (mem_image_of_mem (· + v) hx))
    exact ⟨hx'.1.1, hx'.2.1⟩
  constructor
  · by_contra! hneg
    apply hr
    intro x hx
    have hx' := mem_grid.mp (h hx)
    have hv' := bounds x hx
    rw [mem_box]
    omega
  · by_contra! hneg
    apply hc
    intro x hx
    have hx' := mem_grid.mp (h hx)
    have hv' := bounds x hx
    rw [mem_box]
    omega

theorem unique_edges (hs : s ∈ edges n k) (ht : t ∈ edges n k)
    (he : rooted s = rooted t) : s = t := by
  obtain ⟨v, hv⟩ := (rooted_eq_iff s t).mp he
  have hf := legal_nonneg hs (v := v) (by rw [hv]; exact (mem_edges.mp ht).1)
  have hb := legal_nonneg ht (v := -v) (by
    rw [← hv, shift_shift, add_neg_cancel, shift_zero]
    exact (mem_edges.mp hs).1)
  change 0 ≤ -v.1 ∧ 0 ≤ -v.2 at hb
  have hzero : v = 0 := Prod.ext (show v.1 = 0 by omega) (show v.2 = 0 by omega)
  rwa [hzero, shift_zero] at hv

/-- Restoring the blank adds precisely one code. -/
theorem count_representatives (n k : ℕ) : T n k = (edges n k).card + 1 := by
  have himage : (grid n k).powerset.image rooted = insert ∅ ((edges n k).image rooted) := by
    ext code
    constructor
    · intro h
      obtain ⟨u, hu, rfl⟩ := mem_image.mp h
      rcases u.eq_empty_or_nonempty with h0 | hne
      · simp [h0, rooted]
      · exact mem_insert_of_mem (mem_image.mpr (slide (mem_powerset.mp hu) hne))
    · intro h
      rcases mem_insert.mp h with rfl | hm
      · exact mem_image.mpr ⟨∅, by simp, by simp [rooted]⟩
      · obtain ⟨u, hu, rfl⟩ := mem_image.mp hm
        exact mem_image_of_mem rooted (mem_powerset.mpr (mem_edges.mp hu).1)
  have hblank : ∅ ∉ (edges n k).image rooted := by
    intro h
    obtain ⟨u, hu, he⟩ := mem_image.mp h
    have h0 : u = ∅ := by simpa [rooted] using he
    exact blank_not_mem_edges n k (h0 ▸ hu)
  unfold T
  rw [himage, card_insert_of_notMem hblank, card_image_of_injOn]
  intro u hu w hw he
  exact unique_edges hu hw he

end MathsFactory.OeisA395426
