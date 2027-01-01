import Mathlib
import MathsFactory.OeisA400369.ClaudeCert

/-!
# OEIS A400369: the arithmetic covering lemma (claude)

`Good J r`: `r = C(A,2) + C(B,2) + c` with `A ≤ J`, `c ≤ A`, `c ≤ B`, `A + B ≤ J + c`
(the triangle counts of family B, minus `C(J,3)`).

Main result `good_all`: every `1 ≤ r ≤ C(J,2)` is `Good J r`, except six pairs
`(J, C(J,2) - r)` flagged by `isExc`.

* `top_large`: the top window `r = C(J,2) - D`, `D ≤ J - 2`, for `J ≥ 71`, by an explicit
  rule (no search).
* `top_small`: the same for `J ≤ 70`, from the certificate `certRows`, checked by `decide`.
-/

namespace MathsFactory.OeisA400369

/-- Family-B representability. -/
def Good (J r : ℕ) : Prop :=
  ∃ A B c : ℕ, A ≤ J ∧ c ≤ A ∧ c ≤ B ∧ A + B ≤ J + c ∧ r = A.choose 2 + B.choose 2 + c

lemma Good.mono {J J' r : ℕ} (h : Good J r) (hJ : J ≤ J') : Good J' r := by
  obtain ⟨A, B, c, h1, h2, h3, h4, h5⟩ := h
  exact ⟨A, B, c, by omega, h2, h3, by omega, h5⟩

