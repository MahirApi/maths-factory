import Mathlib
import MathsFactory.OeisA401248.Statement

/-!
# A401248: the first and the last 2-dense sublists of divisors are shortest ones

Helper file (claude-opus-5-5). Proof plan, from `problems/oeis-A401248/notes/claude.md`:

* A *gap start* is a divisor `g > 1` of `n` with `2 * x < g` for every smaller divisor `x`.
  The head of every sublist other than the first is a gap start (`claude_start`).
* A divisor `y` is *low* if every gap start is larger than `y`. The low divisors are exactly
  the members of the first sublist `F` (`claude_first_low`, `claude_low_first`).
* Key lemma: if `c` is a gap start and `d` is low, then `c * d ∣ n` (`claude_key`).
* Then `c * F` lies in the sublist that starts at `c` (`claude_shift`, `claude_fill`), so that
  sublist is at least as long as `F` (`claude_conj1`).
* `y ↦ n / y` maps the last sublist into `F` (`claude_last_mem_low`), so the last sublist is no
  longer than `F` (`claude_conj2`).
-/

namespace MathsFactory.OeisA401248

/-! ### General list facts -/

theorem claude_head_le {L : List ℕ} (hs : L.Pairwise (· < ·)) (h : L ≠ []) {x : ℕ}
    (hx : x ∈ L) : L.head h ≤ x := by
  cases L with
  | nil => exact absurd rfl h
  | cons c L' =>
    rcases List.mem_cons.1 hx with rfl | hx
    · exact le_rfl
    · exact le_of_lt (List.rel_of_pairwise_cons hs hx)

theorem claude_le_getLast {L : List ℕ} (hs : L.Pairwise (· < ·)) (h : L ≠ []) {x : ℕ}
    (hx : x ∈ L) : x ≤ L.getLast h := by
  have hL := List.dropLast_append_getLast h
  rw [← hL] at hs hx
  rw [List.pairwise_append] at hs
  rcases List.mem_append.1 hx with hx | hx
  · exact le_of_lt (hs.2.2 x hx _ (List.mem_singleton_self _))
  · exact le_of_eq (List.mem_singleton.1 hx)

/-- In an increasing list in which each term is at most twice the previous one, every term
above the minimum has a smaller term at least half as large. -/
theorem claude_chain_pred : ∀ {C : List ℕ}, C.IsChain (fun a b => b ≤ 2 * a) →
    C.Pairwise (· < ·) → ∀ {x g : ℕ}, x ∈ C → g ∈ C → x < g → ∃ a ∈ C, a < g ∧ g ≤ 2 * a
  | [], _, _, _, _, hx, _, _ => absurd hx List.not_mem_nil
  | [c], _, _, x, g, hx, hg, hxg => by
      simp only [List.mem_singleton] at hx hg
      omega
  | c :: d :: C', hc, hs, x, g, hx, hg, hxg => by
      rw [List.isChain_cons_cons] at hc
      have hs' := List.pairwise_cons.1 hs
      rcases List.mem_cons.1 hg with rfl | hg'
      · rcases List.mem_cons.1 hx with rfl | hx'
        · omega
        · have := hs'.1 x hx'
          omega
      · rcases List.mem_cons.1 hg' with rfl | hg''
        · exact ⟨c, by simp, hs'.1 _ (by simp), hc.1⟩
        · have hdg : d < g := List.rel_of_pairwise_cons hs'.2 hg''
          obtain ⟨a, ha, h1, h2⟩ := claude_chain_pred hc.2 hs'.2 (by simp) hg' hdg
          exact ⟨a, List.mem_cons_of_mem _ ha, h1, h2⟩

/-! ### The ordered divisors -/

theorem claude_dvd_of_mem_od {n d : ℕ} (h : d ∈ orderedDivisors n) : d ∣ n := by
  unfold orderedDivisors at h
  simpa using (List.mem_filter.1 h).2

