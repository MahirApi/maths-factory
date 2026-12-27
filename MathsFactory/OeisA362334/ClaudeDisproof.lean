import Mathlib
import MathsFactory.OeisA362334.Statement

/-!
# A362334: the first inequality of the conjecture fails (claude)

Counterexample at `n = N = 26619416115831391421890939462887402456740574508` (47 digits),
found by the Chinese remainder theorem (`experiments/oeis-A362334/claude/construct.py`):

* `2N - 1` is divisible by the 15 primes `5, 7, 11, 17, 23, 37, 41, 47, 61, 71, 73, 89, 101,
  103, 113`, and `2N + 1` by the 14 primes `3, 13, 19, 29, 31, 43, 53, 59, 67, 79, 83, 97, 107,
  109`. Euler's product over these primes is `< 0.48` in both cases, so
  `φ(2N-1) + φ(2N+1) ≤ 0.48 * (4N) = 0.96 * 2N`.
* `2N = 7496 * c₂` and `2N + 2 = 2 * c₄` where `c₂` and `c₄ = N + 1` have no divisor in
  `[2, 1000]`; then each prime factor is `≥ 1001`, there are at most `14` (resp. `15`) of them,
  and `φ(c) ≥ c * (1 - 1/1001)^k ≥ 0.98 * c`. With `φ(2N) = 3744 * φ(c₂)` and
  `φ(2N+2) = φ(c₄)` this gives `φ(2N) + φ(2N+2) ≥ 0.979 * 2N`.

Implementation note: every rewrite happens in generic lemmas (`phi_mul_of`, `upper`, `lower`,
`claim_at`, `final`) whose variables are only instantiated with the big constants at the end.
Rewriting directly in goals that contain the 47-digit literals made Lean hang (it compared
terms such as `2 * c₄` and `c₄` by unfolding the literals).

So `a(2N) > a(2N-1)`.
-/

namespace MathsFactory.OeisA362334

open Finset

/-- Upper bound from some known prime factors: `φ m ≤ m * ∏_{p ∈ S} (1 - 1/p)`. -/
lemma totient_le_of_subset (m : ℕ) (S : Finset ℕ) (hS : S ⊆ m.primeFactors) :
    (Nat.totient m : ℚ) ≤ m * ∏ p ∈ S, (1 - (p : ℚ)⁻¹) := by
  rw [Nat.totient_eq_mul_prod_factors]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  apply prod_le_prod_of_subset_of_le_one₀ hS
  · intro p hp
    have h1 : (1 : ℚ) ≤ p := by exact_mod_cast (Nat.pos_of_mem_primeFactors hp)
    have : (p : ℚ)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ h1
    linarith
  · intro p _ _
    have : (0 : ℚ) ≤ (p : ℚ)⁻¹ := by positivity
    linarith

/-- Lower bound when every prime factor exceeds `B` and `c < (B+1)^(k+1)`. -/
lemma totient_ge_of_large_factors (c B k : ℕ) (hc : c ≠ 0) (hB0 : 0 < B)
    (hB : ∀ p ∈ c.primeFactors, B < p) (hk : c < (B + 1) ^ (k + 1)) :
    (c : ℚ) * (1 - ((B : ℚ) + 1)⁻¹) ^ k ≤ Nat.totient c := by
  rw [Nat.totient_eq_mul_prod_factors]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  have hq0 : (0 : ℚ) ≤ 1 - ((B : ℚ) + 1)⁻¹ := by
    have : ((B : ℚ) + 1)⁻¹ ≤ 1 := inv_le_one_of_one_le₀ (by linarith [(Nat.cast_nonneg B : (0:ℚ) ≤ B)])
    linarith
  have hq1 : 1 - ((B : ℚ) + 1)⁻¹ ≤ 1 := by
    have : (0 : ℚ) ≤ ((B : ℚ) + 1)⁻¹ := by positivity
    linarith
  -- the number of prime factors is at most k
  have hcard : c.primeFactors.card ≤ k := by
    have h1 : (B + 1) ^ c.primeFactors.card ≤ ∏ p ∈ c.primeFactors, p :=
      pow_card_le_prod _ _ _ (fun p hp => hB p hp)
    have h2 : ∏ p ∈ c.primeFactors, p ≤ c :=
      Nat.le_of_dvd (Nat.pos_of_ne_zero hc) (Nat.prod_primeFactors_dvd c)
    have h3 : (B + 1) ^ c.primeFactors.card < (B + 1) ^ (k + 1) := lt_of_le_of_lt (h1.trans h2) hk
    have := (Nat.pow_lt_pow_iff_right (by omega : 1 < B + 1)).1 h3
    omega
  calc (1 - ((B : ℚ) + 1)⁻¹) ^ k ≤ (1 - ((B : ℚ) + 1)⁻¹) ^ c.primeFactors.card :=
        pow_le_pow_of_le_one hq0 hq1 hcard
    _ = ∏ _p ∈ c.primeFactors, (1 - ((B : ℚ) + 1)⁻¹) := by rw [prod_const]
    _ ≤ ∏ p ∈ c.primeFactors, (1 - (p : ℚ)⁻¹) := by
        apply prod_le_prod₀
        · intro _ _; exact hq0
        · intro p hp
          have hp' : (B : ℚ) + 1 ≤ p := by exact_mod_cast (hB p hp)
          have : (p : ℚ)⁻¹ ≤ ((B : ℚ) + 1)⁻¹ := inv_anti₀ (by positivity) hp'
          linarith