lemma key2 (n : ℕ) : 2 * n.choose 2 + n = n * n := by
  induction n with
  | zero => simp
  | succ m ih =>
    rw [Nat.choose_succ_succ', Nat.choose_one_right]
    nlinarith [ih]

/-! ## The finite part: a checked certificate -/

/-- The six exceptional pairs `(J, D)`. -/
def isExc (J D : ℕ) : Bool :=
  (J == 9 && D == 4) || (J == 10 && D == 1) || (J == 11 && D == 3) || (J == 15 && D == 2) ||
  (J == 19 && D == 10) || (J == 21 && D == 7)

def entryOK (J D : ℕ) (w : ℕ × ℕ × ℕ) : Bool :=
  Nat.ble w.1 J && Nat.ble w.2.2 w.1 && Nat.ble w.2.2 w.2.1 &&
    Nat.ble (w.1 + w.2.1) (J + w.2.2) &&
    (w.1 * (w.1 - 1) / 2 + w.2.1 * (w.2.1 - 1) / 2 + w.2.2 + D == J * (J - 1) / 2)

def rowOK (J : ℕ) : ℕ → List (ℕ × ℕ × ℕ) → Bool
  | _, [] => true
  | D, w :: ws => (isExc J D || entryOK J D w) && rowOK J (D + 1) ws

def allOK : ℕ → List (List (ℕ × ℕ × ℕ)) → Bool
  | _, [] => true
  | J, row :: rows => (row.length == J - 1) && rowOK J 0 row && allOK (J + 1) rows

lemma entryOK_sound {J D : ℕ} {w : ℕ × ℕ × ℕ} (h : entryOK J D w = true) :
    Good J (J.choose 2 - D) := by
  obtain ⟨A, B, c⟩ := w
  simp only [entryOK, Bool.and_eq_true, Nat.ble_eq, beq_iff_eq] at h
  obtain ⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩ := h
  refine ⟨A, B, c, h1, h2, h3, h4, ?_⟩
  rw [Nat.choose_two_right, Nat.choose_two_right, Nat.choose_two_right]
  omega

lemma rowOK_sound (J : ℕ) : ∀ (ws : List (ℕ × ℕ × ℕ)) (D0 : ℕ), rowOK J D0 ws = true →
    ∀ k, k < ws.length → isExc J (D0 + k) = true ∨ Good J (J.choose 2 - (D0 + k)) := by
  intro ws
  induction ws with
  | nil => intro D0 _ k hk; simp at hk
  | cons w ws ih =>
    intro D0 h k hk
    simp only [rowOK, Bool.and_eq_true, Bool.or_eq_true] at h
    obtain ⟨h1, h2⟩ := h
    rcases k with _ | k
    · rcases h1 with h1 | h1
      · exact Or.inl h1
      · exact Or.inr (entryOK_sound h1)
    · have := ih (D0 + 1) h2 k (by simp at hk; omega)
      rw [show D0 + 1 + k = D0 + (k + 1) by omega] at this
      exact this

lemma allOK_sound : ∀ (rows : List (List (ℕ × ℕ × ℕ))) (J0 : ℕ), allOK J0 rows = true →
    ∀ m, m < rows.length → ∀ D, D + 2 ≤ J0 + m →
      isExc (J0 + m) D = true ∨ Good (J0 + m) ((J0 + m).choose 2 - D) := by
  intro rows
  induction rows with
  | nil => intro J0 _ m hm; simp at hm
  | cons row rows ih =>
    intro J0 h m hm D hD
    simp only [allOK, Bool.and_eq_true, beq_iff_eq] at h
    obtain ⟨⟨hlen, hrow⟩, hrest⟩ := h
    rcases m with _ | m
    · have := rowOK_sound J0 row 0 hrow D (by omega)
      simpa using this
    · have := ih (J0 + 1) hrest m (by simp at hm; omega) D (by omega)
      rw [show J0 + 1 + m = J0 + (m + 1) by omega] at this
      exact this

theorem certRows_ok : allOK 0 certRows = true := by decide +kernel

theorem certRows_length : certRows.length = 71 := by decide +kernel

theorem top_small (J D : ℕ) (hJ : J ≤ 70) (hD : D + 2 ≤ J) :
    isExc J D = true ∨ Good J (J.choose 2 - D) := by
  have := allOK_sound certRows 0 certRows_ok J (by rw [certRows_length]; omega) D (by omega)
  simpa using this

/-! ## The analytic part -/

lemma exists_floor (f : ℕ → ℕ) (h0 : f 0 = 0) (hf : ∀ n, n < f (n + 1)) (x : ℕ) :
    ∃ s, f s ≤ x ∧ x < f (s + 1) := by
  classical
  have hex : ∃ s, x < f (s + 1) := ⟨x, hf x⟩
  refine ⟨Nat.find hex, ?_, Nat.find_spec hex⟩
  rcases h : Nat.find hex with _ | k
  · simp [h0]
  · have := Nat.find_min hex (show k < Nat.find hex by omega)
    exact Nat.le_of_not_lt this

/-- Values `i^2 + c` with `i ≤ I`, `c + i ≤ K` cover `[0, I^2 + K - I]` when `3I ≤ K`. -/
lemma cover_sq (x K I : ℕ) (hI : 3 * I ≤ K) (hx : x + I ≤ I * I + K) :
    ∃ i c, i ≤ I ∧ c + i ≤ K ∧ x = i * i + c := by
  obtain ⟨s, hs1, hs2⟩ := exists_floor (fun s => s * s) (by simp) (fun n => by nlinarith) x
  by_cases h : s ≤ I
  · refine ⟨s, x - s * s, h, ?_, by omega⟩
    have : (s + 1) * (s + 1) = s * s + 2 * s + 1 := by ring
    omega
  · have hIs : I * I ≤ s * s := Nat.mul_le_mul (by omega) (by omega)
    refine ⟨I, x - I * I, le_rfl, ?_, by omega⟩
    omega

/-- Values `i(i+1) + c` with `i ≤ I`, `c + i + 1 ≤ K` cover `[0, I^2 + K - 1]` when
`3I ≤ K + 1`. -/
lemma cover_pr (x K I : ℕ) (hI : 3 * I ≤ K + 1) (hx : x + 1 ≤ I * I + K) :
    ∃ i c, i ≤ I ∧ c + i + 1 ≤ K ∧ x = i * (i + 1) + c := by
  obtain ⟨s, hs1, hs2⟩ :=
    exists_floor (fun s => s * (s + 1)) (by simp) (fun n => by nlinarith) x
  by_cases h : s < I
  · refine ⟨s, x - s * (s + 1), h.le, ?_, by omega⟩
    have : (s + 1) * (s + 1 + 1) = s * (s + 1) + 2 * s + 2 := by ring
    omega
  · have hIs : I * (I + 1) ≤ s * (s + 1) := Nat.mul_le_mul (by omega) (by omega)
    refine ⟨I, x - I * (I + 1), le_rfl, ?_, by omega⟩
    have : I * (I + 1) = I * I + I := by ring
    omega

/-- The top window for `J ≥ 71`. -/
theorem top_large (J D : ℕ) (hJ : 71 ≤ J) (hD : D + 2 ≤ J) : Good J (J.choose 2 - D) := by
  have hT := key2 J
  set T := J.choose 2 with hTdef
  have hTD : D ≤ T := by nlinarith
  obtain ⟨r, hr⟩ : ∃ r, r + D = T := ⟨T - D, by omega⟩
  rw [show T - D = r by omega]
  obtain ⟨a, ha1, ha2⟩ :=
    exists_floor (fun s => s * s + s) (by simp) (fun n => by nlinarith) (r + J)
  -- 7a ≤ 5J
  have h7 : 7 * a ≤ 5 * J := by
    by_contra hc
    have hc' : 5 * J + 1 ≤ 7 * a := by omega
    nlinarith [Nat.mul_le_mul hc' hc']
  -- J ≤ 2a
  have h2a : J ≤ 2 * a := by
    by_contra hc
    have hc' : 2 * a + 2 ≤ J + 1 := by omega
    have hc'' : 2 * a + 4 ≤ J + 3 := by omega
    nlinarith [Nat.mul_le_mul hc' hc'']
  obtain ⟨u, hu⟩ : ∃ u, a + u = J := ⟨J - a, by omega⟩
  set I := u / 3 with hIdef
  have hI1 : 3 * I ≤ u := by omega
  have hI2 : u < 3 * I + 3 := by omega
  have hI7 : 7 ≤ I := by omega
  have hII : 7 * I ≤ I * I := Nat.mul_le_mul_right I hI7
  have hmain : a + I ≤ I * I + u := by omega
  obtain ⟨y, hy⟩ : ∃ y, a * a + a + y = r + J := ⟨r + J - (a * a + a), by omega⟩
  have hy2 : y ≤ 2 * a + 1 := by
    have : (a + 1) * (a + 1) + (a + 1) = a * a + a + 2 * a + 2 := by ring
    omega
  by_cases hya : y ≤ a
  · obtain ⟨i, c', hi, hc', hyi⟩ := cover_sq y u I hI1 (by omega)
    obtain ⟨b, rfl⟩ : ∃ b, a = i + b := ⟨a - i, by omega⟩
    obtain ⟨c, hc⟩ : ∃ c, c + J = c' + 2 * (i + b) := ⟨c' + 2 * (i + b) - J, by omega⟩
    refine ⟨i + b + i, b, c, by omega, by omega, by omega, by omega, ?_⟩
    have h1 := key2 (i + b + i)
    have h2 := key2 b
    have : 2 * r = 2 * ((i + b + i).choose 2 + b.choose 2 + c) := by
      zify at h1 h2 hy hyi hc ⊢
      linear_combination (-1 : ℤ) * h1 - h2 - 2 * hy + 2 * hyi - 2 * hc
    omega
  · obtain ⟨z, hz⟩ : ∃ z, y = z + a + 1 := ⟨y - a - 1, by omega⟩
    obtain ⟨i, c', hi, hc', hzi⟩ := cover_pr z u I (by omega) (by omega)
    obtain ⟨b, rfl⟩ : ∃ b, a = i + b := ⟨a - i, by omega⟩
    obtain ⟨c, hc⟩ : ∃ c, c + J = c' + 2 * (i + b) + 1 := ⟨c' + 2 * (i + b) + 1 - J, by omega⟩
    refine ⟨i + b + 1 + i, b, c, by omega, by omega, by omega, by omega, ?_⟩
    have h1 := key2 (i + b + 1 + i)
    have h2 := key2 b
    have : 2 * r = 2 * ((i + b + 1 + i).choose 2 + b.choose 2 + c) := by
      zify at h1 h2 hy hz hzi hc ⊢
      linear_combination (-1 : ℤ) * h1 - h2 - 2 * hy + 2 * hz + 2 * hzi - 2 * hc
    omega

/-! ## Combining -/

theorem top_all (J D : ℕ) (hD : D + 2 ≤ J) : isExc J D = true ∨ Good J (J.choose 2 - D) := by
  by_cases hJ : J ≤ 70
  · exact top_small J D hJ hD
  · exact Or.inr (top_large J D (by omega) hD)

/-- The exceptional values are good one step later. -/
lemma exc_next (J D : ℕ) (h : isExc J D = true) : Good (J + 1) (J.choose 2 - D) := by
  simp only [isExc, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at h
  rcases h with ((((⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) | ⟨rfl, rfl⟩) |
    ⟨rfl, rfl⟩
  · exact ⟨8, 3, 1, by norm_num, by norm_num, by norm_num, by norm_num, by decide⟩
  · exact ⟨9, 4, 2, by norm_num, by norm_num, by norm_num, by norm_num, by decide⟩
  · exact ⟨8, 7, 3, by norm_num, by norm_num, by norm_num, by norm_num, by decide⟩
  · exact ⟨13, 7, 4, by norm_num, by norm_num, by norm_num, by norm_num, by decide⟩
  · exact ⟨18, 4, 2, by norm_num, by norm_num, by norm_num, by norm_num, by decide⟩
  · exact ⟨20, 5, 3, by norm_num, by norm_num, by norm_num, by norm_num, by decide⟩

/-- Every `1 ≤ r ≤ C(J,2)` is good, except the six flagged pairs. -/
theorem good_all : ∀ J r, 1 ≤ r → r ≤ J.choose 2 →
    isExc J (J.choose 2 - r) = true ∨ Good J r := by
  intro J
  induction J with
  | zero => intro r h1 h2; simp at h2; omega
  | succ J ih =>
    intro r h1 h2
    have hs : (J + 1).choose 2 = J.choose 2 + J := by
      rw [Nat.choose_succ_succ', Nat.choose_one_right]; ring
    by_cases hr : r ≤ J.choose 2
    · right
      rcases ih r h1 hr with h | h
      · have := exc_next J _ h
        rwa [show J.choose 2 - (J.choose 2 - r) = r by omega] at this
      · exact h.mono (by omega)
    · have := top_all (J + 1) ((J + 1).choose 2 - r) (by omega)
      rwa [show (J + 1).choose 2 - ((J + 1).choose 2 - r) = r by omega] at this

end MathsFactory.OeisA400369
