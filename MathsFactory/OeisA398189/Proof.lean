import MathsFactory.OeisA398189.Statement

/-!
Proof of Luschny's conjecture in A398189 (see `Statement.lean`).

Write `m = n - k` and `S m x = Sum_{j=0..m} (m!/j!) x^j`, so `A398187(n, k) = S (n - k) n`.
The key fact is the recurrence `S (m + 1) x = (m + 1) * S m x + x ^ (m + 1)`.
* `n` even: by induction, `S m x = m! + 2^(v2(m!) + 1) * r` (this uses `v2(N!) < N`).
* `n` odd, `k` odd: `m` is even and `S m x` is odd.
* `n` odd, `k` even: `m` is odd. Modulo 16, six steps of the recurrence multiply the old value
  by `(m+1)(m+2)...(m+6) ≡ 0`, so `S (m + 6) x mod 16` depends only on `m mod 16` and
  `x mod 16`; a finite check (`decide`) over all residues then gives `v2 = v2(k + 2)`
  whenever `k ≢ 14 (mod 16)`. The values `m = 1, 3, 5` are checked directly.
-/

namespace MathsFactory.OeisA398189

open Finset

/-- The sum `Sum_{j=0..m} (m!/j!) x^j`, with `m = n - k` and base `x = n`. -/
def S (m x : ℕ) : ℕ := ∑ j ∈ range (m + 1), m.factorial / j.factorial * x ^ j

lemma S_zero (x : ℕ) : S 0 x = 1 := by simp [S]

