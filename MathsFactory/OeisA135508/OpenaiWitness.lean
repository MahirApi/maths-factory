import MathsFactory.OeisA135508.OpenaiEntry

/-!
A sufficient prime-in-progression condition for McEachen's conjecture,
with an unconditional bound on the least prime factor of p−2.
-/

namespace MathsFactory.OeisA135508

theorem of_divisor {p q k : ℕ} (hp : p.Prime) (h5 : 5 ≤ p)
    (hq : 2 ≤ q) (hd : q ∣ p - 2) (hk : 1 ≤ k) (hkp : k ≤ p - 3) (hx : q ∣ x k) :
    a (p - 1) = p := by
  apply (criterion hp h5).mpr
  intro h
  have hg := Nat.dvd_gcd (dvd_trans hx (x_dvd hk hkp)) hd
  rw [h.gcd_eq_one] at hg
  have := Nat.le_of_dvd (by decide : 0 < 1) hg
  omega

theorem mod_three {r : ℕ} (hr : r.Prime) (h11 : 11 ≤ r) (hm : r % 3 = 2) :
    a (r - 1) = r := by
  exact of_divisor hr (by omega) (by decide : 2 ≤ 3) (by omega)
    (by decide : 1 ≤ 4) (by omega) (by decide)

/-- A prime in the progression −2 modulo q that will put q into x before q². -/
def Witness (q : ℕ) : Prop :=
  ∃ r, 11 ≤ r ∧ r.Prime ∧ r % 3 = 2 ∧ q ∣ r + 2 ∧ r < q ^ 2

/-- Only the least prime divisor of the composite p−2 needs a witness. -/
theorem of_witnesses {p : ℕ} (hp : p.Prime) (hc : ¬ (p - 2).Prime)
    (hw : ∀ q, Nat.Prime q → 5 ≤ q → q = (p - 2).minFac → Witness q) :
    a (p - 1) = p := by
  have h2 := hp.two_le
  have ho := hp.eq_two_or_odd
  by_cases h5 : 5 ≤ p
  · let q := (p - 2).minFac
    have hq : q.Prime := Nat.minFac_prime (by omega)
    have hd : q ∣ p - 2 := Nat.minFac_dvd _
    have hs : q ^ 2 ≤ p - 2 := Nat.minFac_sq_le_self (by omega) hc
    have hq2 := hq.two_le
    have hodd := hq.eq_two_or_odd
    have hne : q ≠ 2 := by intro he; rw [he] at hd; omega
    by_cases h3 : q = 3
    · rw [h3] at hd hs
      exact mod_three hp (by omega) (by omega)
    obtain ⟨r, hr11, hr, hm, hqr, hlt⟩ := hw q hq (by omega) rfl
    apply of_divisor hp h5 hq2 hd (by omega : 1 ≤ r) (by omega)
    have he := x_step (show 1 ≤ r - 1 by omega)
    rw [show r - 1 + 1 = r by omega, mod_three hr hr11 hm, add_comm 2 r] at he
    rw [he]
    exact dvd_mul_of_dvd_right hqr _
  · rcases (by omega : p = 2 ∨ p = 3) with rfl | rfl <;> decide

theorem claim_of_witnesses (hw : ∀ q, Nat.Prime q → 5 ≤ q → Witness q) : Claim := by
  intro p hp hc
  exact of_witnesses hp hc (fun q hq h5 _ => hw q hq h5)

