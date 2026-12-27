import MathsFactory.OeisA367175.Statement

/-!
Proof of the A367175 conjecture: `{k : a(k) ∣ sigma(k)} = {1, 2, 3, 6, 14, 15, 35}`.

Idea (claude-opus-5-5). Write `sopf n` for the sum of the distinct prime factors of `n`. Then
`a(n) = sigma(n) - 2 sopf(n)`. If `a(n) ∣ sigma(n)` and `n > 1`, then `sigma(n) ≤ 4 sopf(n)`
(if `a(n) < 0` this is clear; if `sigma(n) = c a(n)` with `c ≥ 2` it follows from
`(c - 1) sigma(n) = 2 c sopf(n)`; `c = 1` forces `sopf(n) = 0`, so `n = 1`).
Splitting off the smallest prime `p` of `n` as `n = p^e m` with `p ∤ m` shows that
`sigma(n) ≤ 4 sopf(n)` only for `n` prime, `n = 4`, or `n = p q` with primes `p < q` and
`p ∈ {2, 3}` or `(p, q) = (5, 7)`. Each family is finished by a divisibility bound and a finite
check.
-/

namespace MathsFactory.OeisA367175

open ArithmeticFunction
open scoped ArithmeticFunction.sigma

/-- The sum of the distinct prime factors of `n` (A008472). -/
def sopf (n : ℕ) : ℕ := ∑ p ∈ n.primeFactors, p

lemma filter_prime_divisors (n : ℕ) : n.divisors.filter Nat.Prime = n.primeFactors := by
  ext p
  simp only [Finset.mem_filter, Nat.mem_divisors, Nat.mem_primeFactors]
  tauto

/-- The formula from the entry: `sigma(n) - a(n) = 2 * A008472(n)`. -/
lemma a_eq (n : ℕ) : a n = (σ 1 n : ℤ) - 2 * (sopf n : ℤ) := by
  unfold a sopf
  rw [sigma_one_apply, ← filter_prime_divisors]
  push_cast
  rw [Finset.sum_filter, Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro d _
  split_ifs <;> ring

lemma sigma_prime {p : ℕ} (hp : p.Prime) : σ 1 p = p + 1 := by
  have h := sigma_one_apply_prime_pow (i := 1) hp
  simp only [pow_one, Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty,
    pow_zero] at h
  omega

lemma sopf_prime {p : ℕ} (hp : p.Prime) : sopf p = p := by
  simp [sopf, hp.primeFactors]

lemma sopf_one : sopf 1 = 0 := by simp [sopf]

lemma sigma_one_one : σ 1 1 = 1 := isMultiplicative_sigma.map_one

lemma sigma_pow_ge {p e k : ℕ} (hp : p.Prime) (hk : k ≤ e) :
    ∑ j ∈ Finset.range (k + 1), p ^ j ≤ σ 1 (p ^ e) := by
  rw [sigma_one_apply_prime_pow hp]
  exact Finset.sum_le_sum_of_subset (fun x hx => by simp at hx ⊢; omega)

/-- For a composite `m`, the divisors `1`, `m` and the primes dividing `m` are distinct. -/
lemma sigma_ge_composite {m : ℕ} (h1 : 1 < m) (hm : ¬ m.Prime) :
    1 + m + sopf m ≤ σ 1 m := by
  rw [sigma_one_apply, sopf]
  have hsub : insert 1 (insert m m.primeFactors) ⊆ m.divisors := by
    intro d hd
    simp only [Finset.mem_insert, Nat.mem_primeFactors] at hd
    rw [Nat.mem_divisors]
    rcases hd with rfl | rfl | ⟨_, hd, hm0⟩
    · exact ⟨one_dvd _, by omega⟩
    · exact ⟨dvd_rfl, by omega⟩
    · exact ⟨hd, hm0⟩
  have h1m : (1 : ℕ) ∉ insert m m.primeFactors := by
    simp only [Finset.mem_insert, Nat.mem_primeFactors]
    rintro (h | ⟨h, _⟩)
    · omega
    · exact Nat.not_prime_one h
  have hmm : m ∉ m.primeFactors := fun h => hm (Nat.prime_of_mem_primeFactors h)
  calc 1 + m + ∑ p ∈ m.primeFactors, p = ∑ d ∈ insert 1 (insert m m.primeFactors), d := by
        rw [Finset.sum_insert h1m, Finset.sum_insert hmm]; ring
    _ ≤ ∑ d ∈ m.divisors, d := Finset.sum_le_sum_of_subset hsub

lemma sum_le_prod_of_two_le (s : Finset ℕ) (hs : ∀ x ∈ s, 2 ≤ x) :
    ∑ x ∈ s, x ≤ ∏ x ∈ s, x := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.prod_insert ha]
    have h2a := hs a (Finset.mem_insert_self a s)
    have ih' := ih (fun x hx => hs x (Finset.mem_insert_of_mem hx))
    rcases s.eq_empty_or_nonempty with rfl | ⟨b, hb⟩
    · simp
    · have h2b : 2 ≤ ∑ x ∈ s, x :=
        (hs b (Finset.mem_insert_of_mem hb)).trans
          (Finset.single_le_sum (f := fun x => x) (fun _ _ => Nat.zero_le _) hb)
      nlinarith

