import MathsFactory.OeisA384162.Statement

/-!
claude-opus-5-5, 2026-12-24: the corrected identity behind A384162's printed conjecture.

The entry conjectures a(n) = n * A342168(n-1), which fails at n = 2 (see `ClaudeDisproof.lean`).
Here we prove, for every n ≥ 1, the identity

  a(n) = n * U(n-1, (n+1)/2) = n * A342167(n-1),

where A342167(m) = U(m, (m+2)/2) is the neighbouring OEIS entry (Chebyshev U, 2nd kind).

Method: fix the alphabet size `k` and vary the word length. For a word of length `L+1`
with a set of marks, `G w m 1` says every run has exactly one mark (this is `Valid`), and
`G w m 0` says every run except the last has exactly one mark and the last run has none.
Appending a letter `c` (marked or not) to such a word gives the transfer rules

  p(L+1) = k p(L) + q(L),   q(L+1) = q(L) + (k-1) p(L),   p(0) = q(0) = k,

for the counts p, q of the two kinds. Hence p(L) = k U(L, (k+1)/2).
-/

namespace MathsFactory.OeisA384162

namespace ClaudeCorrected

open Finset

variable {k : ℕ}

/-! ### Words of any length over a `k`-letter alphabet -/

/-- Positions `i`, `j` of `w` lie in the same run (as `SameRun`, for any length and alphabet). -/
def SR {L k : ℕ} (w : Fin L → Fin k) (i j : Fin L) : Prop :=
  ∀ t : Fin L, min i j ≤ t → t ≤ max i j → w t = w i

instance {L k : ℕ} (w : Fin L → Fin k) (i j : Fin L) : Decidable (SR w i j) := by
  unfold SR; infer_instance

/-- Every run of `w` contains exactly one mark (as `Valid`). -/
def V {L k : ℕ} (w : Fin L → Fin k) (m : Finset (Fin L)) : Prop :=
  ∀ i : Fin L, (univ.filter (fun j => SR w i j ∧ j ∈ m)).card = 1

instance {L k : ℕ} (w : Fin L → Fin k) (m : Finset (Fin L)) : Decidable (V w m) := by
  unfold V; infer_instance

/-- Marked words of length `L` over `k` letters. -/
def A (k L : ℕ) : ℕ :=
  ((univ : Finset ((Fin L → Fin k) × Finset (Fin L))).filter (fun p => V p.1 p.2)).card

theorem a_eq_A (n : ℕ) : a n = A n n := by
  unfold a A
  congr 1

/-! ### Runs -/

theorem SR_iff {L : ℕ} (w : Fin L → Fin k) (i j : Fin L) :
    SR w i j ↔ ∀ t : Fin L, (i ≤ t ∨ j ≤ t) → (t ≤ i ∨ t ≤ j) → w t = w i := by
  simp only [SR, min_le_iff, le_max_iff]

theorem SR_self {L : ℕ} (w : Fin L → Fin k) (i : Fin L) : SR w i i := by
  intro t h1 h2
  rw [min_self] at h1
  rw [max_self] at h2
  rw [le_antisymm h2 h1]

theorem SR_val {L : ℕ} {w : Fin L → Fin k} {i j : Fin L} (h : SR w i j) : w j = w i :=
  h j (min_le_right i j) (le_max_right i j)

theorem SR_comm {L : ℕ} (w : Fin L → Fin k) (i j : Fin L) : SR w i j ↔ SR w j i := by
  constructor
  · intro h t h1 h2
    rw [min_comm] at h1
    rw [max_comm] at h2
    rw [h t h1 h2, SR_val h]
  · intro h t h1 h2
    rw [min_comm] at h1
    rw [max_comm] at h2
    rw [h t h1 h2, SR_val h]

theorem SR_last_iff {L : ℕ} (w : Fin (L + 1) → Fin k) (i : Fin (L + 1)) :
    SR w i (Fin.last L) ↔ ∀ t, i ≤ t → w t = w i := by
  rw [SR_iff]
  constructor
  · intro h t h1
    exact h t (Or.inl h1) (Or.inr (Fin.le_last t))
  · intro h t h1 _
    rcases h1 with h1 | h1
    · exact h t h1
    · exact h t (le_trans (Fin.le_last i) h1)