/-- For an odd prime q from 5 through 1000, index q/2 gives a multiplier k.
The scan in experiments/oeis-A135508/openai/screen.py uses the first one
with r = kq−2 prime, r ≥ 11 and r ≡ 2 mod 3. Unused slots contain zero. -/
private def multipliers : List ℕ :=
  [0, 0, 5, 7, 0, 5, 1, 0, 5, 1, 0, 5, 0, 0, 11, 1, 0, 0, 7, 0,
   11, 1, 0, 5, 0, 0, 5, 0, 0, 5, 1, 0, 0, 7, 0, 5, 1, 0, 0, 19,
   0, 11, 0, 0, 5, 0, 0, 0, 7, 0, 5, 1, 0, 23, 1, 0, 5, 0, 0, 0,
   0, 0, 0, 7, 0, 5, 0, 0, 5, 1, 0, 0, 0, 0, 5, 1, 0, 0, 7, 0,
   0, 25, 0, 17, 0, 0, 5, 0, 0, 17, 1, 0, 0, 0, 0, 5, 1, 0, 5, 1,
   0, 0, 0, 0, 0, 13, 0, 0, 0, 0, 0, 7, 0, 29, 1, 0, 5, 0, 0, 5,
   1, 0, 0, 0, 0, 35, 0, 0, 5, 0, 0, 23, 0, 0, 11, 1, 0, 0, 19, 0,
   11, 1, 0, 0, 0, 0, 11, 0, 0, 0, 0, 0, 0, 13, 0, 5, 1, 0, 5, 0,
   0, 0, 0, 0, 0, 19, 0, 0, 7, 0, 0, 0, 0, 5, 1, 0, 11, 0, 0, 11,
   0, 0, 0, 19, 0, 0, 7, 0, 0, 25, 0, 5, 0, 0, 29, 0, 0, 0, 7, 0,
   5, 0, 0, 0, 7, 0, 0, 0, 0, 17, 1, 0, 0, 0, 0, 5, 1, 0, 0, 25,
   0, 5, 0, 0, 5, 0, 0, 0, 13, 0, 23, 1, 0, 5, 0, 0, 0, 0, 0, 5,
   0, 0, 0, 7, 0, 11, 0, 0, 0, 7, 0, 11, 0, 0, 5, 0, 0, 0, 0, 0,
   23, 1, 0, 0, 0, 0, 0, 0, 0, 0, 25, 0, 0, 13, 0, 0, 0, 0, 17, 0,
   0, 41, 0, 0, 5, 1, 0, 0, 13, 0, 0, 0, 0, 23, 0, 0, 5, 0, 0, 17,
   1, 0, 0, 25, 0, 0, 7, 0, 5, 1, 0, 0, 0, 0, 0, 19, 0, 0, 0, 0,
   5, 1, 0, 23, 0, 0, 23, 0, 0, 11, 1, 0, 0, 0, 0, 0, 13, 0, 23, 0,
   0, 5, 0, 0, 0, 19, 0, 0, 0, 0, 29, 0, 0, 0, 19, 0, 0, 0, 0, 5,
   0, 0, 0, 7, 0, 0, 31, 0, 0, 7, 0, 11, 0, 0, 0, 25, 0, 0, 7, 0,
   5, 0, 0, 0, 7, 0, 5, 0, 0, 0, 0, 0, 0, 7, 0, 0, 0, 0, 23, 0,
   0, 0, 0, 0, 17, 1, 0, 0, 0, 0, 11, 1, 0, 5, 1, 0, 0, 0, 0, 11,
   0, 0, 0, 0, 0, 0, 13, 0, 5, 1, 0, 11, 0, 0, 0, 0, 0, 0, 13, 0,
   11, 1, 0, 17, 0, 0, 0, 0, 0, 0, 0, 0, 0, 13, 0, 29, 0, 0, 0, 25,
   0, 0, 0, 0, 5, 0, 0, 0, 37, 0, 5, 0, 0, 5, 0, 0, 35, 0, 0, 0,
   0, 0, 0, 13, 0, 53, 0, 0, 17, 0, 0, 35, 0, 0, 0, 43, 0, 0, 7, 0]

private def trial (r d : ℕ) : ℕ → Bool
  | 0 => false
  | fuel + 1 =>
    if r < d * d then true
    else decide (r % d ≠ 0) && trial r (d + 1) fuel

private theorem trial_bound {r m d fuel : ℕ} (hd : d ≤ m) (hm : m ∣ r)
    (ht : trial r d fuel = true) : r < m ^ 2 := by
  induction fuel generalizing d with
  | zero => simp [trial] at ht
  | succ fuel ih =>
    rw [trial] at ht
    split at ht
    · rw [pow_two]
      exact lt_of_lt_of_le (by assumption : r < d * d) (Nat.mul_le_mul hd hd)
    · rw [Bool.and_eq_true, decide_eq_true_eq] at ht
      have hne : d ≠ m := by
        intro he
        subst d
        exact ht.1 (Nat.mod_eq_zero_of_dvd hm)
      exact ih (by omega : d + 1 ≤ m) ht.2