/-- No divisor in `[2, B]` means every prime factor exceeds `B`. -/
lemma primeFactors_gt (c B : ℕ) (h : ∀ d, d < B + 1 → 2 ≤ d → c % d ≠ 0) :
    ∀ p ∈ c.primeFactors, B < p := by
  intro p hp
  have hpr := Nat.prime_of_mem_primeFactors hp
  have hdvd := Nat.dvd_of_mem_primeFactors hp
  by_contra hle
  exact h p (by omega) hpr.two_le (Nat.mod_eq_zero_of_dvd hdvd)

/-! ## The counterexample -/

/-- The index `n` at which `a(2n) ≤ a(2n-1)` fails. -/
def N : ℕ := 26619416115831391421890939462887402456740574508

def m1 : ℕ := 53238832231662782843781878925774804913481149015  -- 2N - 1
def m2 : ℕ := 53238832231662782843781878925774804913481149016  -- 2N
def m3 : ℕ := 53238832231662782843781878925774804913481149017  -- 2N + 1
def m4 : ℕ := 53238832231662782843781878925774804913481149018  -- 2N + 2
def c2 : ℕ := 7102298856945408597089364851357364582908371      -- 2N = 7496 * c2
def c4 : ℕ := 26619416115831391421890939462887402456740574509  -- 2N + 2 = 2 * c4

def S1 : Finset ℕ := {5, 7, 11, 17, 23, 37, 41, 47, 61, 71, 73, 89, 101, 103, 113}
def S3 : Finset ℕ := {3, 13, 19, 29, 31, 43, 53, 59, 67, 79, 83, 97, 107, 109}

/-- `S1` consists of prime factors of `2N - 1`. -/
lemma S1_sub : S1 ⊆ m1.primeFactors := by
  intro p hp
  simp only [S1, Finset.mem_insert, Finset.mem_singleton] at hp
  rw [Nat.mem_primeFactors]
  rcases hp with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h <;> subst h <;>
    exact ⟨by norm_num, by norm_num [m1], by norm_num [m1]⟩

/-- `S3` consists of prime factors of `2N + 1`. -/
lemma S3_sub : S3 ⊆ m3.primeFactors := by
  intro p hp
  simp only [S3, Finset.mem_insert, Finset.mem_singleton] at hp
  rw [Nat.mem_primeFactors]
  rcases hp with h | h | h | h | h | h | h | h | h | h | h | h | h | h <;> subst h <;>
    exact ⟨by norm_num, by norm_num [m3], by norm_num [m3]⟩

lemma c2_large : ∀ p ∈ c2.primeFactors, 1000 < p :=
  primeFactors_gt c2 1000 (by unfold c2; decide +kernel)

lemma c4_large : ∀ p ∈ c4.primeFactors, 1000 < p :=
  primeFactors_gt c4 1000 (by unfold c4; decide +kernel)

/-! ## Generic glue (kept free of the big constants, so that no tactic ever compares
expressions built from them: `rw` on such goals can make Lean unfold the 47-digit literals). -/

lemma phi_mul_of (k c t : ℕ) (hk : Nat.totient k = t) (hc : Nat.Coprime k c) (m : ℕ)
    (hm : m = k * c) : Nat.totient m = t * Nat.totient c := by
  subst hm
  rw [Nat.totient_mul hc, hk]

lemma upper (m : ℕ) (M : ℚ) (hM : (m : ℚ) = M) (S : Finset ℕ) (hS : S ⊆ m.primeFactors)
    (P : ℚ) (hP : ∏ p ∈ S, (1 - (p : ℚ)⁻¹) ≤ P) : (Nat.totient m : ℚ) ≤ M * P := by
  rw [← hM]
  exact (totient_le_of_subset m S hS).trans (mul_le_mul_of_nonneg_left hP (Nat.cast_nonneg _))

lemma lower (c B k : ℕ) (C q : ℚ) (hC : (c : ℚ) = C) (hc : c ≠ 0) (hB0 : 0 < B)
    (hB : ∀ p ∈ c.primeFactors, B < p) (hk : c < (B + 1) ^ (k + 1))
    (hq : q ≤ (1 - ((B : ℚ) + 1)⁻¹) ^ k) : C * q ≤ Nat.totient c := by
  rw [← hC]
  exact (mul_le_mul_of_nonneg_left hq (Nat.cast_nonneg _)).trans
    (totient_ge_of_large_factors c B k hc hB0 hB hk)