/-- The word `w` with the letter `c` appended. -/
abbrev snocW {n : ℕ} (w : Fin n → Fin k) (c : Fin k) : Fin (n + 1) → Fin k :=
  Fin.snoc (α := fun _ => Fin k) w c

theorem not_last_le {n : ℕ} (i : Fin n) : ¬ (Fin.last n ≤ Fin.castSucc i) :=
  not_le.mpr (Fin.castSucc_lt_last i)

theorem SR_snoc_cs {n : ℕ} (w : Fin n → Fin k) (c : Fin k) (i j : Fin n) :
    SR (snocW w c) (Fin.castSucc i) (Fin.castSucc j) ↔ SR w i j := by
  rw [SR_iff, SR_iff, Fin.forall_fin_succ']
  simp only [snocW, Fin.castSucc_le_castSucc_iff, Fin.snoc_castSucc]
  constructor
  · intro h
    exact h.1
  · intro h
    refine ⟨h, ?_⟩
    intro _ h2
    exfalso
    rcases h2 with h2 | h2
    · exact not_last_le i h2
    · exact not_last_le j h2

theorem SR_snoc_cs_last {L : ℕ} (w : Fin (L + 1) → Fin k) (c : Fin k) (i : Fin (L + 1)) :
    SR (snocW w c) (Fin.castSucc i) (Fin.last (L + 1)) ↔
      SR w i (Fin.last L) ∧ c = w (Fin.last L) := by
  rw [SR_last_iff, SR_last_iff, Fin.forall_fin_succ']
  simp only [snocW, Fin.castSucc_le_castSucc_iff, Fin.snoc_castSucc, Fin.snoc_last]
  constructor
  · rintro ⟨h1, h2⟩
    have h3 := h2 (Fin.le_last _)
    exact ⟨h1, by rw [h1 (Fin.last L) (Fin.le_last i)]; exact h3⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, fun _ => by rw [h2, h1 (Fin.last L) (Fin.le_last i)]⟩

theorem SR_snoc_last_cs {L : ℕ} (w : Fin (L + 1) → Fin k) (c : Fin k) (j : Fin (L + 1)) :
    SR (snocW w c) (Fin.last (L + 1)) (Fin.castSucc j) ↔
      SR w (Fin.last L) j ∧ c = w (Fin.last L) := by
  rw [SR_comm, SR_snoc_cs_last, SR_comm]

/-! ### Marks -/

/-- The mark set `m` extended by one position, marked iff `b`. -/
def ext {n : ℕ} (m : Finset (Fin n)) (b : Bool) : Finset (Fin (n + 1)) :=
  univ.filter (fun j => Fin.snoc (α := fun _ => Bool) (fun j0 => decide (j0 ∈ m)) b j = true)

@[simp] theorem mem_ext_cs {n : ℕ} (m : Finset (Fin n)) (b : Bool) (j : Fin n) :
    Fin.castSucc j ∈ ext m b ↔ j ∈ m := by
  simp [ext]

@[simp] theorem mem_ext_last {n : ℕ} (m : Finset (Fin n)) (b : Bool) :
    Fin.last n ∈ ext m b ↔ b = true := by
  simp [ext]

/-! ### Counting along the last position -/

theorem card_filter_snoc {n : ℕ} (p : Fin (n + 1) → Prop) [DecidablePred p] :
    (univ.filter p).card = (univ.filter (fun i : Fin n => p (Fin.castSucc i))).card +
      (if p (Fin.last n) then 1 else 0) := by
  rw [Finset.card_filter, Finset.card_filter, Fin.sum_univ_castSucc]

theorem card_cs {L : ℕ} (w : Fin (L + 1) → Fin k) (c : Fin k) (m : Finset (Fin (L + 1)))
    (b : Bool) (i : Fin (L + 1)) :
    (univ.filter (fun j => SR (snocW w c) (Fin.castSucc i) j ∧ j ∈ ext m b)).card =
      (univ.filter (fun j => SR w i j ∧ j ∈ m)).card +
        (if (SR w i (Fin.last L) ∧ c = w (Fin.last L)) ∧ b = true then 1 else 0) := by
  rw [card_filter_snoc]
  simp only [SR_snoc_cs, SR_snoc_cs_last, mem_ext_cs, mem_ext_last]

theorem card_last {L : ℕ} (w : Fin (L + 1) → Fin k) (c : Fin k) (m : Finset (Fin (L + 1)))
    (b : Bool) :
    (univ.filter (fun j => SR (snocW w c) (Fin.last (L + 1)) j ∧ j ∈ ext m b)).card =
      (if c = w (Fin.last L) then (univ.filter (fun j => SR w (Fin.last L) j ∧ j ∈ m)).card
        else 0) + (if b = true then 1 else 0) := by
  rw [card_filter_snoc]
  simp only [SR_snoc_last_cs, SR_self, mem_ext_cs, mem_ext_last, true_and]
  congr 1
  by_cases hc : c = w (Fin.last L)
  · simp [hc]
  · simp [hc]

/-! ### The two kinds of prefixes -/

/-- `G w m 1`: every run has exactly one mark. `G w m 0`: every run but the last has exactly
one mark, and the last run has none. -/
def G {n : ℕ} (w : Fin (n + 1) → Fin k) (m : Finset (Fin (n + 1))) (e : ℕ) : Prop :=
  ∀ i, (univ.filter (fun j => SR w i j ∧ j ∈ m)).card = if SR w i (Fin.last n) then e else 1

instance {n : ℕ} (w : Fin (n + 1) → Fin k) (m : Finset (Fin (n + 1))) (e : ℕ) :
    Decidable (G w m e) := by
  unfold G; infer_instance

theorem V_iff_G {n : ℕ} (w : Fin (n + 1) → Fin k) (m : Finset (Fin (n + 1))) :
    V w m ↔ G w m 1 := by
  simp [V, G]

theorem G_snoc_one {L : ℕ} (w : Fin (L + 1) → Fin k) (c : Fin k) (m : Finset (Fin (L + 1)))
    (b : Bool) :
    G (snocW w c) (ext m b) 1 ↔
      (c = w (Fin.last L) ∧ b = false ∧ G w m 1) ∨ (c = w (Fin.last L) ∧ b = true ∧ G w m 0) ∨
      (c ≠ w (Fin.last L) ∧ b = false ∧ False) ∨ (c ≠ w (Fin.last L) ∧ b = true ∧ G w m 1) := by
  unfold G
  rw [Fin.forall_fin_succ']
  simp only [card_cs, card_last, ite_self]
  by_cases hs : c = w (Fin.last L) <;> cases b
  · simp only [hs, and_true, Bool.false_eq_true, and_false, ite_false, add_zero, ite_true,
      true_and, ite_self, ne_eq, not_true_eq_false, false_and, or_false]
    constructor
    · exact fun h => h.1
    · exact fun h => ⟨h, h _⟩
  · simp only [hs, and_true, ite_true, ne_eq, not_true_eq_false, false_and, or_false, true_and,
      Bool.true_eq_false, false_or, Nat.add_eq_right]
    constructor
    · rintro ⟨h, -⟩ i
      have := h i
      split_ifs at this ⊢ <;> omega
    · intro h
      refine ⟨fun i => ?_, ?_⟩
      · have := h i
        split_ifs at this ⊢ <;> omega
      · have := h (Fin.last L)
        rwa [if_pos (SR_self _ _)] at this
  · simp [hs]
  · simp [hs]

theorem G_snoc_zero {L : ℕ} (w : Fin (L + 1) → Fin k) (c : Fin k) (m : Finset (Fin (L + 1)))
    (b : Bool) :
    G (snocW w c) (ext m b) 0 ↔
      (c = w (Fin.last L) ∧ b = false ∧ G w m 0) ∨ (c = w (Fin.last L) ∧ b = true ∧ False) ∨
      (c ≠ w (Fin.last L) ∧ b = false ∧ G w m 1) ∨ (c ≠ w (Fin.last L) ∧ b = true ∧ False) := by
  unfold G
  rw [Fin.forall_fin_succ']
  simp only [card_cs, card_last, SR_snoc_cs_last, SR_self, ite_true]
  by_cases hs : c = w (Fin.last L) <;> cases b
  · simp only [hs, and_true, Bool.false_eq_true, and_false, ite_false, add_zero, ite_true,
      true_and, ne_eq, not_true_eq_false, false_and, or_false]
    constructor
    · exact fun h => h.1
    · intro h
      refine ⟨h, ?_⟩
      have := h (Fin.last L)
      rwa [if_pos (SR_self _ _)] at this
  · simp [hs]
  · simp [hs]
  · simp [hs]

/-! ### Reindexing by the last letter and mark -/

/-- A word of length `L+1` with marks is a word of length `L` with marks, plus a last letter
and whether it is marked. -/
def E (L : ℕ) :
    ((Fin L → Fin k) × Finset (Fin L)) × (Fin k × Bool) ≃
      (Fin (L + 1) → Fin k) × Finset (Fin (L + 1)) where
  toFun q := (snocW q.1.1 q.2.1, ext q.1.2 q.2.2)
  invFun p := ((Fin.init p.1, univ.filter (fun j => Fin.castSucc j ∈ p.2)),
    (p.1 (Fin.last L), decide (Fin.last L ∈ p.2)))
  left_inv q := by
    obtain ⟨⟨w, m⟩, c, b⟩ := q
    simp only [snocW, Fin.init_snoc, Fin.snoc_last, mem_ext_cs, mem_ext_last,
      Bool.decide_eq_true, Prod.mk.injEq, and_true, true_and]
    ext j
    simp
  right_inv p := by
    obtain ⟨w, m⟩ := p
    simp only [snocW, Fin.snoc_init_self, Prod.mk.injEq, true_and]
    ext j
    induction j using Fin.lastCases with
    | last => simp
    | cast j => simp

theorem card_reindex (L : ℕ) (P : (Fin (L + 1) → Fin k) × Finset (Fin (L + 1)) → Prop)
    [DecidablePred P] :
    (univ.filter P).card = (univ.filter (fun q => P (E L q))).card := by
  symm
  apply Finset.card_equiv (E L)
  intro q
  simp

/-- Counting the extensions `(c, b)` of one prefix. -/
theorem count_cb (c0 : Fin k) (P1 P2 P3 P4 : Prop) [Decidable P1] [Decidable P2]
    [Decidable P3] [Decidable P4] :
    (∑ q : Fin k × Bool, if (q.1 = c0 ∧ q.2 = false ∧ P1) ∨ (q.1 = c0 ∧ q.2 = true ∧ P2) ∨
      (q.1 ≠ c0 ∧ q.2 = false ∧ P3) ∨ (q.1 ≠ c0 ∧ q.2 = true ∧ P4) then 1 else 0) =
      (if P1 then 1 else 0) + (if P2 then 1 else 0) +
        (k - 1) * ((if P3 then 1 else 0) + (if P4 then 1 else 0)) := by
  rw [Fintype.sum_prod_type, ← Finset.add_sum_erase _ _ (mem_univ c0)]
  have h : ∀ c ∈ (univ : Finset (Fin k)).erase c0,
      (∑ b : Bool, if (c = c0 ∧ b = false ∧ P1) ∨ (c = c0 ∧ b = true ∧ P2) ∨
        (c ≠ c0 ∧ b = false ∧ P3) ∨ (c ≠ c0 ∧ b = true ∧ P4) then 1 else 0) =
        (if P3 then 1 else 0) + (if P4 then 1 else 0) := by
    intro c hc
    have hne : c ≠ c0 := Finset.ne_of_mem_erase hc
    by_cases h3 : P3 <;> by_cases h4 : P4 <;> simp [Fintype.sum_bool, hne, h3, h4]
  rw [Finset.sum_congr rfl h, Finset.sum_const, Finset.card_erase_of_mem (mem_univ c0),
    card_univ, Fintype.card_fin, smul_eq_mul]
  by_cases h1 : P1 <;> by_cases h2 : P2 <;> by_cases h3 : P3 <;> by_cases h4 : P4 <;>
    simp [Fintype.sum_bool, h1, h2, h3, h4] <;> ring

/-! ### The transfer rules -/

/-- Prefixes of length `L+1` of kind `e`. -/
def cnt (k L e : ℕ) : ℕ :=
  ((univ : Finset ((Fin (L + 1) → Fin k) × Finset (Fin (L + 1)))).filter
    (fun p => G p.1 p.2 e)).card

theorem cnt_eq_sum (L e : ℕ) :
    cnt k L e = ∑ p : (Fin (L + 1) → Fin k) × Finset (Fin (L + 1)),
      if G p.1 p.2 e then 1 else 0 := by
  rw [cnt, Finset.card_filter]

theorem step (L e : ℕ)
    (P1 P2 P3 P4 : (Fin (L + 1) → Fin k) × Finset (Fin (L + 1)) → Prop)
    [DecidablePred P1] [DecidablePred P2] [DecidablePred P3] [DecidablePred P4]
    (h : ∀ w m c b, G (snocW w c) (ext m b) e ↔
      (c = w (Fin.last L) ∧ b = false ∧ P1 (w, m)) ∨ (c = w (Fin.last L) ∧ b = true ∧ P2 (w, m)) ∨
      (c ≠ w (Fin.last L) ∧ b = false ∧ P3 (w, m)) ∨ (c ≠ w (Fin.last L) ∧ b = true ∧ P4 (w, m))) :
    cnt k (L + 1) e = ∑ p, ((if P1 p then 1 else 0) + (if P2 p then 1 else 0) +
      (k - 1) * ((if P3 p then 1 else 0) + (if P4 p then 1 else 0))) := by
  unfold cnt
  rw [card_reindex, Finset.card_filter, Fintype.sum_prod_type]
  refine Finset.sum_congr rfl (fun p _ => ?_)
  obtain ⟨w, m⟩ := p
  rw [← count_cb (w (Fin.last L))]
  refine Finset.sum_congr rfl (fun q _ => ?_)
  obtain ⟨c, b⟩ := q
  exact if_congr (h w m c b) rfl rfl

theorem cnt_succ_one (L : ℕ) :
    cnt k (L + 1) 1 = cnt k L 1 + cnt k L 0 + (k - 1) * cnt k L 1 := by
  rw [step L 1 (fun p => G p.1 p.2 1) (fun p => G p.1 p.2 0) (fun _ => False)
    (fun p => G p.1 p.2 1) (fun w m c b => G_snoc_one w c m b)]
  rw [cnt_eq_sum, cnt_eq_sum, Finset.mul_sum, ← Finset.sum_add_distrib,
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun p _ => ?_)
  simp

theorem cnt_succ_zero (L : ℕ) :
    cnt k (L + 1) 0 = cnt k L 0 + (k - 1) * cnt k L 1 := by
  rw [step L 0 (fun p => G p.1 p.2 0) (fun _ => False) (fun p => G p.1 p.2 1)
    (fun _ => False) (fun w m c b => G_snoc_zero w c m b)]
  rw [cnt_eq_sum, cnt_eq_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl (fun p _ => ?_)
  simp

/-! ### Words of length one -/

theorem G_one_iff (w : Fin 1 → Fin k) (m : Finset (Fin 1)) (e : ℕ) :
    G w m e ↔ m.card = e := by
  have hSR : ∀ i j : Fin 1, SR w i j := by
    intro i j t _ _
    rw [Subsingleton.elim t i]
  have hm : (univ.filter (fun j : Fin 1 => j ∈ m)) = m := by
    rw [Finset.filter_mem_eq_inter, Finset.univ_inter]
  simp only [G, hSR, true_and, ite_true, hm]
  exact ⟨fun h => h 0, fun h _ => h⟩

theorem cnt_zero (e : ℕ) (he : e ≤ 1) : cnt k 0 e = k := by
  rw [cnt_eq_sum, Fintype.sum_prod_type]
  have h1 : ∀ w : Fin 1 → Fin k, (∑ m : Finset (Fin 1), if G w m e then 1 else 0) = 1 := by
    intro w
    simp only [G_one_iff]
    interval_cases e <;> decide
  rw [Finset.sum_congr rfl (fun w _ => h1 w)]
  simp

/-! ### The Chebyshev closed form -/

open Polynomial in
theorem cnt_chebyshev (hk : 1 ≤ k) (L : ℕ) :
    (cnt k L 1 : ℚ) = k * (Chebyshev.U ℚ (L : ℤ)).eval (((k : ℚ) + 1) / 2) ∧
    (cnt k L 0 : ℚ) = k * ((Chebyshev.U ℚ ((L : ℤ) + 1)).eval (((k : ℚ) + 1) / 2) -
      k * (Chebyshev.U ℚ (L : ℤ)).eval (((k : ℚ) + 1) / 2)) := by
  induction L with
  | zero =>
    rw [cnt_zero 1 le_rfl, cnt_zero 0 (Nat.zero_le _)]
    simp only [Nat.cast_zero, zero_add, Chebyshev.U_zero, Chebyshev.U_one, eval_one, eval_mul,
      eval_X, eval_ofNat]
    constructor <;> ring
  | succ L ih =>
    obtain ⟨h1, h0⟩ := ih
    have hk' : ((k - 1 : ℕ) : ℚ) = (k : ℚ) - 1 := by rw [Nat.cast_sub hk, Nat.cast_one]
    have hU : (Chebyshev.U ℚ ((L : ℤ) + 1 + 1)).eval (((k : ℚ) + 1) / 2) =
        2 * (((k : ℚ) + 1) / 2) * (Chebyshev.U ℚ ((L : ℤ) + 1)).eval (((k : ℚ) + 1) / 2) -
          (Chebyshev.U ℚ (L : ℤ)).eval (((k : ℚ) + 1) / 2) := by
      rw [show (L : ℤ) + 1 + 1 = (L : ℤ) + 2 by ring, Chebyshev.U_add_two]
      simp only [eval_sub, eval_mul, eval_X, eval_ofNat]
    rw [cnt_succ_one, cnt_succ_zero]
    simp only [Nat.cast_add, Nat.cast_mul, hk', Nat.cast_one]
    rw [h1, h0, hU]
    constructor <;> ring

/-! ### The corrected identity -/

/-- A342167(m) = U(m, (m+2)/2), with `U` the Chebyshev polynomial of the second kind. -/
noncomputable def A342167 (m : ℕ) : ℚ :=
  (Polynomial.Chebyshev.U ℚ (m : ℤ)).eval (((m : ℚ) + 2) / 2)

-- A342167 (https://oeis.org/A342167, offset 0) begins 1, 3, 15, 115.
example : A342167 0 = 1 := by simp [A342167]
example : A342167 1 = 3 := by
  simp [A342167, Polynomial.Chebyshev.U_one]; norm_num
example : A342167 2 = 15 := by
  simp [A342167, Polynomial.Chebyshev.U_two]; norm_num

theorem A_eq_cnt (k L : ℕ) : A k (L + 1) = cnt k L 1 := by
  unfold A cnt
  congr 1
  exact Finset.filter_congr (fun p _ => V_iff_G p.1 p.2)

/-- Marked words of length `L+1` over `k ≥ 1` letters: `k * U(L, (k+1)/2)`. -/
theorem A_chebyshev (hk : 1 ≤ k) (L : ℕ) :
    (A k (L + 1) : ℚ) = k * (Polynomial.Chebyshev.U ℚ (L : ℤ)).eval (((k : ℚ) + 1) / 2) := by
  rw [A_eq_cnt]
  exact (cnt_chebyshev hk L).1

/-- **The corrected identity**: A384162(n) = n * A342167(n-1) for every n ≥ 1. -/
theorem claude_corrected (n : ℕ) (hn : 1 ≤ n) : (a n : ℚ) = n * A342167 (n - 1) := by
  obtain ⟨L, rfl⟩ : ∃ L, n = L + 1 := ⟨n - 1, by omega⟩
  rw [a_eq_A, A_chebyshev (k := L + 1) (by omega) L, A342167, Nat.add_sub_cancel]
  congr 2
  push_cast
  ring

end ClaudeCorrected

end MathsFactory.OeisA384162
