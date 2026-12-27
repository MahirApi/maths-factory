import MathsFactory.OeisA330590.Statement

/-!
Proof of the OEIS A330590 conjecture `T(n,1) = 2^A067513(n-1)`.

Fix `n ≥ 2` and let `P` be the set of primes `p` with `(p - 1) ∣ (n - 1)`; these are exactly the
numbers `d + 1` with `d ∣ n - 1` and `d + 1` prime, so `|P| = A067513(n - 1)`. Let `g = ∏ P`.

* Each `p ∈ P` divides every `x ^ n - x` (Fermat), so `g` does (the primes are coprime).
* If `m > 0` divides every `x ^ n - x`, then
  - `m` is squarefree: if `p * p ∣ m`, then `p * p ∣ p ^ n - p` and `p * p ∣ p ^ n`, so
    `p * p ∣ p`, which is impossible;
  - every prime `p ∣ m` is in `P`: `u ^ (n - 1) = 1` for every unit `u` of `ZMod p`, and the
    exponent of the cyclic group `(ZMod p)ˣ` is `p - 1`.
  So `m = ∏ primeFactors m` divides `g`.
* Hence the counted set is the set of divisors of the squarefree number `g`, which has
  `2 ^ |P|` elements.
-/

namespace MathsFactory.OeisA330590

open Finset

/-- The primes `p` with `(p - 1) ∣ (n - 1)`, written as `d + 1` for the divisors `d` of `n - 1`
with `d + 1` prime. -/
def goodPrimes (n : ℕ) : Finset ℕ :=
  ((Nat.divisors (n - 1)).filter (fun d => (d + 1).Prime)).image (· + 1)

lemma card_goodPrimes (n : ℕ) : (goodPrimes n).card = A067513 (n - 1) := by
  unfold goodPrimes A067513
  exact card_image_of_injective _ (add_left_injective 1)

lemma mem_goodPrimes {n p : ℕ} (hn : 2 ≤ n) :
    p ∈ goodPrimes n ↔ p.Prime ∧ (p - 1) ∣ (n - 1) := by
  unfold goodPrimes
  simp only [mem_image, mem_filter, Nat.mem_divisors]
  constructor
  · rintro ⟨d, ⟨⟨hd, -⟩, hp⟩, rfl⟩
    exact ⟨hp, by simpa using hd⟩
  · rintro ⟨hp, hd⟩
    refine ⟨p - 1, ⟨⟨hd, by omega⟩, ?_⟩, ?_⟩
    · rwa [Nat.sub_add_cancel hp.one_lt.le]
    · exact Nat.sub_add_cancel hp.one_lt.le

/-- Fermat: if `(p - 1) ∣ (n - 1)` then `p ∣ x ^ n - x` for every integer `x`. -/
lemma prime_dvd {n p : ℕ} (hn : 1 ≤ n) (hp : p.Prime) (hd : (p - 1) ∣ (n - 1)) (x : ℤ) :
    (p : ℤ) ∣ x ^ n - x := by
  have := Fact.mk hp
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
  push_cast
  rw [sub_eq_zero]
  by_cases hx : (x : ZMod p) = 0
  · rw [hx, zero_pow (by omega)]
  · obtain ⟨c, hc⟩ := hd
    have h1 : (x : ZMod p) ^ (n - 1) = 1 := by
      rw [hc, pow_mul, ZMod.pow_card_sub_one_eq_one hx, one_pow]
    calc (x : ZMod p) ^ n = (x : ZMod p) ^ (n - 1) * x := by
          rw [← pow_succ, Nat.sub_add_cancel hn]
      _ = x := by rw [h1, one_mul]

/-- If a prime `p` divides every `x ^ n - x`, then `(p - 1) ∣ (n - 1)`. -/
lemma dvd_of_prime_dvd {n p : ℕ} (hn : 1 ≤ n) (hp : p.Prime)
    (h : ∀ x : ℤ, (p : ℤ) ∣ x ^ n - x) : (p - 1) ∣ (n - 1) := by
  have := Fact.mk hp
  have key : ∀ a : ZMod p, a ^ n = a := by
    intro a
    have h0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ p).mpr (h (a.cast : ℤ))
    rw [Int.cast_sub, Int.cast_pow, ZMod.intCast_zmod_cast] at h0
    exact sub_eq_zero.mp h0
  have hu : ∀ u : (ZMod p)ˣ, u ^ (n - 1) = 1 := by
    intro u
    have h1 : (u : ZMod p) ^ (n - 1) * u = 1 * u := by
      rw [← pow_succ, Nat.sub_add_cancel hn, one_mul, key]
    have h2 : (u : ZMod p) ^ (n - 1) = 1 := mul_right_cancel₀ u.ne_zero h1
    exact Units.ext (by rw [Units.val_pow_eq_pow_val, Units.val_one]; exact h2)
  have hexp := Monoid.exponent_dvd_of_forall_pow_eq_one hu
  rwa [IsCyclic.exponent_eq_card, Nat.card_eq_fintype_card, ZMod.card_units p] at hexp