theorem claude_mem_od {n d : ℕ} (hn : 1 ≤ n) : d ∈ orderedDivisors n ↔ d ∣ n := by
  refine ⟨claude_dvd_of_mem_od, fun h => ?_⟩
  have h1 := Nat.pos_of_dvd_of_pos h hn
  have h2 := Nat.le_of_dvd hn h
  unfold orderedDivisors
  simp only [List.mem_filter, List.mem_range'_1, decide_eq_true_eq]
  exact ⟨⟨by omega, by omega⟩, h⟩

theorem claude_od_sorted (n : ℕ) : (orderedDivisors n).Pairwise (· < ·) :=
  List.Pairwise.filter _ (List.pairwise_lt_range' (s := 1) (n := n))

theorem claude_flatten (n : ℕ) : (denseSublists n).flatten = orderedDivisors n :=
  List.flatten_splitBy _ _

/-! ### Facts about the sublists -/

theorem claude_ne_nil {n : ℕ} {C : List ℕ} (h : C ∈ denseSublists n) : C ≠ [] :=
  List.ne_nil_of_mem_splitBy h

theorem claude_block_chain {n : ℕ} {C : List ℕ} (h : C ∈ denseSublists n) :
    C.IsChain (fun a b => b ≤ 2 * a) :=
  (List.isChain_of_mem_splitBy h).imp (fun a b hab => by simpa using hab)

theorem claude_block_sorted {n : ℕ} {C : List ℕ} (h : C ∈ denseSublists n) :
    C.Pairwise (· < ·) := by
  have hs := List.sublist_flatten_of_mem h
  rw [claude_flatten] at hs
  exact (claude_od_sorted n).sublist hs

theorem claude_dvd_of_mem_block {n : ℕ} {C : List ℕ} (h : C ∈ denseSublists n) {y : ℕ}
    (hy : y ∈ C) : y ∣ n := by
  have := List.mem_flatten_of_mem h hy
  rw [claude_flatten] at this
  exact claude_dvd_of_mem_od this

theorem claude_decomp {n : ℕ} {A B : List (List ℕ)} {C : List ℕ}
    (hS : denseSublists n = A ++ C :: B) :
    orderedDivisors n = A.flatten ++ (C ++ B.flatten) := by
  have := claude_flatten n
  rw [hS, List.flatten_append, List.flatten_cons] at this
  exact this.symm

theorem claude_decomp_sorted {n : ℕ} {A B : List (List ℕ)} {C : List ℕ}
    (hS : denseSublists n = A ++ C :: B) :
    (∀ a ∈ A.flatten, ∀ b ∈ C, a < b) ∧ (∀ a ∈ A.flatten, ∀ b ∈ B.flatten, a < b) ∧
    (∀ b ∈ C, ∀ z ∈ B.flatten, b < z) ∧ C.Pairwise (· < ·) ∧
    A.flatten.Pairwise (· < ·) ∧ B.flatten.Pairwise (· < ·) := by
  have h := claude_od_sorted n
  rw [claude_decomp hS, List.pairwise_append, List.pairwise_append] at h
  obtain ⟨hA, ⟨hC, hB, hCB⟩, hAX⟩ := h
  exact ⟨fun a ha b hb => hAX a ha b (List.mem_append_left _ hb),
    fun a ha b hb => hAX a ha b (List.mem_append_right _ hb), hCB, hC, hA, hB⟩

theorem claude_decomp_mem {n : ℕ} (hn : 1 ≤ n) {A B : List (List ℕ)} {C : List ℕ}
    (hS : denseSublists n = A ++ C :: B) {y : ℕ} (hy : y ∣ n) :
    y ∈ A.flatten ∨ y ∈ C ∨ y ∈ B.flatten := by
  have h := (claude_mem_od hn).2 hy
  rw [claude_decomp hS] at h
  rcases List.mem_append.1 h with h | h
  · exact Or.inl h
  · rcases List.mem_append.1 h with h | h
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr h)

/-- A sublist contains every divisor that lies between two of its members. -/
theorem claude_conv {n : ℕ} (hn : 1 ≤ n) {C : List ℕ} (h : C ∈ denseSublists n)
    {x z y : ℕ} (hx : x ∈ C) (hz : z ∈ C) (hy : y ∣ n) (hxy : x ≤ y) (hyz : y ≤ z) :
    y ∈ C := by
  obtain ⟨A, B, hS⟩ := List.append_of_mem h
  obtain ⟨hAC, -, hCB, -, -, -⟩ := claude_decomp_sorted hS
  rcases claude_decomp_mem hn hS hy with h' | h' | h'
  · have := hAC y h' x hx
    omega
  · exact h'
  · have := hCB z hz y h'
    omega

/-- The last sublist contains every divisor above one of its members. -/
theorem claude_last_closed {n : ℕ} (hn : 1 ≤ n) {A : List (List ℕ)} {C : List ℕ}
    (hS : denseSublists n = A ++ [C]) {y z : ℕ} (hy : y ∈ C) (hz : z ∣ n) (hyz : y ≤ z) :
    z ∈ C := by
  obtain ⟨hAC, -, -, -, -, -⟩ := claude_decomp_sorted hS
  rcases claude_decomp_mem hn hS hz with h' | h' | h'
  · have := hAC z h' y hy
    omega
  · exact h'
  · simp at h'

/-! ### Gap starts -/

/-- `g` is a gap start: a divisor `g > 1` of `n` with `2 * x < g` for every smaller divisor `x`. -/
def claudeGap (n g : ℕ) : Prop :=
  g ∣ n ∧ 1 < g ∧ ∀ x, x ∣ n → x < g → 2 * x < g

/-- `y` is low: a divisor of `n` below every gap start. -/
def claudeLow (n y : ℕ) : Prop :=
  y ∣ n ∧ ∀ g, claudeGap n g → y < g

theorem claude_no_gap_in_block {n : ℕ} {C : List ℕ} (h : C ∈ denseSublists n) {x g : ℕ}
    (hx : x ∈ C) (hg : g ∈ C) (hxg : x < g) : ¬ claudeGap n g := by
  rintro ⟨-, -, hgap⟩
  obtain ⟨a, ha, h1, h2⟩ :=
    claude_chain_pred (claude_block_chain h) (claude_block_sorted h) hx hg hxg
  have := hgap a (claude_dvd_of_mem_block h ha) h1
  omega

/-- The head of every sublist after the first is a gap start. -/
theorem claude_start {n : ℕ} (hn : 1 ≤ n) {A B : List (List ℕ)} {C : List ℕ}
    (hS : denseSublists n = A ++ C :: B) (hA : A ≠ []) (hC : C ≠ []) :
    claudeGap n (C.head hC) := by
  obtain ⟨A', P, rfl⟩ : ∃ A' P, A = A' ++ [P] :=
    ⟨A.dropLast, A.getLast hA, (List.dropLast_append_getLast hA).symm⟩
  have hchain :=
    List.isChain_getLast_head_splitBy (fun a b => decide (b ≤ 2 * a)) (orderedDivisors n)
  have hS' : (orderedDivisors n).splitBy (fun a b => decide (b ≤ 2 * a)) =
      A' ++ P :: C :: B := by
    have h := hS
    unfold denseSublists at h
    rw [h]
    simp
  rw [hS', List.isChain_append_cons_cons] at hchain
  obtain ⟨hP, hC', hrel⟩ := hchain.2.1
  have hgap : 2 * P.getLast hP < C.head hC := by simpa using hrel
  obtain ⟨-, -, hCB, hCs, hAs, -⟩ := claude_decomp_sorted hS
  have hPmem : P.getLast hP ∈ (A' ++ [P]).flatten := by simp
  have hPdvd : P.getLast hP ∣ n := claude_dvd_of_mem_od (by
    rw [claude_decomp hS]
    exact List.mem_append_left _ hPmem)
  have hP0 : 0 < P.getLast hP := Nat.pos_of_dvd_of_pos hPdvd hn
  have hCmem : C.head hC ∈ C := List.head_mem hC
  refine ⟨claude_dvd_of_mem_od (by
    rw [claude_decomp hS]
    exact List.mem_append_right _ (List.mem_append_left _ hCmem)), by omega,
    fun x hx hxc => ?_⟩
  have hxP : x ≤ P.getLast hP := by
    rcases claude_decomp_mem hn hS hx with h | h | h
    · simp only [List.flatten_append, List.flatten_cons, List.flatten_nil,
        List.append_nil] at h hAs
      rw [List.pairwise_append] at hAs
      rcases List.mem_append.1 h with h | h
      · exact le_of_lt (hAs.2.2 x h _ (List.getLast_mem hP))
      · exact claude_le_getLast hAs.2.1 hP h
    · have := claude_head_le hCs hC h
      omega
    · have := hCB _ hCmem x h
      omega
  omega

/-- A divisor `y` at or above the head `c` of a sublist, with no gap start in `(c, y]`,
belongs to that sublist. -/
theorem claude_fill {n : ℕ} (hn : 1 ≤ n) {A B : List (List ℕ)} {C : List ℕ}
    (hS : denseSublists n = A ++ C :: B) (hC : C ≠ []) {y : ℕ} (hy : y ∣ n)
    (hcy : C.head hC ≤ y) (hgap : ∀ g, claudeGap n g → C.head hC < g → y < g) : y ∈ C := by
  obtain ⟨hAC, -, hCB, -, -, -⟩ := claude_decomp_sorted hS
  rcases claude_decomp_mem hn hS hy with h | h | h
  · have := hAC y h _ (List.head_mem hC)
    omega
  · exact h
  · exfalso
    cases B with
    | nil => simp at h
    | cons C' B' =>
      have hmem : C' ∈ denseSublists n := by
        rw [hS]
        simp
      have hC' : C' ≠ [] := claude_ne_nil hmem
      have hS2 : denseSublists n = (A ++ [C]) ++ C' :: B' := by
        rw [hS]
        simp
      have hg := claude_start hn hS2 (by simp) hC'
      have h1 : C.head hC < C'.head hC' :=
        hCB _ (List.head_mem hC) _ (by
          rw [List.flatten_cons]
          exact List.mem_append_left _ (List.head_mem hC'))
      have h2 : C'.head hC' ≤ y := by
        obtain ⟨-, -, hC'B', hC's, -, -⟩ := claude_decomp_sorted hS2
        rw [List.flatten_cons] at h
        rcases List.mem_append.1 h with h | h
        · exact claude_head_le hC's hC' h
        · exact le_of_lt (hC'B' _ (List.head_mem hC') _ h)
      have := hgap _ hg h1
      omega

/-! ### The first sublist is the set of low divisors -/

theorem claude_one_mem_first {n : ℕ} (hn : 1 ≤ n) {F : List ℕ} {B : List (List ℕ)}
    (hS : denseSublists n = F :: B) : 1 ∈ F := by
  have hS' : denseSublists n = [] ++ F :: B := hS
  obtain ⟨-, -, hCB, -, -, -⟩ := claude_decomp_sorted hS'
  have hF : F ∈ denseSublists n := by
    rw [hS]
    simp
  have hFne := claude_ne_nil hF
  rcases claude_decomp_mem hn hS' (one_dvd n) with h | h | h
  · simp at h
  · exact h
  · have := hCB _ (List.head_mem hFne) 1 h
    have := Nat.pos_of_dvd_of_pos (claude_dvd_of_mem_block hF (List.head_mem hFne)) hn
    omega

theorem claude_first_low {n : ℕ} (hn : 1 ≤ n) {F : List ℕ} {B : List (List ℕ)}
    (hS : denseSublists n = F :: B) {y : ℕ} (hy : y ∈ F) : claudeLow n y := by
  have hF : F ∈ denseSublists n := by
    rw [hS]
    simp
  refine ⟨claude_dvd_of_mem_block hF hy, fun g hg => ?_⟩
  by_contra hle
  push Not at hle
  have h1 := claude_one_mem_first hn hS
  have hgF : g ∈ F := claude_conv hn hF h1 hy hg.1 (by have := hg.2.1; omega) hle
  exact claude_no_gap_in_block hF h1 hgF hg.2.1 hg

theorem claude_low_first {n : ℕ} (hn : 1 ≤ n) {F : List ℕ} {B : List (List ℕ)}
    (hS : denseSublists n = F :: B) {y : ℕ} (hy : claudeLow n y) : y ∈ F := by
  have hS' : denseSublists n = [] ++ F :: B := hS
  have hF : F ∈ denseSublists n := by
    rw [hS]
    simp
  have hFne := claude_ne_nil hF
  have hhead : F.head hFne ≤ 1 :=
    claude_head_le (claude_block_sorted hF) hFne (claude_one_mem_first hn hS)
  have hy0 := Nat.pos_of_dvd_of_pos hy.1 hn
  exact claude_fill hn hS' hFne hy.1 (by omega) (fun g hg _ => hy.2 g hg)

/-! ### The key lemma -/

/-- If `c` is a gap start and `d` is low, then `c * d` divides `n`. -/
theorem claude_key {n : ℕ} (hn : 1 ≤ n) {c : ℕ} (hc : claudeGap n c) :
    ∀ d, claudeLow n d → c * d ∣ n := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
  intro hd
  by_contra hcd
  classical
  have hd0 : 0 < d := Nat.pos_of_dvd_of_pos hd.1 hn
  have hc0 : 0 < c := by
    have := hc.2.1
    omega
  have hp1 : Nat.gcd c d ≠ 1 := fun h => hcd (Nat.Coprime.mul_dvd_of_dvd_of_dvd h hc.1 hd.1)
  have hp0 : 0 < Nat.gcd c d := Nat.gcd_pos_of_pos_right c hd0
  have hpd : Nat.gcd c d ∣ d := Nat.gcd_dvd_right c d
  have hpc : Nat.gcd c d ∣ c := Nat.gcd_dvd_left c d
  have hpn : Nat.gcd c d ∣ n := hpd.trans hd.1
  have hple : Nat.gcd c d ≤ d := Nat.le_of_dvd hd0 hpd
  -- f: the largest divisor of n below p = gcd c d
  have hf : Nat.findGreatest (fun x => x ∣ n ∧ x < Nat.gcd c d) n ∣ n ∧
      Nat.findGreatest (fun x => x ∣ n ∧ x < Nat.gcd c d) n < Nat.gcd c d :=
    Nat.findGreatest_spec (P := fun x => x ∣ n ∧ x < Nat.gcd c d) hn ⟨one_dvd n, by omega⟩
  have hfmax : ∀ x, x ∣ n → x < Nat.gcd c d →
      x ≤ Nat.findGreatest (fun x => x ∣ n ∧ x < Nat.gcd c d) n :=
    fun x hx hxp => Nat.le_findGreatest (Nat.le_of_dvd (by omega) hx) ⟨hx, hxp⟩
  generalize Nat.findGreatest (fun x => x ∣ n ∧ x < Nat.gcd c d) n = f at hf hfmax
  generalize Nat.gcd c d = p at hp1 hp0 hpd hpc hpn hple hf hfmax
  have hp2f : p ≤ 2 * f := by
    by_contra h
    push Not at h
    have hgp : claudeGap n p :=
      ⟨hpn, by omega, fun x hx hxp => by
        have := hfmax x hx hxp
        omega⟩
    have := hd.2 p hgp
    omega
  have hflow : claudeLow n f := ⟨hf.1, fun g hg => by
    have := hd.2 g hg
    omega⟩
  have hcf : c * f ∣ n := ih f (by omega) hflow
  obtain ⟨c', hc'⟩ := hpc
  have hc'0 : 0 < c' := Nat.pos_of_ne_zero (fun h => by
    rw [h, Nat.mul_zero] at hc'
    omega)
  have hx : c' * f ∣ n := (Dvd.intro_left p (by rw [hc']; ring)).trans hcf
  have hlt : c' * f < c := by
    rw [hc']
    nlinarith
  have := hc.2.2 (c' * f) hx hlt
  rw [hc'] at this
  nlinarith

/-- If `c` is a gap start and `y` is low, there is no gap start in `(c, c * y]`. -/
theorem claude_shift {n : ℕ} (hn : 1 ≤ n) {c : ℕ} (hc : claudeGap n c) {y : ℕ}
    (hy : claudeLow n y) : ∀ g, claudeGap n g → c < g → c * y < g := by
  intro g hg hcg
  by_contra hle
  push Not at hle
  classical
  have hP1 : claudeLow n 1 ∧ c * 1 < g := ⟨⟨one_dvd n, fun g' hg' => hg'.2.1⟩, by omega⟩
  have hf : claudeLow n (Nat.findGreatest (fun x => claudeLow n x ∧ c * x < g) n) ∧
      c * Nat.findGreatest (fun x => claudeLow n x ∧ c * x < g) n < g :=
    Nat.findGreatest_spec (P := fun x => claudeLow n x ∧ c * x < g) hn hP1
  have hfmax : ∀ x, x ≤ n → claudeLow n x ∧ c * x < g →
      x ≤ Nat.findGreatest (fun x => claudeLow n x ∧ c * x < g) n :=
    fun x hx hPx => Nat.le_findGreatest hx hPx
  generalize Nat.findGreatest (fun x => claudeLow n x ∧ c * x < g) n = f at hf hfmax
  have hfy : f < y := by
    by_contra h
    push Not at h
    have : c * y ≤ c * f := Nat.mul_le_mul_left c h
    have := hf.2
    omega
  have hex : ∃ x, x ∣ n ∧ f < x := ⟨y, hy.1, hfy⟩
  have hf' : Nat.find hex ∣ n ∧ f < Nat.find hex := Nat.find_spec hex
  have hf'min : ∀ x, x ∣ n → f < x → Nat.find hex ≤ x :=
    fun x hx hfx => Nat.find_min' hex ⟨hx, hfx⟩
  generalize Nat.find hex = f' at hf' hf'min
  have hf'y : f' ≤ y := hf'min y hy.1 hfy
  have hf'low : claudeLow n f' := ⟨hf'.1, fun g' hg' => by
    have := hy.2 g' hg'
    omega⟩
  have hgf' : g ≤ c * f' := by
    by_contra h
    push Not at h
    have := hfmax f' (Nat.le_of_dvd (by omega) hf'.1) ⟨hf'low, h⟩
    omega
  have hf0 : 0 < f := Nat.pos_of_dvd_of_pos hf.1.1 hn
  have hf'2 : f' ≤ 2 * f := by
    by_contra h
    push Not at h
    have hgap' : claudeGap n f' := ⟨hf'.1, by omega, fun x hx hxf' => by
      have : x ≤ f := by
        by_contra h'
        push Not at h'
        have := hf'min x hx h'
        omega
      omega⟩
    have := hf'low.2 f' hgap'
    omega
  have hcf : c * f ∣ n := claude_key hn hc f hf.1
  have h3 := hg.2.2 (c * f) hcf hf.2
  have h4 : c * f' ≤ c * (2 * f) := Nat.mul_le_mul_left c hf'2
  have h5 : c * (2 * f) = 2 * (c * f) := by ring
  omega

/-! ### Conjecture 1 -/

theorem claude_conj1 {n : ℕ} (hn : 1 ≤ n) {F : List ℕ} {B : List (List ℕ)}
    (hS : denseSublists n = F :: B) {C : List ℕ} (hC : C ∈ denseSublists n) :
    F.length ≤ C.length := by
  obtain ⟨A, B', hS2⟩ := List.append_of_mem hC
  cases A with
  | nil =>
    have hFC : F = C := by
      rw [hS] at hS2
      simp only [List.nil_append, List.cons.injEq] at hS2
      exact hS2.1
    rw [hFC]
  | cons A0 A' =>
    have hCne := claude_ne_nil hC
    have hc := claude_start hn hS2 (List.cons_ne_nil _ _) hCne
    have hc0 : 0 < C.head hCne := by
      have := hc.2.1
      omega
    have hFs : F.Pairwise (· < ·) := claude_block_sorted (by rw [hS]; simp)
    have hsub : F.map (fun y => C.head hCne * y) ⊆ C := by
      intro z hz
      obtain ⟨y, hyF, rfl⟩ := List.mem_map.1 hz
      have hy := claude_first_low hn hS hyF
      have hy0 : 0 < y := Nat.pos_of_dvd_of_pos hy.1 hn
      exact claude_fill hn hS2 hCne (claude_key hn hc y hy) (by nlinarith)
        (claude_shift hn hc hy)
    have hnd : (F.map (fun y => C.head hCne * y)).Nodup := by
      apply List.Nodup.map (fun a b hab => Nat.eq_of_mul_eq_mul_left hc0 hab)
      exact hFs.imp (fun h => ne_of_lt h)
    have := List.Nodup.length_le_of_subset hnd hsub
    simpa using this

/-! ### Conjecture 2 -/

theorem claude_last_mem_low {n : ℕ} (hn : 1 ≤ n) {A : List (List ℕ)} {L : List ℕ}
    (hS : denseSublists n = A ++ [L]) {y : ℕ} (hy : y ∈ L) : claudeLow n (n / y) := by
  have hL : L ∈ denseSublists n := by
    rw [hS]
    simp
  have hyn : y ∣ n := claude_dvd_of_mem_block hL hy
  have hy0 : 0 < y := Nat.pos_of_dvd_of_pos hyn hn
  have hall : ∀ g, claudeGap n g → g ≤ y := by
    intro g hg
    by_contra h
    push Not at h
    have hgL := claude_last_closed hn hS hy hg.1 h.le
    exact claude_no_gap_in_block hL hy hgL h hg
  refine ⟨Nat.div_dvd_of_dvd hyn, fun g hg => ?_⟩
  by_contra hle
  push Not at hle
  classical
  have hb : Nat.findGreatest (fun x => x ∣ n ∧ x < g) n ∣ n ∧
      Nat.findGreatest (fun x => x ∣ n ∧ x < g) n < g :=
    Nat.findGreatest_spec (P := fun x => x ∣ n ∧ x < g) hn ⟨one_dvd n, hg.2.1⟩
  have hbmax : ∀ x, x ∣ n → x < g → x ≤ Nat.findGreatest (fun x => x ∣ n ∧ x < g) n :=
    fun x hx hxg => Nat.le_findGreatest (Nat.le_of_dvd (by omega) hx) ⟨hx, hxg⟩
  generalize Nat.findGreatest (fun x => x ∣ n ∧ x < g) n = b at hb hbmax
  have hb0 : 0 < b := Nat.pos_of_dvd_of_pos hb.1 hn
  have h2b : 2 * b < g := hg.2.2 b hb.1 hb.2
  obtain ⟨q, hq⟩ := hyn
  obtain ⟨h, hh⟩ := hb.1
  have hnq : n / y = q := by
    rw [hq]
    exact Nat.mul_div_cancel_left q hy0
  rw [hnq] at hle
  have hyh : y < h := by
    by_contra hcon
    push Not at hcon
    nlinarith [mul_le_mul_of_nonneg_left hcon (Nat.zero_le b),
      mul_lt_mul_of_pos_right hb.2 hy0, mul_le_mul_of_nonneg_right hle (Nat.zero_le y)]
  have hgap_h : claudeGap n h := by
    refine ⟨Dvd.intro_left b hh.symm, by omega, fun x hx hxh => ?_⟩
    obtain ⟨x', hx'⟩ := hx
    have hx0 : 0 < x := Nat.pos_of_ne_zero (by
      rintro rfl
      simp at hx'
      omega)
    have hbx' : b < x' := by
      by_contra hcon
      push Not at hcon
      nlinarith [mul_le_mul_of_nonneg_left hcon (Nat.zero_le x),
        mul_lt_mul_of_pos_right hxh hb0]
    have hgx' : g ≤ x' := by
      by_contra hcon
      push Not at hcon
      have := hbmax x' (Dvd.intro_left x hx'.symm) hcon
      omega
    nlinarith [mul_le_mul_of_nonneg_left hgx' (Nat.zero_le x),
      mul_lt_mul_of_pos_left h2b hx0]
  have := hall h hgap_h
  omega

theorem claude_conj2 {n : ℕ} (hn : 1 ≤ n) {A : List (List ℕ)} {L : List ℕ}
    (hS : denseSublists n = A ++ [L]) {F : List ℕ} {B : List (List ℕ)}
    (hS1 : denseSublists n = F :: B) : L.length ≤ F.length := by
  have hL : L ∈ denseSublists n := by
    rw [hS]
    simp
  have hsub : L.map (fun y => n / y) ⊆ F := by
    intro z hz
    obtain ⟨y, hy, rfl⟩ := List.mem_map.1 hz
    exact claude_low_first hn hS1 (claude_last_mem_low hn hS hy)
  have hnd : (L.map (fun y => n / y)).Nodup := by
    apply List.Nodup.map_on
    · intro a ha b hb hab
      have ha' := claude_dvd_of_mem_block hL ha
      have hb' := claude_dvd_of_mem_block hL hb
      have hn0 : n ≠ 0 := by omega
      calc a = n / (n / a) := (Nat.div_div_self ha' hn0).symm
        _ = n / (n / b) := by rw [hab]
        _ = b := Nat.div_div_self hb' hn0
    · exact (claude_block_sorted hL).imp (fun h => ne_of_lt h)
  have := List.Nodup.length_le_of_subset hnd hsub
  simpa using this

/-! ### The claim -/

theorem claude_main : Claim := by
  intro n hn
  have hne : orderedDivisors n ≠ [] := List.ne_nil_of_mem ((claude_mem_od hn).2 (one_dvd n))
  have hSne : denseSublists n ≠ [] := List.splitBy_ne_nil.2 hne
  obtain ⟨F, B, hS⟩ : ∃ F B, denseSublists n = F :: B := by
    cases h : denseSublists n with
    | nil => exact absurd h hSne
    | cons F B => exact ⟨F, B, rfl⟩
  obtain ⟨A, L, hS2⟩ : ∃ A L, denseSublists n = A ++ [L] :=
    ⟨(denseSublists n).dropLast, (denseSublists n).getLast hSne,
      (List.dropLast_append_getLast hSne).symm⟩
  have hmin : A401248 n = F.length := by
    have : ((denseSublists n).map List.length).min? = some F.length := by
      rw [List.min?_eq_some_iff]
      refine ⟨List.mem_map.2 ⟨F, by rw [hS]; simp, rfl⟩, ?_⟩
      intro b hb
      obtain ⟨C, hC, rfl⟩ := List.mem_map.1 hb
      exact claude_conj1 hn hS hC
    unfold A401248
    rw [this]
    rfl
  have h1 : A384222 n 1 = F.length := by
    unfold A384222
    rw [hS]
    rfl
  have hlast : A384222 n (numSublists n) = L.length := by
    unfold A384222 numSublists
    rw [hS2]
    simp
  have hFL : F.length = L.length := by
    have hL : L ∈ denseSublists n := by
      rw [hS2]
      simp
    exact le_antisymm (claude_conj1 hn hS hL) (claude_conj2 hn hS2 hS)
  exact ⟨by rw [hmin, h1], by rw [hmin, hlast, hFL]⟩

end MathsFactory.OeisA401248