private theorem trial_prime {r : ℕ} (hr : 11 ≤ r) (h : trial r 2 230 = true) :
    r.Prime := by
  by_contra hn
  have hm := Nat.minFac_prime (show r ≠ 1 by omega)
  exact (not_lt_of_ge (Nat.minFac_sq_le_self (by omega : 0 < r) hn))
    (trial_bound hm.two_le (Nat.minFac_dvd r) h)

private def valid (q k : ℕ) : Bool :=
  let r := k * q - 2
  if k = 0 then decide (5 ≤ q → ¬ q.Prime)
  else decide (11 ≤ r ∧ r % 3 = 2 ∧ q ∣ r + 2 ∧ r < q ^ 2) && trial r 2 230

private def checkList (q : ℕ) : List ℕ → Bool
  | [] => true
  | k :: rest => valid q k && checkList (q + 2) rest

set_option maxRecDepth 8192 in
set_option maxHeartbeats 500000 in
private theorem certificates : checkList 1 multipliers = true := by
  decide +kernel

private theorem from_list {q : ℕ} (hp : q.Prime) (h5 : 5 ≤ q) (l : List ℕ) (s : ℕ)
    (h : checkList s l = true) (hs : s ≤ q) (ho : s % 2 = q % 2)
    (hu : q < s + 2 * l.length) :
    ∃ r, 11 ≤ r ∧ r.Prime ∧ r % 3 = 2 ∧ q ∣ r + 2 ∧ r < q ^ 2 := by
  induction l generalizing s with
  | nil => simp at hu; omega
  | cons k l ih =>
    rw [checkList, Bool.and_eq_true] at h
    simp only [List.length_cons] at hu
    by_cases he : s = q
    · subst s
      have hv := h.1
      unfold valid at hv
      dsimp only at hv
      split at hv
      · exact ((of_decide_eq_true hv) h5 hp).elim
      · rw [Bool.and_eq_true, decide_eq_true_eq] at hv
        exact ⟨k * q - 2, hv.1.1, trial_prime hv.1.1 hv.2, hv.1.2⟩
    · exact ih (s + 2) h.2 (by omega) (by omega) (by omega)

set_option maxRecDepth 8192 in
/-- Every prime from 5 to 1,000 has a witness, checked by trial division. -/
theorem small_witness {q : ℕ} (hp : q.Prime) (h5 : 5 ≤ q) (hu : q ≤ 1000) :
    Witness q := by
  have ho := hp.eq_two_or_odd
  have hl : multipliers.length = 500 := by decide +kernel
  exact from_list hp h5 multipliers 1 certificates (by omega) (by omega) (by omega)

/-- The original conclusion holds for arbitrarily large eligible p whenever
the least prime factor of p−2 is at most 1,000. -/
theorem small_factor {p : ℕ} (hp : p.Prime) (hc : ¬ (p - 2).Prime)
    (hs : (p - 2).minFac ≤ 1000) : a (p - 1) = p := by
  apply of_witnesses hp hc
  intro q hq h5 he
  exact small_witness hq h5 (he.le.trans hs)

/-- The bound on the least factor automatically covers the first million. -/
theorem first_million {p : ℕ} (hp : p.Prime) (hc : ¬ (p - 2).Prime)
    (hu : p ≤ 1000000) : a (p - 1) = p := by
  by_cases h : p ≤ 3
  · have := hp.two_le
    rcases (by omega : p = 2 ∨ p = 3) with rfl | rfl <;> decide
  apply small_factor hp hc
  have hs := Nat.minFac_sq_le_self (by omega : 0 < p - 2) hc
  by_contra! hn
  have hh := Nat.mul_le_mul (show 1001 ≤ (p - 2).minFac by omega)
    (show 1001 ≤ (p - 2).minFac by omega)
  rw [pow_two] at hs
  omega

end MathsFactory.OeisA135508