/-- If `m` divides every `x ^ n - x` (with `n ≥ 2`), then `m` is squarefree. -/
lemma squarefree_of_forall {n m : ℕ} (hn : 2 ≤ n) (h : ∀ x : ℤ, (m : ℤ) ∣ x ^ n - x) :
    Squarefree m := by
  rw [Nat.squarefree_iff_prime_squarefree]
  intro p hp hpp
  have hp' : p.Prime := hp
  have h1 : ((p * p : ℕ) : ℤ) ∣ (p : ℤ) ^ n - p :=
    (Int.natCast_dvd_natCast.mpr hpp).trans (h p)
  have h2 : ((p * p : ℕ) : ℤ) ∣ (p : ℤ) ^ n := by
    rw [Nat.cast_mul, ← sq]
    exact pow_dvd_pow _ hn
  have h3 : ((p * p : ℕ) : ℤ) ∣ (p : ℤ) := by
    have h4 := dvd_sub h2 h1
    rwa [sub_sub_cancel] at h4
  have h5 : p * p ∣ p := by exact_mod_cast h3
  have h6 := Nat.le_of_dvd hp'.pos h5
  nlinarith [hp'.two_le]

/-- The product of the good primes. -/
def g (n : ℕ) : ℕ := ∏ p ∈ goodPrimes n, p

lemma g_ne_zero {n : ℕ} (hn : 2 ≤ n) : g n ≠ 0 :=
  prod_ne_zero_iff.2 fun _ hp => ((mem_goodPrimes hn).1 hp).1.ne_zero

lemma g_dvd {n : ℕ} (hn : 2 ≤ n) (x : ℤ) : (g n : ℤ) ∣ x ^ n - x := by
  unfold g
  push_cast
  apply Finset.prod_dvd_of_coprime
  · intro p hp q hq hpq
    have hp' := ((mem_goodPrimes hn).1 hp).1
    have hq' := ((mem_goodPrimes hn).1 hq).1
    exact Nat.isCoprime_iff_coprime.mpr ((Nat.coprime_primes hp' hq').mpr hpq)
  · intro p hp
    obtain ⟨hp', hd⟩ := (mem_goodPrimes hn).1 hp
    exact prime_dvd (by omega) hp' hd x

/-- The counted numbers are exactly the divisors of `g n`. -/
lemma mem_iff {n m : ℕ} (hn : 2 ≤ n) :
    (0 < m ∧ ∀ x : ℤ, (m : ℤ) ∣ x ^ n - x) ↔ m ∈ (g n).divisors := by
  rw [Nat.mem_divisors]
  constructor
  · rintro ⟨-, h⟩
    refine ⟨?_, g_ne_zero hn⟩
    rw [← Nat.prod_primeFactors_of_squarefree (squarefree_of_forall hn h)]
    unfold g
    refine Finset.prod_dvd_prod_of_subset _ _ _ fun p hp => ?_
    have hp' := Nat.prime_of_mem_primeFactors hp
    have hpm := Nat.dvd_of_mem_primeFactors hp
    rw [mem_goodPrimes hn]
    exact ⟨hp', dvd_of_prime_dvd (by omega) hp' fun x =>
      (Int.natCast_dvd_natCast.mpr hpm).trans (h x)⟩
  · rintro ⟨hd, hg⟩
    exact ⟨Nat.pos_of_dvd_of_pos hd (Nat.pos_of_ne_zero hg), fun x =>
      (Int.natCast_dvd_natCast.mpr hd).trans (g_dvd hn x)⟩

/-- `g n` is a product of `|goodPrimes n|` distinct primes, so it has `2 ^ |goodPrimes n|`
divisors. -/
lemma card_divisors_g {n : ℕ} (hn : 2 ≤ n) :
    (g n).divisors.card = 2 ^ (goodPrimes n).card := by
  have hprime : ∀ p ∈ goodPrimes n, p.Prime := fun p hp => ((mem_goodPrimes hn).1 hp).1
  have hsq : Squarefree (g n) := squarefree_of_forall hn (g_dvd hn)
  have hpf : (g n).primeFactors = goodPrimes n := Nat.primeFactors_prod hprime
  rw [Nat.card_divisors (g_ne_zero hn), hpf, ← prod_const]
  refine Finset.prod_congr rfl fun p hp => ?_
  rw [Nat.factorization_eq_one_of_squarefree hsq (hprime p hp) (dvd_prod_of_mem _ hp)]

theorem proof : Claim := by
  intro n hn
  have hset : {m : ℕ | 0 < m ∧ ∀ x : ℤ, (m : ℤ) ∣ x ^ n - x ^ 1} = ↑(g n).divisors := by
    ext m
    simp only [pow_one, Set.mem_ofPred_eq, Finset.mem_coe]
    exact mem_iff hn
  unfold T
  rw [hset, Set.ncard_coe_finset, card_divisors_g hn, card_goodPrimes]

end MathsFactory.OeisA330590
