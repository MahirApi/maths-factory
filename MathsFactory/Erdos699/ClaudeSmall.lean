import Mathlib
import MathsFactory.Erdos699.Statement

/-!
# Erdős Problem 699: two elementary partial results (claude)

* `exists_prime_dvd_gcd`: for `1 ≤ i < j ≤ n / 2`, `gcd (C(n,i), C(n,j)) > 1` (Erdős–Szekeres),
  so some prime divides it. Hence the claim holds whenever `i ≤ 2` (`claim_of_le_two`).
* `claim_of_prime_window`: if a prime `p` lies in `(n - i, n]`, then `p` divides both binomial
  coefficients and `p ≥ i`. So any counterexample needs `n - i + 1, …, n` all composite.
-/

namespace MathsFactory.Erdos699

/-- `C(j,i) < C(n,i)` when `1 ≤ i ≤ j < n`. -/
lemma choose_lt_choose_of_lt {n i j : ℕ} (hi : 1 ≤ i) (hij : i ≤ j) (hjn : j < n) :
    Nat.choose j i < Nat.choose n i := by
  obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
  have hpos : 0 < Nat.choose j k := Nat.choose_pos (by omega)
  have hstep : Nat.choose (j + 1) (k + 1) = Nat.choose j k + Nat.choose j (k + 1) :=
    Nat.choose_succ_succ j k
  have hmono : Nat.choose (j + 1) (k + 1) ≤ Nat.choose n (k + 1) :=
    Nat.choose_le_choose (k + 1) (by omega)
  omega

/-- Erdős–Szekeres: for `1 ≤ i < j ≤ n / 2` the two binomial coefficients are not coprime,
so some prime divides their gcd. -/
theorem exists_prime_dvd_gcd {n i j : ℕ} (hi : 1 ≤ i) (hij : i < j) (hj : j ≤ n / 2) :
    ∃ p : ℕ, p.Prime ∧ p ∣ Nat.gcd (Nat.choose n i) (Nat.choose n j) := by
  apply Nat.exists_prime_and_dvd
  intro hcop
  -- C(n,j) * C(j,i) = C(n,i) * C(n-i, j-i)
  have hid : Nat.choose n j * Nat.choose j i = Nat.choose n i * Nat.choose (n - i) (j - i) :=
    Nat.choose_mul (n := n) hij.le
  have hdvd : Nat.choose n i ∣ Nat.choose n j * Nat.choose j i :=
    ⟨Nat.choose (n - i) (j - i), hid⟩
  have hdvd' : Nat.choose n i ∣ Nat.choose j i :=
    Nat.Coprime.dvd_of_dvd_mul_left hcop hdvd
  have hpos : 0 < Nat.choose j i := Nat.choose_pos hij.le
  have hle : Nat.choose n i ≤ Nat.choose j i := Nat.le_of_dvd hpos hdvd'
  have hlt : Nat.choose j i < Nat.choose n i :=
    choose_lt_choose_of_lt hi hij.le (by omega)
  omega

/-- The claim holds for every triple with `i ≤ 2`. -/
theorem claim_of_le_two {n i j : ℕ} (hi : 1 ≤ i) (hi2 : i ≤ 2) (hij : i < j)
    (hj : j ≤ n / 2) :
    ∃ p : ℕ, p.Prime ∧ i ≤ p ∧ p ∣ Nat.gcd (Nat.choose n i) (Nat.choose n j) := by
  obtain ⟨p, hp, hdvd⟩ := exists_prime_dvd_gcd hi hij hj
  exact ⟨p, hp, le_trans hi2 hp.two_le, hdvd⟩

/-- If some prime lies in the window `(n - i, n]`, the claim holds for `(n, i, j)`. -/
theorem claim_of_prime_window {n i j p : ℕ} (hij : i < j) (hj : j ≤ n / 2)
    (hp : p.Prime) (hlo : n - i < p) (hhi : p ≤ n) :
    ∃ q : ℕ, q.Prime ∧ i ≤ q ∧ q ∣ Nat.gcd (Nat.choose n i) (Nat.choose n j) := by
  have hj2 : 2 * j ≤ n := by omega
  have hdi : p ∣ Nat.choose n i := hp.dvd_choose (by omega) (by omega) hhi
  have hdj : p ∣ Nat.choose n j := hp.dvd_choose (by omega) (by omega) hhi
  exact ⟨p, hp, by omega, Nat.dvd_gcd hdi hdj⟩

/-- The claim restricted to `i ≤ 2`, in the shape of `Claim`. -/
theorem claim_small_i : ∀ n i j : ℕ, 1 ≤ i → i ≤ 2 → i < j → j ≤ n / 2 →
    ∃ p : ℕ, p.Prime ∧ i ≤ p ∧ p ∣ Nat.gcd (Nat.choose n i) (Nat.choose n j) :=
  fun _ _ _ hi hi2 hij hj => claim_of_le_two hi hi2 hij hj

end MathsFactory.Erdos699
