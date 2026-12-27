import Mathlib
import MathsFactory.Erdos458.Statement

/-!
# Erdős 458: the claim implies a prime between the squares of any two primes

If primes `q < r` had no prime strictly between `q ^ 2` and `r ^ 2`, both squares would lie in
one prime gap `(p_k, p_{k+1})`, and then `lcm(1..p_{k+1}-1) ≥ q * r * lcm(1..p_k) > p_k * lcm(1..p_k)`.
So a proof of `Claim` would give a prime in `(p_n ^ 2, p_{n+1} ^ 2)` for every `n`, a weak form of
Brocard's (and Legendre's) conjecture, which is open.
-/

namespace MathsFactory.Erdos458

lemma lcm_upto_eq_lcmUpto (n : ℕ) : lcm_upto n = Nat.lcmUpto n := rfl

lemma rootPrime_eq_natPrime : (Prime : ℕ → Prop) = Nat.Prime :=
  funext fun _ => propext Nat.prime_iff.symm

/-- If `q ^ 2, r ^ 2 ∈ (a, b]` for distinct primes `q, r ≤ a`, then
`q * r * lcm(1..a)` divides `lcm(1..b)`. -/
lemma mul_mul_lcmUpto_dvd {q r a b : ℕ} (hq : q.Prime) (hr : r.Prime) (hqr : q ≠ r)
    (hqa : q ≤ a) (hra : r ≤ a) (haq : a < q ^ 2) (har : a < r ^ 2) (hab : a ≤ b)
    (hqb : q ^ 2 ≤ b) (hrb : r ^ 2 ≤ b) :
    q * r * Nat.lcmUpto a ∣ Nat.lcmUpto b := by
  have hq0 : q ≠ 0 := hq.ne_zero
  have hr0 : r ≠ 0 := hr.ne_zero
  have hL0 := Nat.lcmUpto_ne_zero a
  rw [← Nat.factorization_le_iff_dvd (by positivity) (Nat.lcmUpto_ne_zero b), Finsupp.le_def]
  intro t
  rw [Nat.factorization_mul (by positivity) hL0, Nat.factorization_mul hq0 hr0,
    hq.factorization, hr.factorization]
  simp only [FunLike.coe_add, Pi.add_apply, Finsupp.single_apply]
  by_cases ht : t.Prime
  · rw [Nat.factorization_lcmUpto _ ht, Nat.factorization_lcmUpto _ ht]
    have hmono : Nat.log t a ≤ Nat.log t b := Nat.log_mono_right hab
    by_cases htq : q = t
    · subst htq
      have h1 : Nat.log q a = 1 :=
        (Nat.log_eq_iff (Or.inl one_ne_zero)).2 ⟨by simpa using hqa, by simpa using haq⟩
      have h2 : 2 ≤ Nat.log q b := Nat.le_log_of_pow_le hq.one_lt hqb
      split_ifs <;> omega
    · by_cases htr : r = t
      · subst htr
        have h1 : Nat.log r a = 1 :=
          (Nat.log_eq_iff (Or.inl one_ne_zero)).2 ⟨by simpa using hra, by simpa using har⟩
        have h2 : 2 ≤ Nat.log r b := Nat.le_log_of_pow_le hr.one_lt hrb
        split_ifs <;> omega
      · split_ifs <;> omega
  · have hqt : q ≠ t := by rintro rfl; exact ht hq
    have hrt : r ≠ t := by rintro rfl; exact ht hr
    rw [Nat.factorization_eq_zero_of_not_prime _ ht, Nat.factorization_eq_zero_of_not_prime _ ht]
    split_ifs <;> omega

/-- **Partial result.** `Claim` implies that between the squares of any two primes `q < r`
there is a prime. -/
theorem claim_imp_prime_between_squares (h : Claim) {q r : ℕ} (hq : q.Prime) (hr : r.Prime)
    (hqr : q < r) : ∃ p, p.Prime ∧ q ^ 2 < p ∧ p < r ^ 2 := by
  by_contra hno
  push Not at hno
  have hinf : (Set.ofPred Nat.Prime).Infinite := Nat.infinite_setOfPred_prime
  have hq2 := hq.two_le
  have hqsq : ¬ (q ^ 2).Prime := Nat.Prime.not_prime_pow le_rfl
  have hrsq : ¬ (r ^ 2).Prime := Nat.Prime.not_prime_pow le_rfl
  -- `r < q ^ 2`, since otherwise `r` itself would be a prime in `(q ^ 2, r ^ 2)`
  have hrq : r < q ^ 2 := by
    by_contra hc
    push Not at hc
    have hlt : q ^ 2 < r := lt_of_le_of_ne hc (fun e => hqsq (e ▸ hr))
    have := hno r hr hlt
    nlinarith [hr.two_le]
  unfold Claim at h
  rw [rootPrime_eq_natPrime] at h
  set c := Nat.count Nat.Prime (q ^ 2) with hc_def
  have hc : 0 < c := by
    rw [hc_def, Nat.lt_nth_iff_count_lt hinf, Nat.nth_prime_zero_eq_two]
    nlinarith
  have hk := h (c - 1)
  rw [Nat.sub_add_cancel hc] at hk
  set a := Nat.nth Nat.Prime (c - 1) with ha_def
  set b := Nat.nth Nat.Prime c with hb_def
  have haq : a < q ^ 2 := Nat.nth_lt_of_lt_count (by omega)
  -- `q ^ 2 ≤ b`
  have hqb : q ^ 2 ≤ b := by
    by_contra hcon
    push Not at hcon
    have := (Nat.lt_nth_iff_count_lt hinf).2 hcon
    omega
  have hbprime : b.Prime := Nat.nth_mem_of_infinite hinf c
  have hqb' : q ^ 2 < b := lt_of_le_of_ne hqb (fun e => hqsq (e ▸ hbprime))
  have hrb : r ^ 2 < b := lt_of_le_of_ne (hno b hbprime hqb') (fun e => hrsq (e ▸ hbprime))
  -- primes below `q ^ 2` are at most `a`
  have below : ∀ s, s.Prime → s < q ^ 2 → s ≤ a := by
    intro s hs hsq
    have hcount : Nat.count Nat.Prime s < c := by
      rw [hc_def, Nat.lt_nth_iff_count_lt hinf, Nat.nth_count hs]
      exact hsq
    have := Nat.nth_monotone hinf (show Nat.count Nat.Prime s ≤ c - 1 by omega)
    rwa [Nat.nth_count hs] at this
  have hqa : q ≤ a := below q hq (by nlinarith)
  have hra : r ≤ a := below r hr hrq
  have hdvd := mul_mul_lcmUpto_dvd (b := b - 1) hq hr hqr.ne hqa hra haq
    (by nlinarith) (by omega) (by omega) (by omega)
  have hle := Nat.le_of_dvd (Nat.lcmUpto_pos _) hdvd
  have hL := Nat.lcmUpto_pos a
  have haqr : a < q * r := by nlinarith
  rw [lcm_upto_eq_lcmUpto, lcm_upto_eq_lcmUpto] at hk
  have : a * Nat.lcmUpto a < q * r * Nat.lcmUpto a := Nat.mul_lt_mul_of_pos_right haqr hL
  omega

end MathsFactory.Erdos458
