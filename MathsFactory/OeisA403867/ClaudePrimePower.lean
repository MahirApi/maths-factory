import Mathlib
import MathsFactory.OeisA403867.Statement

/-!
Partial result for OEIS A403867 (claude family helper file).

`least_missing_not_prime_power`: if every positive integer below a prime power `p ^ k`
(`k ≥ 1`) appears in the sequence, then `p ^ k` appears too. So the least positive integer
that never appears (if there is one) is not a prime power.

Idea: the list always starts `1, y, ...`, and each pass first inserts
`least used [1, y]` right after the leading `1`. Once all numbers below `m = p ^ k` are used
and `m` never appears, `m` would be the least valid choice next to `1` unless `p ∣ y` (the
head values eventually exceed `m + 1`). So two consecutive head values are both divisible
by `p`, but each head value is coprime to the one before it.
-/

namespace MathsFactory.OeisA403867

/-- Numbers already used stay used through a pass. -/
theorem pass_used_sub : ∀ (L used : List ℕ) (a : ℕ), a ∈ used → a ∈ (pass used L).2
  | [], used, a, h => by simpa [pass] using h
  | [x], used, a, h => by simp [pass, h]
  | x :: y :: rest, used, a, h => by
      simp only [pass]
      exact pass_used_sub (y :: rest) _ a (List.mem_append_left _ h)

/-- A pass keeps the first element of the list in front. -/
theorem pass_head (y : ℕ) (rest used : List ℕ) : ∃ r, (pass used (y :: rest)).1 = y :: r := by
  cases rest with
  | nil => exact ⟨[least used [y]], by simp [pass]⟩
  | cons z rest =>
      exact ⟨least used [y, z] :: (pass (used ++ [least used [y, z]]) (z :: rest)).1,
        by simp [pass]⟩

theorem used_mono_succ (t : ℕ) (a : ℕ) (h : a ∈ (state t).2) : a ∈ (state (t + 1)).2 :=
  pass_used_sub _ _ a h

theorem used_mono {s t : ℕ} (hst : s ≤ t) (a : ℕ) (h : a ∈ (state s).2) :
    a ∈ (state t).2 := by
  induction t, hst using Nat.le_induction with
  | base => exact h
  | succ n _ ih => exact used_mono_succ n a ih

theorem least_valid (used nbrs : List ℕ) (hpos : ∀ a ∈ nbrs, 0 < a) :
    Valid used nbrs (least used nbrs) := by
  have hex := exists_valid used nbrs hpos
  unfold least
  split
  · rename_i h; exact Nat.find_spec h
  · rename_i h; exact absurd hex h

theorem least_le {used nbrs : List ℕ} {v : ℕ} (hv : Valid used nbrs v) :
    least used nbrs ≤ v := by
  unfold least
  split
  · rename_i h; exact Nat.find_min' h hv
  · rename_i h; exact absurd ⟨v, hv⟩ h