lemma claim_at (h : Claim) (n : ℕ) (hn : 1 ≤ n) (p q r s c d t : ℕ)
    (hp : 2 * n = p) (hq : 2 * n + 2 = q) (hr : 2 * n - 1 = r) (hs : 2 * n - 1 + 2 = s)
    (hpc : Nat.totient p = t * Nat.totient c) (hqd : Nat.totient q = Nat.totient d) :
    t * Nat.totient c + Nat.totient d ≤ Nat.totient r + Nat.totient s := by
  have := (h n hn).1
  unfold a at this
  subst hp hq hr hs
  rw [← hpc, ← hqd]
  exact this

/-! ## The four totients -/

lemma phi8 : Nat.totient 8 = 4 := by
  simpa using Nat.totient_prime_pow_succ Nat.prime_two 2

lemma phi7496 : Nat.totient 7496 = 3744 := by
  have h := phi_mul_of 8 937 4 phi8 (by show Nat.gcd 8 937 = 1; rfl) 7496 (by norm_num)
  rw [h, Nat.totient_prime (by norm_num : Nat.Prime 937)]

lemma phi_m2 : Nat.totient m2 = 3744 * Nat.totient c2 :=
  phi_mul_of 7496 c2 3744 phi7496 (by show Nat.gcd 7496 c2 = 1; unfold c2; rfl) m2
    (by norm_num [m2, c2])

lemma phi_m4 : Nat.totient m4 = Nat.totient c4 := by
  have h := phi_mul_of 2 c4 1 Nat.totient_two (by show Nat.gcd 2 c4 = 1; unfold c4; rfl) m4
    (by norm_num [m4, c4])
  rw [Nat.one_mul] at h
  exact h

lemma P1_le : ∏ p ∈ S1, (1 - (p : ℚ)⁻¹) ≤ 48 / 100 := by
  simp only [S1]
  norm_num [Finset.prod_insert]

lemma P3_le : ∏ p ∈ S3, (1 - (p : ℚ)⁻¹) ≤ 48 / 100 := by
  simp only [S3]
  norm_num [Finset.prod_insert]

/-- `φ(2N-1) ≤ 0.48 * (2N-1)`. -/
lemma u1 : (Nat.totient m1 : ℚ) ≤ 53238832231662782843781878925774804913481149015 * (48 / 100) :=
  upper m1 _ (by norm_num [m1]) S1 S1_sub _ P1_le

/-- `φ(2N+1) ≤ 0.48 * (2N+1)`. -/
lemma u3 : (Nat.totient m3 : ℚ) ≤ 53238832231662782843781878925774804913481149017 * (48 / 100) :=
  upper m3 _ (by norm_num [m3]) S3 S3_sub _ P3_le

/-- `φ(c₂) ≥ 0.98 * c₂`. -/
lemma l2 : (7102298856945408597089364851357364582908371 : ℚ) * (98 / 100) ≤ Nat.totient c2 :=
  lower c2 1000 14 _ _ (by norm_num [c2]) (by norm_num [c2]) (by norm_num) c2_large
    (by norm_num [c2]) (by norm_num)

/-- `φ(c₄) ≥ 0.98 * c₄`. -/
lemma l4 : (26619416115831391421890939462887402456740574509 : ℚ) * (98 / 100) ≤ Nat.totient c4 :=
  lower c4 1000 15 _ _ (by norm_num [c4]) (by norm_num [c4]) (by norm_num) c4_large
    (by norm_num [c4]) (by norm_num)

/-- The final comparison, with the four totients as variables. -/
lemma final (x2 x4 y1 y3 : ℕ) (key : 3744 * x2 + x4 ≤ y1 + y3)
    (h1 : (y1 : ℚ) ≤ 53238832231662782843781878925774804913481149015 * (48 / 100))
    (h3 : (y3 : ℚ) ≤ 53238832231662782843781878925774804913481149017 * (48 / 100))
    (h2 : (7102298856945408597089364851357364582908371 : ℚ) * (98 / 100) ≤ x2)
    (h4 : (26619416115831391421890939462887402456740574509 : ℚ) * (98 / 100) ≤ x4) : False := by
  have hq : (3744 : ℚ) * x2 + x4 ≤ y1 + y3 := by exact_mod_cast key
  linarith

/-- **The conjecture of A362334 is false**: `a(2N) > a(2N-1)`. -/
theorem claude_not_claim : ¬ Claim := by
  intro h
  have key := claim_at h N (by norm_num [N]) m2 m4 m1 m3 c2 c4 3744
    (by norm_num [N, m2]) (by norm_num [N, m4]) (by norm_num [N, m1]) (by norm_num [N, m3])
    phi_m2 phi_m4
  exact final _ _ _ _ key u1 u3 l2 l4

end MathsFactory.OeisA362334
