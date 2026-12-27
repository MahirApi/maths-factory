import MathsFactory.OeisA135508.Statement

/-!
For primes p ≥ 5, the target equality is equivalent to a common factor of
x(p−3) and p−2. The prime-entry argument also appears in Jamar Johnson's
work (https://github.com/alchemist2014/a135508-mceachen-lean).
-/

namespace MathsFactory.OeisA135508

private theorem step {n : ℕ} (hn : 1 ≤ n) :
    x (n + 1) = 2 * x n + Nat.lcm (x n) (n + 1) := by
  cases n with
  | zero => omega
  | succ n => rw [x]; omega

theorem x_pos {n : ℕ} (hn : 1 ≤ n) : 0 < x n := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n hn ih => rw [step hn]; omega

private theorem lcm_factor {n : ℕ} (hn : 1 ≤ n) :
    Nat.lcm (x n) (n + 1) = x n * a n := by
  obtain ⟨t, ht⟩ := Nat.dvd_lcm_left (x n) (n + 1)
  have he : x (n + 1) = x n * (2 + t) := by rw [step hn, ht]; ring
  have ha : a n = t := by
    rw [a, ite_eq_right (show n ≠ 0 by omega), he, Nat.mul_div_cancel_left _ (x_pos hn)]
    omega
  rw [ha, ht]

theorem x_step {n : ℕ} (hn : 1 ≤ n) : x (n + 1) = x n * (2 + a n) := by
  rw [step hn, lcm_factor hn]
  ring

theorem x_dvd {m n : ℕ} (hm : 1 ≤ m) (hmn : m ≤ n) : x m ∣ x n := by
  induction n, hmn using Nat.le_induction with
  | base => exact dvd_refl _
  | succ n hn ih =>
    rw [x_step (hm.trans hn)]
    exact dvd_mul_of_dvd_left ih _

theorem gcd_mul_a {n : ℕ} (hn : 1 ≤ n) : Nat.gcd (x n) (n + 1) * a n = n + 1 := by
  apply Nat.eq_of_mul_eq_mul_left (x_pos hn)
  rw [mul_left_comm, ← lcm_factor hn, Nat.gcd_mul_lcm]

theorem full_iff {n : ℕ} (hn : 1 ≤ n) : a n = n + 1 ↔ Nat.Coprime (x n) (n + 1) := by
  have h := gcd_mul_a hn
  change a n = n + 1 ↔ Nat.gcd (x n) (n + 1) = 1
  constructor
  · intro ha
    rw [ha] at h
    exact Nat.eq_of_mul_eq_mul_right (by omega : 0 < n + 1) (h.trans (one_mul _).symm)
  · intro hg
    rwa [hg, one_mul] at h

theorem at_prime {p : ℕ} (hp : p.Prime) : a (p - 1) = p ↔ ¬ p ∣ x (p - 1) := by
  have h2 := hp.two_le
  have h := full_iff (show 1 ≤ p - 1 by omega)
  rw [show p - 1 + 1 = p by omega, Nat.coprime_comm, hp.coprime_iff_not_dvd] at h
  exact h

private theorem hit {p m : ℕ} (hp : p.Prime) (hm : 1 ≤ m) (hd : p ∣ x m) :
    ∃ n, 1 ≤ n ∧ n < m ∧ p ∣ 2 + a n := by
  induction m, hm using Nat.le_induction with
  | base =>
    change p ∣ 1 at hd
    exact (hp.not_dvd_one hd).elim
  | succ m hm ih =>
    rw [x_step hm] at hd
    rcases hp.dvd_mul.mp hd with h | h
    · obtain ⟨n, hn, hnm, hf⟩ := ih h
      exact ⟨n, hn, by omega, hf⟩
    · exact ⟨m, hm, by omega, h⟩

private theorem only_multiple {d b : ℕ} (hd : d ∣ b) (hb : 0 < b) (hu : b < 2 * d) :
    b = d := by
  obtain ⟨k, rfl⟩ := hd
  rw [mul_comm 2 d] at hu
  have hk : k < 2 := by
    by_contra! h
    exact (not_le_of_gt hu) (Nat.mul_le_mul_left d h)
  have hk0 : k ≠ 0 := by intro h; simp [h] at hb
  rw [show k = 1 by omega, mul_one]

/-- Below p, the only multiplier that can introduce p occurs at step p−2. -/
theorem entry_iff {p : ℕ} (hp : p.Prime) (h5 : 5 ≤ p) :
    p ∣ x (p - 1) ↔ Nat.Coprime (x (p - 3)) (p - 2) := by
  have he := full_iff (show 1 ≤ p - 3 by omega)
  rw [show p - 3 + 1 = p - 2 by omega] at he
  rw [← he]
  constructor
  · intro hd
    obtain ⟨n, hn, hnp, hf⟩ := hit hp (by omega : 1 ≤ p - 1) hd
    have ha : a n ∣ n + 1 := ⟨Nat.gcd (x n) (n + 1), by rw [mul_comm, gcd_mul_a hn]⟩
    have hle := Nat.le_of_dvd (by omega : 0 < n + 1) ha
    have h1 := only_multiple hf (by omega) (by omega)
    have h2 := only_multiple ha (by omega) (by omega)
    rw [show p - 3 = n by omega]
    omega
  · intro ha
    apply dvd_trans _ (x_dvd (by omega : 1 ≤ p - 2) (by omega : p - 2 ≤ p - 1))
    have hs := x_step (show 1 ≤ p - 3 by omega)
    rw [show p - 3 + 1 = p - 2 by omega, ha, show 2 + (p - 2) = p by omega] at hs
    rw [hs]
    exact dvd_mul_left _ _

theorem criterion {p : ℕ} (hp : p.Prime) (h5 : 5 ≤ p) :
    a (p - 1) = p ↔ ¬ Nat.Coprime (x (p - 3)) (p - 2) := by
  rw [at_prime hp, entry_iff hp h5]

end MathsFactory.OeisA135508
