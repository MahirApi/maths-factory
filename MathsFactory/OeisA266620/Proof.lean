import Mathlib
import MathsFactory.OeisA266620.Statement

/-!
# Proof of OEIS A266620 (Israel's comment): least non-divisor of n! is the next prime

Let `p` be the least prime `> n`. Every `m ≤ n` divides `n!` and `p` does not.
For `n < m < p`, `m` is composite and (Bertrand) `m < 2n`; write `m = a * b` with
`a = minFac m ≤ b`. Then `b < n`. If `a < b`, `a * b ∣ n!`. If `a = b`, then for
`a ≥ 4` we get `2a ≤ n` and `a * a ∣ a * (2a) ∣ n!`; `a = 3` forces `n ≥ 7`
(since 7 is prime) and `9 ∣ 18 ∣ n!`; `a = 2` forces `n = 3`, the exception.
-/

namespace MathsFactory.OeisA266620

lemma nextPrime_spec (n : ℕ) : (nextPrime n).Prime ∧ n < nextPrime n := by
  obtain ⟨p, hp1, hp2⟩ := Nat.exists_infinite_primes (n + 1)
  have hne : ({p : ℕ | p.Prime ∧ n < p} : Set ℕ).Nonempty :=
    ⟨p, show p ∈ {p : ℕ | p.Prime ∧ n < p} from ⟨hp2, by omega⟩⟩
  exact Nat.sInf_mem hne

lemma nextPrime_le {n q : ℕ} (hq : q.Prime) (hnq : n < q) : nextPrime n ≤ q :=
  Nat.sInf_le (show q ∈ {p : ℕ | p.Prime ∧ n < p} from ⟨hq, hnq⟩)

lemma mul_dvd_factorial {a b n : ℕ} (ha : 0 < a) (hab : a < b) (hbn : b ≤ n) :
    a * b ∣ n.factorial := by
  obtain ⟨c, rfl⟩ : ∃ c, b = c + 1 := ⟨b - 1, by omega⟩
  have h1 : a ∣ c.factorial := Nat.dvd_factorial ha (by omega)
  have h3 : (c + 1).factorial ∣ n.factorial := Nat.factorial_dvd_factorial hbn
  have h4 : a * (c + 1) ∣ (c + 1).factorial := by
    rw [Nat.factorial_succ, mul_comm a]
    exact mul_dvd_mul_left _ h1
  exact h4.trans h3

lemma dvd_of_lt_nextPrime {n m : ℕ} (hn : 1 ≤ n) (hn3 : n ≠ 3) (hm : 0 < m)
    (hmp : m < nextPrime n) : m ∣ n.factorial := by
  by_cases hmn : m ≤ n
  · exact Nat.dvd_factorial hm hmn
  replace hmn : n < m := by omega
  obtain ⟨q, hq, hnq, hq2⟩ := Nat.exists_prime_lt_and_le_two_mul n (by omega)
  have hp2 : nextPrime n ≤ 2 * n := (nextPrime_le hq hnq).trans hq2
  have hmprime : ¬ m.Prime := fun h => absurd (nextPrime_le h hmn) (by omega)
  have hm1 : m ≠ 1 := by omega
  have ha : (m.minFac).Prime := Nat.minFac_prime hm1
  have hsq : m.minFac ^ 2 ≤ m := Nat.minFac_sq_le_self hm hmprime
  obtain ⟨b, hb⟩ := Nat.minFac_dvd m
  generalize m.minFac = a at ha hsq hb
  subst hb
  have ha2 : 2 ≤ a := ha.two_le
  have hab : a ≤ b := by
    by_contra h
    replace h : b < a := by omega
    nlinarith
  have h2b : 2 * b ≤ a * b := Nat.mul_le_mul ha2 (le_refl b)
  have hbn : b < n := by omega
  rcases Nat.lt_or_ge a b with hlt | hge
  · exact mul_dvd_factorial (by omega) hlt (by omega)
  have hba : b = a := by omega
  rw [hba] at hmp hmn ⊢
  clear hba hab hge h2b hbn hsq
  rcases (show a = 2 ∨ a = 3 ∨ 4 ≤ a by omega) with rfl | rfl | h4
  · have h3 := nextPrime_le (by norm_num : Nat.Prime 3) (show n < 3 by omega)
    omega
  · by_cases h6 : n ≤ 6
    · have h7 := nextPrime_le (by norm_num : Nat.Prime 7) (show n < 7 by omega)
      omega
    · have h18 : 3 * 6 ∣ n.factorial := mul_dvd_factorial (by norm_num) (by norm_num) (by omega)
      exact (show 3 * 3 ∣ 3 * 6 by norm_num).trans h18
  · have h4a : 4 * a ≤ a * a := Nat.mul_le_mul h4 (le_refl a)
    have h2a : 2 * a ≤ n := by omega
    exact (mul_dvd_mul_left a (dvd_mul_left a 2)).trans
      (mul_dvd_factorial (by omega) (by omega) h2a)

theorem proof : Claim := by
  intro n hn hn3
  obtain ⟨hp, hnp⟩ := nextPrime_spec n
  apply a_eq_of hp.pos
  · rw [hp.dvd_factorial]
    omega
  · intro j hj hj0
    exact dvd_of_lt_nextPrime hn hn3 hj0 hj

end MathsFactory.OeisA266620