lemma sopf_le {m : ℕ} (hm : m ≠ 0) : sopf m ≤ m :=
  (sum_le_prod_of_two_le _ (fun _ hp => (Nat.prime_of_mem_primeFactors hp).two_le)).trans
    (Nat.le_of_dvd (Nat.pos_of_ne_zero hm) (Nat.prod_primeFactors_dvd m))

lemma two_le_sopf {n : ℕ} (hn : 1 < n) : 2 ≤ sopf n := by
  obtain ⟨p, hp⟩ := Nat.nonempty_primeFactors.2 hn
  exact (Nat.prime_of_mem_primeFactors hp).two_le.trans
    (Finset.single_le_sum (f := fun x => x) (fun _ _ => Nat.zero_le _) hp)

lemma sopf_pow_mul {p e m : ℕ} (hp : p.Prime) (he : e ≠ 0) (hm : m ≠ 0) (hpm : ¬ p ∣ m) :
    sopf (p ^ e * m) = p + sopf m := by
  unfold sopf
  rw [Nat.primeFactors_mul (pow_ne_zero e hp.ne_zero) hm, Nat.primeFactors_prime_pow he hp,
    Finset.sum_union, Finset.sum_singleton]
  rw [Finset.disjoint_singleton_left]
  exact fun h => hpm (Nat.dvd_of_mem_primeFactors h)

lemma sigma_pow_mul {p e m : ℕ} (hp : p.Prime) (hpm : ¬ p ∣ m) :
    σ 1 (p ^ e * m) = σ 1 (p ^ e) * σ 1 m :=
  isMultiplicative_sigma.map_mul_of_coprime
    (Nat.Coprime.pow_left e ((Nat.Prime.coprime_iff_not_dvd hp).2 hpm))

lemma sigma_mul_primes {p q : ℕ} (hp : p.Prime) (hq : q.Prime) (hpq : p ≠ q) :
    σ 1 (p * q) = (p + 1) * (q + 1) := by
  have hpq' : ¬ p ∣ q := fun h => hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h)
  have h := sigma_pow_mul (e := 1) hp hpq'
  rw [pow_one] at h
  rw [h, sigma_prime hp, sigma_prime hq]

lemma sopf_mul_primes {p q : ℕ} (hp : p.Prime) (hq : q.Prime) (hpq : p ≠ q) :
    sopf (p * q) = p + q := by
  have hpq' : ¬ p ∣ q := fun h => hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h)
  have h := sopf_pow_mul (e := 1) hp one_ne_zero hq.ne_zero hpq'
  rw [pow_one] at h
  rw [h, sopf_prime hq]