/-- One pass in front of the list: `1, y, ...` becomes `1, least used [1, y], y, ...`. -/
theorem step (t y : ℕ) (r : List ℕ) (h : (state t).1 = 1 :: y :: r) :
    ∃ r', (state (t + 1)).1 = 1 :: least (state t).2 [1, y] :: y :: r' ∧
      least (state t).2 [1, y] ∈ (state (t + 1)).2 := by
  have e : state (t + 1) = pass (state t).2 (state t).1 := rfl
  obtain ⟨r', hr'⟩ := pass_head y r ((state t).2 ++ [least (state t).2 [1, y]])
  refine ⟨r', ?_, ?_⟩
  · rw [e, h]
    simp only [pass]
    rw [hr']
  · rw [e, h]
    simp only [pass]
    exact pass_used_sub _ _ _ (by simp)

/-- After at least one pass the list is `1, y, ...` with `y` positive. -/
theorem head_shape (t : ℕ) : ∃ y r, (state (t + 1)).1 = 1 :: y :: r ∧ 0 < y := by
  induction t with
  | zero => exact ⟨3, [], by rw [state_one], by norm_num⟩
  | succ n ih =>
      obtain ⟨y, r, h, hy⟩ := ih
      obtain ⟨r', h', -⟩ := step (n + 1) y r h
      refine ⟨_, _, h', ?_⟩
      exact (least_valid _ _ (by simp [hy])).1

/-- Any finite initial range of numbers that ever appear has all appeared by some time. -/
theorem eventually_all (n : ℕ) :
    ∃ T, ∀ w < n, (∃ t, w ∈ (state t).2) → w ∈ (state T).2 := by
  induction n with
  | zero => exact ⟨0, fun w hw => absurd hw (Nat.not_lt_zero w)⟩
  | succ n ih =>
      obtain ⟨T, hT⟩ := ih
      by_cases hn : ∃ t, n ∈ (state t).2
      · obtain ⟨t0, ht0⟩ := hn
        refine ⟨max T t0, fun w hw hex => ?_⟩
        rcases Nat.lt_succ_iff_lt_or_eq.mp hw with hlt | heq
        · exact used_mono (le_max_left _ _) w (hT w hlt hex)
        · subst heq; exact used_mono (le_max_right _ _) w ht0
      · refine ⟨T, fun w hw hex => ?_⟩
        rcases Nat.lt_succ_iff_lt_or_eq.mp hw with hlt | heq
        · exact hT w hlt hex
        · subst heq; exact absurd hex hn

/-- If all numbers below `m ≥ 3` are used, `m` is unused, the head `y` is at least `m + 2`
and the next head value is not `m`, then `y` shares a factor with `m`. -/
theorem not_coprime_head (used : List ℕ) (m y : ℕ) (hm : 3 ≤ m) (hy : m + 2 ≤ y)
    (hsmall : ∀ w, 0 < w → w < m → w ∈ used) (hnot : m ∉ used)
    (hnext : least used [1, y] ≠ m) : ¬ Nat.Coprime m y := by
  intro hcop
  have hvalid : Valid used [1, y] m := by
    refine ⟨by omega, hnot, ?_⟩
    intro a ha
    simp only [List.mem_cons, List.not_mem_nil, or_false] at ha
    rcases ha with ha | ha
    · rw [ha]
      refine ⟨Nat.coprime_one_right m, ?_⟩
      have : (3 : ℤ) ≤ (m : ℤ) := by exact_mod_cast hm
      rw [abs_of_pos (by push_cast; linarith)]
      push_cast; linarith
    · rw [ha]
      refine ⟨hcop, ?_⟩
      have : (m : ℤ) + 2 ≤ (y : ℤ) := by exact_mod_cast hy
      rw [abs_of_neg (by linarith)]
      linarith
  have hle := least_le hvalid
  have hl := least_valid used [1, y] (by simp; omega)
  have hge : m ≤ least used [1, y] := by
    by_contra hlt
    push_neg at hlt
    exact hl.2.1 (hsmall _ hl.1 hlt)
  exact hnext (le_antisymm hle hge)

/-- **Partial result.** If every positive integer below the prime power `p ^ k` (`k ≥ 1`)
appears in A403867, then `p ^ k` appears as well. Hence the least positive integer missing
from A403867, if any, is not a prime power. -/
theorem least_missing_not_prime_power (p k : ℕ) (hp : p.Prime) (hk : 0 < k)
    (hsmall : ∀ w, 0 < w → w < p ^ k → ∃ t, w ∈ (state t).2) :
    ∃ t, p ^ k ∈ (state t).2 := by
  by_contra hnone
  push_neg at hnone
  set m := p ^ k with hm_def
  have hm2 : 2 ≤ m := by
    have h1 : p ≤ p ^ k := Nat.le_self_pow (by omega) p
    have h2 := hp.two_le
    omega
  -- `m = 2` appears at the third iteration.
  have hm3 : 3 ≤ m := by
    by_contra hlt
    have h2 : m = 2 := by omega
    apply hnone 3
    rw [h2, state_three]
    simp
  obtain ⟨T, hT⟩ := eventually_all (m + 2)
  have hsmallT : ∀ w, 0 < w → w < m → w ∈ (state T).2 := fun w hw hwm =>
    hT w (by omega) (hsmall w hw hwm)
  -- A fresh head value chosen after time `T` exceeds `m + 1`.
  have big : ∀ s, T ≤ s → ∀ v, v ∉ (state s).2 → v ∈ (state (s + 1)).2 → m + 2 ≤ v := by
    intro s hs v hv hv'
    by_contra hlt
    push_neg at hlt
    exact hv (used_mono hs v (hT v hlt ⟨s + 1, hv'⟩))
  -- The list at time `T + 1`.
  obtain ⟨y0, r0, h0, hy0⟩ := head_shape T
  set y1 := least (state (T + 1)).2 [1, y0] with hy1_def
  obtain ⟨r1, h1, hy1mem⟩ := step (T + 1) y0 r0 h0
  have hv1 := least_valid (state (T + 1)).2 [1, y0] (by simp [hy0])
  have hy1pos : 0 < y1 := hv1.1
  set y2 := least (state (T + 2)).2 [1, y1] with hy2_def
  obtain ⟨r2, h2, hy2mem⟩ := step (T + 2) y1 (y0 :: r1) h1
  have hv2 := least_valid (state (T + 2)).2 [1, y1] (by simp [hy1pos])
  have hy2pos : 0 < y2 := hv2.1
  obtain ⟨r3, -, hy3mem⟩ := step (T + 3) y2 (y1 :: y0 :: r1) h2
  have hy1big : m + 2 ≤ y1 := big (T + 1) (by omega) y1 hv1.2.1 hy1mem
  have hy2big : m + 2 ≤ y2 := big (T + 2) (by omega) y2 hv2.2.1 hy2mem
  have hnc1 : ¬ Nat.Coprime m y1 :=
    not_coprime_head _ m y1 hm3 hy1big
      (fun w hw hwm => used_mono (by omega) w (hsmallT w hw hwm)) (hnone _)
      (fun h => hnone (T + 3) (h ▸ hy2mem))
  have hnc2 : ¬ Nat.Coprime m y2 :=
    not_coprime_head _ m y2 hm3 hy2big
      (fun w hw hwm => used_mono (by omega) w (hsmallT w hw hwm)) (hnone _)
      (fun h => hnone (T + 4) (h ▸ hy3mem))
  have hd1 : p ∣ y1 := by
    by_contra hnd
    exact hnc1 (Nat.Coprime.pow_left k ((Nat.Prime.coprime_iff_not_dvd hp).mpr hnd))
  have hd2 : p ∣ y2 := by
    by_contra hnd
    exact hnc2 (Nat.Coprime.pow_left k ((Nat.Prime.coprime_iff_not_dvd hp).mpr hnd))
  -- But `y2` is coprime to its neighbour `y1`.
  have hcop : Nat.Coprime y2 y1 := (hv2.2.2 y1 (by simp)).1
  have hdg : p ∣ Nat.gcd y2 y1 := Nat.dvd_gcd hd2 hd1
  rw [hcop] at hdg
  exact hp.one_lt.ne' (Nat.dvd_one.mp hdg)

end MathsFactory.OeisA403867
