import Mathlib
import MathsFactory.OeisA319478.Statement

/-!
# Proof of the A319478 comment

For every base `b > 1` and every `n`, the PARI carry test `CarryFree b n` holds iff
`s_b(n)^2 = s_b(n^2)`. Write `S = sumDigits b` and `d_i` for the base-`b` digits of `n`.

* `S(n^2) ≤ Σ_i S(d_i * n)`, with equality iff every addition check of the PARI loop passes
  (`loop_main`, using subadditivity `S(x + y) ≤ S(x) + S(y)`).
* `S(d * n) ≤ d * S(n)`, with equality iff `d * d_j < b` for every digit `d_j`
  (`sd_mul`, via `S(ofDigits b L) ≤ L.sum` with equality iff all entries are `< b`).
* Summing, `S(n^2) ≤ Σ_i S(d_i n) ≤ S(n)^2`; the outer equality forces both inner ones.
-/

namespace MathsFactory.OeisA319478

section
variable {b : ℕ}

theorem sd_zero (b : ℕ) : sumDigits b 0 = 0 := by simp [sumDigits]

theorem sd_rec (hb : 1 < b) (x : ℕ) : sumDigits b x = x % b + sumDigits b (x / b) := by
  rcases Nat.eq_zero_or_pos x with rfl | hx
  · simp [sumDigits]
  · simp only [sumDigits]
    rw [Nat.digits_def' hb hx, List.sum_cons]

theorem sd_le (x : ℕ) : sumDigits b x ≤ x := Nat.digit_sum_le b x

theorem mod_add_div_le (hb : 1 < b) (c : ℕ) : c % b + c / b ≤ c := by
  have h := Nat.mod_add_div c b
  have : c / b ≤ b * (c / b) := Nat.le_mul_of_pos_left _ (by omega)
  omega

theorem mod_add_div_lt (hb : 1 < b) {c : ℕ} (hc : b ≤ c) : c % b + c / b < c := by
  have h := Nat.mod_add_div c b
  have h1 : 0 < c / b := Nat.div_pos hc (by omega)
  have : c / b < b * (c / b) := by nlinarith
  omega

/-- Subadditivity with an incoming carry `c ≤ 1`, by strong induction on `x + y + c`. -/
theorem sd_add_le (hb : 1 < b) : ∀ m x y c : ℕ, x + y + c = m → c ≤ 1 →
    sumDigits b (x + y + c) ≤ sumDigits b x + sumDigits b y + c := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
  intro x y c hm hc
  rcases Nat.eq_zero_or_pos m with h0 | hpos
  · have hx : x = 0 := by omega
    have hy : y = 0 := by omega
    have hc0 : c = 0 := by omega
    subst hx hy hc0
    simp [sd_zero]
  · obtain ⟨t, ht⟩ : ∃ t, t = x % b + y % b + c := ⟨_, rfl⟩
    have hb0 : 0 < b := by omega
    have hxm := Nat.mod_add_div x b
    have hym := Nat.mod_add_div y b
    have htm := Nat.mod_add_div t b
    have hxy : x + y + c = t % b + b * (x / b + y / b + t / b) := by
      rw [Nat.mul_add, Nat.mul_add]
      linarith
    have htlt : t / b ≤ 1 := by
      have h1 := Nat.mod_lt x hb0
      have h2 := Nat.mod_lt y hb0
      have : t / b < 2 := by
        rw [Nat.div_lt_iff_lt_mul hb0]
        omega
      omega
    have e1 : (x + y + c) % b = t % b := by
      rw [hxy, Nat.add_mul_mod_self_left, Nat.mod_mod]
    have e2 : (x + y + c) / b = x / b + y / b + t / b := by
      rw [hxy, Nat.add_mul_div_left _ _ hb0, Nat.div_eq_of_lt (Nat.mod_lt _ hb0), zero_add]
    have hq : x / b + y / b + t / b < m := by
      rw [← e2, hm]
      exact Nat.div_lt_self hpos hb
    have h1 := sd_rec hb (x + y + c)
    rw [e1, e2] at h1
    have h2 := ih _ hq (x / b) (y / b) (t / b) rfl htlt
    have h3 := sd_rec hb x
    have h4 := sd_rec hb y
    have h5 := mod_add_div_le hb t
    omega

theorem sd_add (hb : 1 < b) (x y : ℕ) :
    sumDigits b (x + y) ≤ sumDigits b x + sumDigits b y := by
  simpa using sd_add_le hb _ x y 0 rfl (by norm_num)

theorem sd_cons (hb : 1 < b) (c M : ℕ) :
    sumDigits b (c + b * M) ≤ c % b + c / b + sumDigits b M ∧
    (c < b → sumDigits b (c + b * M) = c + sumDigits b M) := by
  have hb0 : 0 < b := by omega
  have h1 := sd_rec hb (c + b * M)
  have e1 : (c + b * M) % b = c % b := by rw [Nat.add_mul_mod_self_left]
  have e2 : (c + b * M) / b = c / b + M := by rw [Nat.add_mul_div_left _ _ hb0]
  rw [e1, e2] at h1
  have h2 := sd_add hb (c / b) M
  have h3 := sd_le (b := b) (c / b)
  constructor
  · omega
  · intro hc
    rw [Nat.div_eq_of_lt hc, Nat.mod_eq_of_lt hc, zero_add] at h1
    exact h1

theorem sd_base_mul (hb : 1 < b) (x : ℕ) : sumDigits b (b * x) = sumDigits b x := by
  have := (sd_cons hb 0 x).2 (by omega)
  simpa using this

/-- `S(ofDigits b L) ≤ L.sum`, with equality iff all entries of `L` are `< b`. -/
theorem sd_ofDigits (hb : 1 < b) : ∀ L : List ℕ,
    sumDigits b (Nat.ofDigits b L) ≤ L.sum ∧
    (sumDigits b (Nat.ofDigits b L) = L.sum ↔ ∀ x ∈ L, x < b)
  | [] => by simp [sd_zero]
  | c :: L => by
    obtain ⟨ih1, ih2⟩ := sd_ofDigits hb L
    obtain ⟨h1, h2⟩ := sd_cons hb c (Nat.ofDigits b L)
    rw [Nat.ofDigits_cons, List.sum_cons]
    have h3 := mod_add_div_le hb c
    refine ⟨by omega, ?_⟩
    simp only [List.mem_cons, forall_eq_or_imp]
    constructor
    · intro heq
      by_cases hc : c < b
      · rw [h2 hc] at heq
        exact ⟨hc, ih2.1 (by omega)⟩
      · have := mod_add_div_lt hb (not_lt.1 hc)
        omega
    · rintro ⟨hc, hL⟩
      rw [h2 hc, ih2.2 hL]

end

theorem ofDigits_map_mul (b d : ℕ) : ∀ L : List ℕ,
    Nat.ofDigits b (L.map (fun x => d * x)) = d * Nat.ofDigits b L
  | [] => by simp [Nat.ofDigits]
  | c :: L => by
    simp only [List.map_cons, Nat.ofDigits_cons, ofDigits_map_mul b d L]
    ring

theorem sum_map_mul_left' (d : ℕ) : ∀ L : List ℕ,
    (L.map (fun x => d * x)).sum = d * L.sum
  | [] => by simp
  | c :: L => by
    simp only [List.map_cons, List.sum_cons, sum_map_mul_left' d L]
    ring

theorem sum_map_mul_const (k : ℕ) : ∀ L : List ℕ,
    (L.map (fun d => d * k)).sum = L.sum * k
  | [] => by simp
  | c :: L => by
    simp only [List.map_cons, List.sum_cons, sum_map_mul_const k L]
    ring

theorem forall_mem_map_mul (b d : ℕ) (L : List ℕ) :
    (∀ x ∈ L.map (fun x => d * x), x < b) ↔ ∀ x ∈ L, d * x < b := by
  simp

/-- `S(d * n) ≤ d * S(n)`, with equality iff `d * x < b` for every digit `x` of `n`. -/
theorem sd_mul {b : ℕ} (hb : 1 < b) (d n : ℕ) :
    sumDigits b (d * n) ≤ d * sumDigits b n ∧
    (sumDigits b (d * n) = d * sumDigits b n ↔ ∀ x ∈ Nat.digits b n, d * x < b) := by
  have key := sd_ofDigits hb ((Nat.digits b n).map (fun x => d * x))
  rw [ofDigits_map_mul, Nat.ofDigits_digits, sum_map_mul_left', forall_mem_map_mul] at key
  exact key

theorem foldl_none (b n : ℕ) : ∀ D : List ℕ, D.foldl (loopStep b n) none = none
  | [] => rfl
  | d :: D => by
    rw [List.foldl_cons]
    exact foldl_none b n D

/-- The PARI loop: `S(s + b n · ofDigits D) ≤ S(s) + Σ_{d ∈ D} S(d n)`, with equality iff the
loop started in state `s` passes every check. -/
theorem loop_main {b : ℕ} (hb : 1 < b) (n : ℕ) : ∀ (D : List ℕ) (s : ℕ),
    sumDigits b (s + b * n * Nat.ofDigits b D) ≤
        sumDigits b s + (D.map (fun d => sumDigits b (d * n))).sum ∧
    (sumDigits b (s + b * n * Nat.ofDigits b D) =
        sumDigits b s + (D.map (fun d => sumDigits b (d * n))).sum ↔
      (D.foldl (loopStep b n) (some s)).isSome = true)
  | [], s => by simp [Nat.ofDigits]
  | d :: D, s => by
    obtain ⟨ih1, ih2⟩ := loop_main hb n D (s / b + d * n)
    have hsm := Nat.mod_add_div s b
    have hrep : s + b * n * Nat.ofDigits b (d :: D) =
        s % b + b * (s / b + d * n + b * n * Nat.ofDigits b D) := by
      rw [Nat.ofDigits_cons]
      ring_nf
      ring_nf at hsm
      linarith
    have hc := (sd_cons hb (s % b) (s / b + d * n + b * n * Nat.ofDigits b D)).2
      (Nat.mod_lt _ (by omega))
    have hsub := sd_add hb (s / b) (d * n)
    have hs := sd_rec hb s
    rw [hrep, hc, List.map_cons, List.sum_cons, List.foldl_cons]
    refine ⟨by omega, ?_⟩
    by_cases hchk : sumDigits b (s / b + d * n) = sumDigits b (s / b) + sumDigits b (d * n)
    · have hstep : loopStep b n (some s) d = some (s / b + d * n) := by
        simp [loopStep, hchk]
      rw [hstep, ← ih2]
      constructor <;> intro h <;> omega
    · have hstep : loopStep b n (some s) d = none := by
        simp [loopStep, hchk]
      rw [hstep, foldl_none]
      simp only [Option.isSome_none, Bool.false_eq_true, iff_false]
      omega

theorem sum_map_le_eq {L : List ℕ} {f g : ℕ → ℕ} (h : ∀ x ∈ L, f x ≤ g x) :
    (L.map f).sum ≤ (L.map g).sum ∧ ((L.map f).sum = (L.map g).sum → ∀ x ∈ L, f x = g x) := by
  induction L with
  | nil => simp
  | cons c L ih =>
    have hc := h c (by simp)
    obtain ⟨ih1, ih2⟩ := ih (fun x hx => h x (by simp [hx]))
    simp only [List.map_cons, List.sum_cons, List.mem_cons, forall_eq_or_imp]
    exact ⟨by omega, fun heq => ⟨by omega, ih2 (by omega)⟩⟩

theorem mul_lt_of_sq_lt {b d x : ℕ} (hd : d ^ 2 < b) (hx : x ^ 2 < b) : d * x < b := by
  rcases le_total d x with h | h
  · calc d * x ≤ x * x := Nat.mul_le_mul_right _ h
      _ = x ^ 2 := (sq x).symm
      _ < b := hx
  · calc d * x ≤ d * d := Nat.mul_le_mul_left _ h
      _ = d ^ 2 := (sq d).symm
      _ < b := hd

/-- Base by base: the PARI carry test is equivalent to `s_b(n)^2 = s_b(n^2)`. -/
theorem carryFree_iff {b : ℕ} (hb : 1 < b) (n : ℕ) : CarryFree b n ↔ DigitSumSquare b n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · constructor
    · intro _
      simp [DigitSumSquare, sd_zero]
    · intro _
      refine ⟨?_, ?_⟩
      · intro x hx
        simp [pariDigits] at hx
        subst hx
        omega
      · simp [pariDigits, loopStep, sd_zero]
  · have hpd : (pariDigits b n).reverse = Nat.digits b n := by
      simp [pariDigits, hn.ne']
    have hmem : ∀ x, x ∈ pariDigits b n ↔ x ∈ Nat.digits b n := by
      intro x
      simp [pariDigits, hn.ne']
    obtain ⟨hl1, hl2⟩ := loop_main hb n (Nat.digits b n) 0
    have heq : 0 + b * n * Nat.ofDigits b (Nat.digits b n) = b * n ^ 2 := by
      rw [Nat.ofDigits_digits]
      ring
    rw [heq, sd_base_mul hb, sd_zero, zero_add] at hl1 hl2
    obtain ⟨hs1, hs2⟩ := sum_map_le_eq (L := Nat.digits b n)
      (f := fun d => sumDigits b (d * n)) (g := fun d => d * sumDigits b n)
      (fun x _ => (sd_mul hb x n).1)
    rw [sum_map_mul_const] at hs1 hs2
    have hsq : (Nat.digits b n).sum * sumDigits b n = sumDigits b n ^ 2 := by
      rw [sq]
      rfl
    unfold CarryFree DigitSumSquare
    rw [hpd]
    constructor
    · rintro ⟨hv, hloop⟩
      have hterm : ∀ d ∈ Nat.digits b n,
          (fun d => sumDigits b (d * n)) d = (fun d => d * sumDigits b n) d := by
        intro d hd
        apply (sd_mul hb d n).2.2
        intro x hx
        exact mul_lt_of_sq_lt (hv d ((hmem d).2 hd)) (hv x ((hmem x).2 hx))
      have hsum := List.map_congr_left hterm
      rw [hsum, sum_map_mul_const] at hl2
      have := hl2.2 hloop
      omega
    · intro hds
      have hA : sumDigits b (n ^ 2) =
          ((Nat.digits b n).map (fun d => sumDigits b (d * n))).sum := by omega
      refine ⟨?_, hl2.1 hA⟩
      intro x hx
      have hxL := (hmem x).1 hx
      have hfx := hs2 (by omega) x hxL
      have hxx := (sd_mul hb x n).2.1 hfx x hxL
      rw [sq]
      exact hxx

/-- The OEIS comment holds for every `n`. -/
theorem proof : Claim := by
  intro n
  unfold a digitSumBase
  apply le_antisymm
  · apply Nat.find_min'
    obtain ⟨h1, h2⟩ := Nat.find_spec (exists_digitSumSquare n)
    exact ⟨h1, (carryFree_iff h1 n).2 h2⟩
  · apply Nat.find_min'
    obtain ⟨h1, h2⟩ := Nat.find_spec (exists_carryFree n)
    exact ⟨h1, (carryFree_iff h1 n).1 h2⟩

end MathsFactory.OeisA319478