/-- The structural step: `sigma(n) ≤ 4 sopf(n)` only for `n` prime, `4`, or `p q` with
`p ∈ {2, 3}` or `(p, q) = (5, 7)`. -/
lemma key {n : ℕ} (hn : 0 < n) (h : σ 1 n ≤ 4 * sopf n) :
    n.Prime ∨ n = 4 ∨ ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p < q ∧ n = p * q ∧
      (p = 2 ∨ p = 3 ∨ (p = 5 ∧ q = 7)) := by
  have hn1 : 1 < n := by
    by_contra hle
    have : n = 1 := by omega
    subst this
    rw [sigma_one_one, sopf_one] at h
    omega
  set p := n.minFac with hp_def
  have hp : p.Prime := Nat.minFac_prime (by omega)
  have hmin : ∀ q, q.Prime → q ∣ n → p ≤ q := fun q hq hqn => Nat.minFac_le_of_dvd hq.two_le hqn
  have hpn : p ∣ n := Nat.minFac_dvd n
  clear_value p
  clear hp_def
  obtain ⟨e, m, hpm, hnm⟩ := Nat.exists_eq_pow_mul_and_not_dvd (by omega : n ≠ 0) p hp.one_lt.ne'
  subst hnm
  have hm0 : m ≠ 0 := by rintro rfl; simp at hn
  have he : e ≠ 0 := by
    rintro rfl
    rw [pow_zero, one_mul] at hpn
    exact hpm hpn
  rw [sigma_pow_mul hp hpm, sopf_pow_mul hp he hm0 hpm] at h
  have hσp : p + 1 ≤ σ 1 (p ^ e) := by
    have := sigma_pow_ge (k := 1) hp (by omega : 1 ≤ e)
    simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, pow_zero,
      pow_one] at this
    omega
  have hp2 := hp.two_le
  rcases Nat.lt_or_ge m 2 with hm1 | hm2
  · -- m = 1: n is a prime power
    have hm1' : m = 1 := by omega
    subst hm1'
    rw [sigma_one_one, sopf_one, mul_one, add_zero] at h
    rcases Nat.lt_or_ge e 2 with he1 | he2
    · have : e = 1 := by omega
      subst this
      left
      simpa using hp
    · have h2 := sigma_pow_ge (k := 2) hp he2
      simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, pow_zero,
        pow_one] at h2
      have hp2' : p ≤ 2 := by nlinarith
      have hpeq : p = 2 := by omega
      subst hpeq
      rcases Nat.lt_or_ge e 3 with he3 | he3
      · have : e = 2 := by omega
        subst this
        right; left; norm_num
      · have h3 := sigma_pow_ge (k := 3) hp he3
        norm_num [Finset.sum_range_succ] at h3
        omega
  · by_cases hmp : m.Prime
    · -- m = q is a prime larger than p
      rw [sigma_prime hmp, sopf_prime hmp] at h
      have hpm' : p < m := by
        have hle : p ≤ m := hmin m hmp (Dvd.intro_left _ rfl)
        rcases Nat.lt_or_ge p m with hlt | hge
        · exact hlt
        · have hpm_eq : p = m := by omega
          subst hpm_eq
          exact absurd dvd_rfl hpm
      rcases Nat.lt_or_ge e 2 with he1 | he2
      · have : e = 1 := by omega
        subst this
        rw [pow_one] at h ⊢
        rw [sigma_prime hp] at h
        right; right
        refine ⟨p, m, hp, hmp, hpm', rfl, ?_⟩
        have hp5 : p ≤ 5 := by
          by_contra hcon
          push Not at hcon
          have hm7 : 7 ≤ m := by omega
          nlinarith
        interval_cases p
        · left; rfl
        · right; left; rfl
        · exact absurd hp (by norm_num)
        · right; right
          refine ⟨rfl, ?_⟩
          have hm7 : m ≤ 7 := by nlinarith
          interval_cases m
          · exact absurd hmp (by norm_num)
          · rfl
      · exfalso
        have h2 := sigma_pow_ge (k := 2) hp he2
        simp only [Finset.sum_range_succ, Finset.range_zero, Finset.sum_empty, pow_zero,
          pow_one] at h2
        have hX := Nat.mul_le_mul_right (m + 1) h2
        have h1 : 4 * m ≤ p ^ 2 * m := Nat.mul_le_mul_right m (by nlinarith)
        have h2' : 2 * m ≤ p * m := Nat.mul_le_mul_right m hp2
        have h3 : 2 * p ≤ p ^ 2 := by nlinarith
        nlinarith
    · -- m composite: impossible
      exfalso
      have hm4 : 4 ≤ m := by
        by_contra hlt
        interval_cases m <;> norm_num at hmp
      have hσm := sigma_ge_composite (by omega) hmp
      have hsm := sopf_le hm0
      have hX := Nat.mul_le_mul hσp hσm
      have h1 : p * 4 ≤ p * m := Nat.mul_le_mul_left p hm4
      have h2 : 2 * sopf m ≤ p * sopf m := Nat.mul_le_mul_right _ hp2
      nlinarith