lemma S_succ (m x : ℕ) : S (m + 1) x = (m + 1) * S m x + x ^ (m + 1) := by
  unfold S
  rw [sum_range_succ, Nat.div_self (Nat.factorial_pos _), one_mul, mul_sum]
  congr 1
  refine sum_congr rfl fun j hj => ?_
  have hj' : j ≤ m := Nat.lt_succ_iff.mp (mem_range.mp hj)
  rw [Nat.factorial_succ, Nat.mul_div_assoc _ (Nat.factorial_dvd_factorial hj'), mul_assoc]

/-! ### 2-adic valuations -/

lemma v2_eq {a v : ℕ} (h1 : 2 ^ v ∣ a) (h2 : ¬ 2 ^ (v + 1) ∣ a) : padicValNat 2 a = v := by
  rw [Nat.padicValNat_def]
  exact multiplicity_eq_of_dvd_of_not_dvd h1 h2

lemma v2_odd {a : ℕ} (h : Odd a) : padicValNat 2 a = 0 := by
  rw [Nat.padicValNat_def]
  exact multiplicity_eq_zero_of_not_dvd fun h2 => (Nat.not_even_iff_odd.mpr h) (even_iff_two_dvd.mpr h2)

/-! ### `n` even -/

lemma S_even_aux {x : ℕ} (hx : 2 ∣ x) (m : ℕ) :
    ∃ r, S m x = m.factorial + 2 ^ (multiplicity 2 m.factorial + 1) * r := by
  induction m with
  | zero => exact ⟨0, by simp [S_zero]⟩
  | succ m ih =>
    obtain ⟨r, hr⟩ := ih
    have hfac : multiplicity 2 (m + 1).factorial =
        multiplicity 2 (m + 1) + multiplicity 2 m.factorial := by
      rw [Nat.factorial_succ]
      exact Nat.multiplicity_mul (Nat.succ_ne_zero m) (Nat.factorial_ne_zero m)
    have hlt : multiplicity 2 (m + 1).factorial < m + 1 :=
      multiplicity_factorial_lt_of_ne_zero 2 (Nat.succ_ne_zero m)
    have h1 : 2 ^ (multiplicity 2 (m + 1).factorial + 1) ∣
        (m + 1) * 2 ^ (multiplicity 2 m.factorial + 1) * r := by
      apply Dvd.dvd.mul_right
      rw [hfac, add_assoc, pow_add]
      exact Nat.mul_dvd_mul (pow_multiplicity_dvd 2 (m + 1)) dvd_rfl
    have h2 : 2 ^ (multiplicity 2 (m + 1).factorial + 1) ∣ x ^ (m + 1) :=
      (pow_dvd_pow 2 hlt).trans (pow_dvd_pow_of_dvd hx (m + 1))
    obtain ⟨r', hr'⟩ := dvd_add h1 h2
    refine ⟨r', ?_⟩
    rw [S_succ, hr, ← hr', Nat.factorial_succ]
    ring

lemma v2_S_even {x : ℕ} (hx : 2 ∣ x) (m : ℕ) :
    padicValNat 2 (S m x) = padicValNat 2 m.factorial := by
  obtain ⟨r, hr⟩ := S_even_aux hx m
  rw [Nat.padicValNat_def (n := m.factorial)]
  apply v2_eq
  · rw [hr]
    exact dvd_add (pow_multiplicity_dvd 2 _) (Dvd.dvd.mul_right (pow_dvd_pow 2 (Nat.le_succ _)) r)
  · rw [hr]
    intro h
    exact pow_succ_multiplicity_not_dvd (Nat.factorial_ne_zero m)
      ((Nat.dvd_add_left (Dvd.intro r rfl)).mp h)

/-! ### `n` odd, `k` odd -/

lemma S_odd_of_even {x : ℕ} (hx : Odd x) : ∀ m, Even m → Odd (S m x)
  | 0, _ => by simp [S_zero]
  | m + 1, hm => by
    rw [S_succ]
    exact (hm.mul_right _).add_odd (hx.pow)

/-! ### `n` odd, `k` even: the computation modulo 16 -/

/-- `w s` is the 2-adic valuation of a residue `0 < s < 16`. -/
def w (s : ℕ) : ℕ := if s % 2 = 1 then 0 else if s % 4 = 2 then 1 else if s % 8 = 4 then 2 else 3

lemma w_spec : ∀ s < 16, s ≠ 0 → 2 ^ w s ∣ s ∧ ¬ 2 ^ (w s + 1) ∣ s := by decide

lemma w_lt (s : ℕ) : w s < 4 := by unfold w; split_ifs <;> norm_num

lemma dvd16 {v : ℕ} (hv : v ≤ 4) : 2 ^ v ∣ 16 := by
  have h16 : (16 : ℕ) = 2 ^ 4 := by norm_num
  rw [h16]
  exact pow_dvd_pow 2 hv

lemma v2_mod16 {a : ℕ} (h : a % 16 ≠ 0) : padicValNat 2 a = w (a % 16) := by
  obtain ⟨h1, h2⟩ := w_spec (a % 16) (Nat.mod_lt _ (by norm_num)) h
  have hw := w_lt (a % 16)
  apply v2_eq
  · exact (Nat.dvd_mod_iff (dvd16 hw.le)).mp h1
  · intro h3
    exact h2 ((Nat.dvd_mod_iff (dvd16 (by omega))).mpr h3)

lemma S_cast_succ (m x : ℕ) :
    (S (m + 1) x : ZMod 16) = ((m : ZMod 16) + 1) * (S m x : ZMod 16) + (x : ZMod 16) ^ (m + 1) := by
  rw [S_succ]
  push_cast
  ring

/-- The recurrence modulo 16, started at `S 0 x = 1`. -/
def F (X : ZMod 16) : ℕ → ZMod 16
  | 0 => 1
  | m + 1 => ((m : ZMod 16) + 1) * F X m + X ^ (m + 1)

lemma S_cast_eq_F (m x : ℕ) : (S m x : ZMod 16) = F (x : ZMod 16) m := by
  induction m with
  | zero => simp [S_zero, F]
  | succ m ih => rw [S_cast_succ, ih, F]

/-- Six steps of the recurrence, with the old value dropped (its coefficient is `0` mod 16). -/
def Q (a X Y : ZMod 16) : ZMod 16 :=
  (a + 6) * (a + 5) * (a + 4) * (a + 3) * (a + 2) * Y * X +
    (a + 6) * (a + 5) * (a + 4) * (a + 3) * Y * X ^ 2 + (a + 6) * (a + 5) * (a + 4) * Y * X ^ 3 +
    (a + 6) * (a + 5) * Y * X ^ 4 + (a + 6) * Y * X ^ 5 + Y * X ^ 6

lemma prod6 : ∀ a : ZMod 16, (a + 1) * (a + 2) * (a + 3) * (a + 4) * (a + 5) * (a + 6) = 0 := by
  decide

lemma S_cast_add_six (m x : ℕ) :
    (S (m + 6) x : ZMod 16) = Q (m : ZMod 16) (x : ZMod 16) ((x : ZMod 16) ^ m) := by
  have h := prod6 (m : ZMod 16)
  have e : (S (m + 6) x : ZMod 16) = (S (m + 1 + 1 + 1 + 1 + 1 + 1) x : ZMod 16) := rfl
  rw [e, S_cast_succ, S_cast_succ, S_cast_succ, S_cast_succ, S_cast_succ, S_cast_succ, Q]
  push_cast
  linear_combination (S m x : ZMod 16) * h

lemma X_pow_four : ∀ X : ZMod 16, X.val % 2 = 1 → X ^ 4 = 1 := by decide

lemma pow_eq_pow_mod_four {X : ZMod 16} (hX : X.val % 2 = 1) (m : ℕ) :
    X ^ m = X ^ ((m : ZMod 16).val % 4) := by
  rw [ZMod.val_natCast, Nat.mod_mod_of_dvd _ (by norm_num : 4 ∣ 16)]
  conv_lhs => rw [← Nat.div_add_mod m 4, pow_add, pow_mul, X_pow_four X hX, one_pow, one_mul]

/-- The finite check for `m ≥ 6` (`a = m - 6` mod 16, `X = n` mod 16, `X - (a + 6) = k` mod 16). -/
lemma check_big : ∀ a X : ZMod 16, X.val % 2 = 1 → (X - (a + 6)).val % 2 = 0 →
    (X - (a + 6)).val ≠ 14 →
    (Q a X (X ^ (a.val % 4))).val ≠ 0 ∧
      w (Q a X (X ^ (a.val % 4))).val = w (X - (a + 6) + 2).val := by
  decide

/-- The finite check for `m = 1, 3, 5`. -/
lemma check_small : ∀ X : ZMod 16, X.val % 2 = 1 → ∀ m : ℕ, m < 6 → m % 2 = 1 →
    (X - (m : ZMod 16)).val ≠ 14 →
    (F X m).val ≠ 0 ∧ w (F X m).val = w (X - (m : ZMod 16) + 2).val := by
  decide

lemma v2_S_odd_even {n k : ℕ} (hkn : k ≤ n) (hn : Odd n) (hk : Even k) (h14 : ¬ k % 16 = 14) :
    padicValNat 2 (S (n - k) n) = padicValNat 2 (k + 2) := by
  obtain ⟨a, ha⟩ := hn
  obtain ⟨b, hb⟩ := hk
  have hX : (n : ZMod 16).val % 2 = 1 := by rw [ZMod.val_natCast]; omega
  have hkv : (k : ZMod 16).val % 2 = 0 := by rw [ZMod.val_natCast]; omega
  have hk14 : (k : ZMod 16).val ≠ 14 := by rw [ZMod.val_natCast]; omega
  have key : ((S (n - k) n : ℕ) : ZMod 16).val ≠ 0 ∧
      w ((S (n - k) n : ℕ) : ZMod 16).val = w ((k : ZMod 16) + 2).val := by
    by_cases hm : 6 ≤ n - k
    · obtain ⟨m0, hm0⟩ : ∃ m0, n - k = m0 + 6 := ⟨n - k - 6, by omega⟩
      have hkX : (k : ZMod 16) = (n : ZMod 16) - ((m0 : ZMod 16) + 6) := by
        have : n = k + (m0 + 6) := by omega
        rw [this]
        push_cast
        ring
      rw [hm0, S_cast_add_six, pow_eq_pow_mod_four hX m0, hkX]
      rw [hkX] at hkv hk14
      exact check_big _ _ hX hkv hk14
    · have hkX : (k : ZMod 16) = (n : ZMod 16) - ((n - k : ℕ) : ZMod 16) := by
        rw [Nat.cast_sub hkn]
        ring
      rw [S_cast_eq_F, hkX]
      rw [hkX] at hk14
      exact check_small _ hX (n - k) (by omega) (by omega) hk14
  rw [ZMod.val_natCast] at key
  have hk2 : ((k : ZMod 16) + 2).val = (k + 2) % 16 := by
    rw [← ZMod.val_natCast]
    push_cast
    rfl
  rw [hk2] at key
  rw [v2_mod16 key.1, v2_mod16 (by omega : (k + 2) % 16 ≠ 0), key.2]

/-! ### The conjecture -/

theorem proof : Claim := by
  intro n k hkn
  have hT : T n k = padicValNat 2 (S (n - k) n) := rfl
  refine ⟨fun hn => ?_, fun hn hk0 => ?_, fun hn hk => ?_, fun hn hk h14 => ?_⟩
  · rw [hT]
    exact v2_S_even (even_iff_two_dvd.mp hn) _
  · rw [hT, v2_S_odd_even hkn hn (by simp [hk0]) (by omega), hk0]
    exact v2_eq (by norm_num) (by norm_num)
  · rw [hT]
    apply v2_odd
    apply S_odd_of_even (Nat.odd_iff.mpr (Nat.odd_iff.mp hn))
    obtain ⟨a, ha⟩ := hn
    obtain ⟨b, hb⟩ := hk
    exact ⟨a - b, by omega⟩
  · rw [hT]
    exact v2_S_odd_even hkn hn hk h14

end MathsFactory.OeisA398189