/-- `a(n) ∣ sigma(n)` with `n > 1` forces `sigma(n) ≤ 4 sopf(n)`. -/
lemma bound {k : ℕ} (hk : 1 < k) (h : (σ 1 k : ℤ) - 2 * (sopf k : ℤ) ∣ (σ 1 k : ℤ)) :
    σ 1 k ≤ 4 * sopf k := by
  have hS : 0 < σ 1 k := sigma_pos 1 k (by omega)
  have hs2 := two_le_sopf hk
  obtain ⟨c, hc⟩ := h
  have hS' : (0 : ℤ) < σ 1 k := by exact_mod_cast hS
  have hs2' : (2 : ℤ) ≤ sopf k := by exact_mod_cast hs2
  suffices hz : (σ 1 k : ℤ) ≤ 4 * (sopf k : ℤ) by exact_mod_cast hz
  rcases lt_or_ge ((σ 1 k : ℤ) - 2 * (sopf k : ℤ)) 1 with hlt | hge
  · linarith
  · -- a(k) ≥ 1, so c ≥ 1; c = 1 is impossible and c ≥ 2 gives the bound
    have hc1 : 1 ≤ c := by
      by_contra hc0
      push Not at hc0
      nlinarith
    rcases eq_or_lt_of_le hc1 with hc1' | hc2
    · subst hc1'
      linarith
    · by_contra hgt
      push Not at hgt
      have hc2' : (0 : ℤ) ≤ c - 2 := by omega
      have hm1 := mul_lt_mul_of_pos_right hgt (by omega : (0 : ℤ) < c - 1)
      nlinarith [mul_nonneg (by linarith : (0 : ℤ) ≤ (sopf k : ℤ)) hc2']

theorem proof : Claim := by
  ext k
  simp only [Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_singleton_iff]
  constructor
  · rintro ⟨hk, hdvd0⟩
    have hdvd := hdvd0
    rw [a_eq] at hdvd
    rcases Nat.lt_or_ge k 2 with hk1 | hk2
    · left; omega
    have hb := bound (by omega) hdvd
    rcases key hk hb with hkp | rfl | ⟨p, q, hp, hq, hpq, rfl, hcase⟩
    · -- k prime: (1 - k) ∣ (k + 1), so (k - 1) ∣ 2
      rw [sigma_prime hkp, sopf_prime hkp] at hdvd
      push_cast at hdvd
      have h2 : (k : ℤ) - 1 ∣ 2 := by
        have h1 : (k : ℤ) - 1 ∣ (k : ℤ) + 1 := by
          have : (k : ℤ) + 1 - 2 * k = -((k : ℤ) - 1) := by ring
          rw [this, neg_dvd] at hdvd
          exact hdvd
        have := dvd_sub h1 (dvd_refl ((k : ℤ) - 1))
        rwa [show (k : ℤ) + 1 - ((k : ℤ) - 1) = 2 by ring] at this
      have hk3 := Int.le_of_dvd (by norm_num) h2
      have hk3' : k ≤ 3 := by omega
      interval_cases k
      · right; left; rfl
      · right; right; left; rfl
    · revert hdvd0
      decide +kernel
    · rw [sigma_mul_primes hp hq hpq.ne, sopf_mul_primes hp hq hpq.ne] at hdvd
      push_cast at hdvd
      rcases hcase with rfl | rfl | ⟨rfl, rfl⟩
      · -- k = 2q: (q - 1) ∣ 3(q + 1), so (q - 1) ∣ 6
        have h1 : (q : ℤ) - 1 ∣ 3 * ((q : ℤ) + 1) := by
          convert hdvd using 1 <;> push_cast <;> ring
        have h6 : (q : ℤ) - 1 ∣ 6 := by
          have := dvd_sub h1 (dvd_mul_left ((q : ℤ) - 1) 3)
          rwa [show 3 * ((q : ℤ) + 1) - 3 * ((q : ℤ) - 1) = 6 by ring] at this
        have hq7 := Int.le_of_dvd (by norm_num) h6
        have hq7' : q ≤ 7 := by omega
        interval_cases q <;> first
          | (norm_num at hq; done)
          | (revert hdvd0; decide +kernel)
      · -- k = 3q: 2(q - 1) ∣ 4(q + 1), so 2(q - 1) ∣ 8
        have h1 : 2 * ((q : ℤ) - 1) ∣ 4 * ((q : ℤ) + 1) := by
          convert hdvd using 1 <;> push_cast <;> ring
        have h8 : 2 * ((q : ℤ) - 1) ∣ 8 := by
          have := dvd_sub h1 (dvd_mul_left (2 * ((q : ℤ) - 1)) 2)
          rwa [show 4 * ((q : ℤ) + 1) - 2 * (2 * ((q : ℤ) - 1)) = 8 by ring] at this
        have hq5 := Int.le_of_dvd (by norm_num) h8
        have hq5' : q ≤ 5 := by omega
        interval_cases q <;> first
          | (norm_num at hq; done)
          | (revert hdvd0; decide +kernel)
      · norm_num
  · rintro (rfl | rfl | rfl | rfl | rfl | rfl | rfl) <;> exact ⟨by norm_num, by decide +kernel⟩

end MathsFactory.OeisA367175
