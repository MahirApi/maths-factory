import Mathlib
import MathsFactory.OeisA347095.Statement

/-!
# Proof for OEIS A347095

Pillai's function `P = id * φ` is multiplicative, and its Dirichlet inverse is
`H = (μ·id) * ((μ·id) * ζ)`, also multiplicative. At primes `H p = -P p`, and for `e ≥ 2`,
`H (p^e) = (1 - p)^2 < p^e ≤ P (p^e)`. So `P n + H n = (1 + (-1)^ω(n)) P n` for squarefree `n`
and `P n + H n > 0` otherwise.
-/

namespace MathsFactory.OeisA347095

open ArithmeticFunction Finset
open scoped ArithmeticFunction.Moebius ArithmeticFunction.zeta

/-- `id` over `ℤ`. -/
abbrev I : ArithmeticFunction ℤ := ((ArithmeticFunction.id : ArithmeticFunction ℕ) :
  ArithmeticFunction ℤ)

/-- Euler's totient over `ℤ`. -/
abbrev Φ : ArithmeticFunction ℤ := ((totient : ArithmeticFunction ℕ) : ArithmeticFunction ℤ)

/-- `ζ` over `ℤ`. -/
abbrev Z : ArithmeticFunction ℤ := ((ζ : ArithmeticFunction ℕ) : ArithmeticFunction ℤ)

/-- `μ · id`, the Dirichlet inverse of `id`. -/
abbrev M : ArithmeticFunction ℤ := (μ : ArithmeticFunction ℤ).pmul I

/-- `C = M * ζ`, i.e. `C n = ∑_{d ∣ n} μ(d) d`. -/
abbrev C : ArithmeticFunction ℤ := M * Z

/-- The candidate inverse of Pillai's function. -/
abbrev H : ArithmeticFunction ℤ := M * C

theorem sum_gcd_range (n : ℕ) :
    ∑ k ∈ range n, ((n.gcd k : ℕ) : ℤ) = ∑ d ∈ n.divisors, (d : ℤ) * ((n / d).totient : ℤ) := by
  have hmaps : ∀ k ∈ range n, n.gcd k ∈ n.divisors := by
    intro k hk
    rw [Finset.mem_range] at hk
    exact Nat.mem_divisors.2 ⟨Nat.gcd_dvd_left n k, by omega⟩
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  apply sum_congr rfl
  intro d hd
  rw [Nat.totient_div_of_dvd (Nat.dvd_of_mem_divisors hd)]
  rw [sum_congr rfl (g := fun _ => (d : ℤ)) (fun k hk => by rw [(Finset.mem_filter.1 hk).2])]
  rw [sum_const, nsmul_eq_mul, mul_comm]

theorem sum_Icc_gcd (n : ℕ) :
    ∑ k ∈ Icc 1 n, ((k.gcd n : ℕ) : ℤ) = ∑ k ∈ range n, ((n.gcd k : ℕ) : ℤ) := by
  have h1 : ∑ k ∈ Icc 1 n, ((k.gcd n : ℕ) : ℤ) = ∑ k ∈ range n, ((n.gcd (k + 1) : ℕ) : ℤ) := by
    rw [← Finset.Ico_add_one_right_eq_Icc, Finset.sum_Ico_eq_sum_range]
    apply sum_congr (by simp)
    intro k _
    rw [Nat.gcd_comm, add_comm]
  have h2 := Finset.sum_range_succ (fun k => ((n.gcd k : ℕ) : ℤ)) n
  have h3 := Finset.sum_range_succ' (fun k => ((n.gcd k : ℕ) : ℤ)) n
  simp only [Nat.gcd_self, Nat.gcd_zero_right] at h2 h3
  rw [h1]
  linarith

theorem pillai_eq : pillai = I * Φ := by
  ext n
  rw [pillai_apply, ArithmeticFunction.mul_apply, Nat.sum_divisorsAntidiagonal (fun a b => I a * Φ b)]
  simp only [I, Φ, natCoe_apply, id_apply, totient_apply]
  rw [sum_Icc_gcd, sum_gcd_range]

theorem M_mul_I : M * I = 1 := by
  ext n
  rw [ArithmeticFunction.mul_apply]
  have key : ∀ x ∈ n.divisorsAntidiagonal,
      M x.1 * I x.2 = (n : ℤ) * ((μ : ArithmeticFunction ℤ) x.1 * Z x.2) := by
    intro x hx
    rw [Nat.mem_divisorsAntidiagonal] at hx
    obtain ⟨hmul, hn⟩ := hx
    have h2 : x.2 ≠ 0 := by
      rintro h
      rw [h, mul_zero] at hmul
      exact hn hmul.symm
    simp only [M, I, Z, pmul_apply, natCoe_apply, id_apply, zeta_apply, h2, ite_false]
    rw [← hmul]
    push_cast
    ring
  rw [sum_congr rfl key, ← mul_sum, ← ArithmeticFunction.mul_apply, moebius_mul_coe_zeta,
    ArithmeticFunction.one_apply]
  split_ifs with h <;> simp [h]

theorem Phi_eq : (μ : ArithmeticFunction ℤ) * I = Φ := by
  have h := coe_moebius_mul_coe_id (R := ℤ)
  rw [intCoe_int] at h
  exact h

theorem pillai_mul_H : pillai * H = 1 := by
  rw [pillai_eq, ← Phi_eq]
  calc I * ((μ : ArithmeticFunction ℤ) * I) * H
      = (M * I) * (M * I) * ((μ : ArithmeticFunction ℤ) * Z) := by
        simp only [H, C]; ring
    _ = 1 := by rw [M_mul_I, moebius_mul_coe_zeta]; ring

theorem pillaiInv_eq : pillaiInv = H := by
  have h1 : pillaiInv * pillai = 1 := dirichletInverse_mul_self pillai pillaiOneInvertible
  calc pillaiInv = pillaiInv * (pillai * H) := by rw [pillai_mul_H, mul_one]
    _ = (pillaiInv * pillai) * H := by ring
    _ = H := by rw [h1, one_mul]

theorem isMult_I : I.IsMultiplicative := isMultiplicative_id.natCast
theorem isMult_Z : Z.IsMultiplicative := isMultiplicative_zeta.natCast
theorem isMult_M : M.IsMultiplicative := isMultiplicative_moebius.pmul isMult_I
theorem isMult_C : C.IsMultiplicative := isMult_M.mul isMult_Z
theorem isMult_H : H.IsMultiplicative := isMult_M.mul isMult_C
theorem isMult_pillai : pillai.IsMultiplicative := by
  rw [pillai_eq]
  exact isMult_I.mul isMultiplicative_totient.natCast

theorem mul_apply_prime_pow (f g : ArithmeticFunction ℤ) {p : ℕ} (hp : p.Prime) (k : ℕ) :
    (f * g) (p ^ k) = ∑ i ∈ range (k + 1), f (p ^ i) * g (p ^ (k - i)) := by
  rw [ArithmeticFunction.mul_apply, Nat.sum_divisorsAntidiagonal (fun a b => f a * g b),
    Nat.sum_divisors_prime_pow hp]
  apply sum_congr rfl
  intro i hi
  rw [Finset.mem_range] at hi
  rw [Nat.pow_div (by omega) hp.pos]

theorem sum_M {p : ℕ} (hp : p.Prime) (j : ℕ) (u : ℕ → ℤ) :
    ∑ i ∈ range (j + 2), M (p ^ i) * u i = u 0 - p * u 1 := by
  rw [sum_range_succ', sum_range_succ']
  have hz : ∀ i ∈ range j, M (p ^ (i + 1 + 1)) * u (i + 1 + 1) = 0 := by
    intro i _
    simp [M, pmul_apply, moebius_apply_prime_pow hp (show i + 1 + 1 ≠ 0 by omega)]
  rw [sum_eq_zero hz]
  simp [M, pmul_apply, moebius_apply_prime hp]
  ring

theorem Z_pow {p : ℕ} (hp : p.Prime) (k : ℕ) : Z (p ^ k) = 1 := by
  simp [Z, natCoe_apply, zeta_apply, hp.ne_zero]

theorem C_pow_succ {p : ℕ} (hp : p.Prime) (j : ℕ) : C (p ^ (j + 1)) = 1 - p := by
  rw [C, mul_apply_prime_pow _ _ hp, sum_M hp j (fun i => Z (p ^ (j + 1 - i)))]
  simp only [Z_pow hp]
  ring

theorem C_one : C 1 = 1 := isMult_C.map_one

theorem H_pow_ss {p : ℕ} (hp : p.Prime) (j : ℕ) : H (p ^ (j + 2)) = (1 - p) ^ 2 := by
  rw [H, mul_apply_prime_pow _ _ hp, sum_M hp (j + 1) (fun i => C (p ^ (j + 2 - i)))]
  simp only [Nat.sub_zero, show j + 2 - 1 = j + 1 by omega, C_pow_succ hp]
  ring

theorem H_prime {p : ℕ} (hp : p.Prime) : H p = - pillai p := by
  have h : (pillai * H) (p ^ 1) = (1 : ArithmeticFunction ℤ) (p ^ 1) := by rw [pillai_mul_H]
  rw [mul_apply_prime_pow _ _ hp, ArithmeticFunction.one_apply, if_neg (by simpa using hp.ne_one)] at h
  rw [sum_range_succ, sum_range_succ, sum_range_zero] at h
  simp only [pow_zero, pow_one, Nat.sub_zero, Nat.sub_self, zero_add] at h
  rw [isMult_pillai.map_one, isMult_H.map_one] at h
  linarith

theorem pillai_ge (n : ℕ) : (n : ℤ) ≤ pillai n := by
  rw [pillai_apply]
  have : ∑ k ∈ Icc 1 n, (1 : ℤ) ≤ ∑ k ∈ Icc 1 n, ((k.gcd n : ℕ) : ℤ) := by
    apply sum_le_sum
    intro k hk
    rw [Finset.mem_Icc] at hk
    exact_mod_cast Nat.gcd_pos_of_pos_left n (by omega)
  simpa using this

theorem pp_bound {p : ℕ} (hp : p.Prime) (k : ℕ) (hk : 1 ≤ k) :
    0 < |H (p ^ k)| ∧ |H (p ^ k)| ≤ pillai (p ^ k) ∧
      (2 ≤ k → |H (p ^ k)| < pillai (p ^ k)) := by
  have hp2 : (2 : ℤ) ≤ p := by exact_mod_cast hp.two_le
  rcases Nat.lt_or_ge k 2 with hk2 | hk2
  · obtain rfl : k = 1 := by omega
    rw [pow_one, H_prime hp]
    have := pillai_ge p
    rw [abs_neg, abs_of_pos (by linarith)]
    refine ⟨by linarith, le_rfl, fun h => by omega⟩
  · obtain ⟨j, rfl⟩ : ∃ j, k = j + 2 := ⟨k - 2, by omega⟩
    rw [H_pow_ss hp]
    have hge := pillai_ge (p ^ (j + 2))
    push_cast at hge
    have hpow : (p : ℤ) ^ 2 ≤ (p : ℤ) ^ (j + 2) :=
      pow_le_pow_right₀ (by linarith) (by omega)
    have hsq : (0 : ℤ) < (1 - p) ^ 2 := by nlinarith
    rw [abs_of_pos hsq]
    have hlt : (1 - (p : ℤ)) ^ 2 < (p : ℤ) ^ 2 := by nlinarith
    refine ⟨hsq, by linarith, fun _ => by linarith⟩

theorem H_prod (s : Finset ℕ) (hs : ∀ p ∈ s, p.Prime) :
    H (∏ p ∈ s, p) = (-1) ^ s.card * pillai (∏ p ∈ s, p) := by
  rw [isMult_H.map_prod_of_prime s hs, isMult_pillai.map_prod_of_prime s hs]
  rw [prod_congr rfl (fun p hp => by rw [H_prime (hs p hp), neg_eq_neg_one_mul])]
  rw [prod_mul_distrib, prod_const]

theorem abs_H_lt (n : ℕ) (hn : n ≠ 0) (hsq : ¬ Squarefree n) : |H n| < pillai n := by
  rw [IsMultiplicative.multiplicative_factorization H isMult_H hn,
    IsMultiplicative.multiplicative_factorization pillai isMult_pillai hn,
    Nat.prod_factorization_eq_prod_primeFactors, Nat.prod_factorization_eq_prod_primeFactors,
    Finset.abs_prod]
  have hk : ∀ p ∈ n.primeFactors, p.Prime ∧ 1 ≤ n.factorization p := by
    intro p hp
    refine ⟨Nat.prime_of_mem_primeFactors hp, ?_⟩
    rw [← Nat.support_factorization, Finsupp.mem_support_iff] at hp
    omega
  apply prod_lt_prod₀
  · intro p hp
    exact (pp_bound (hk p hp).1 _ (hk p hp).2).1
  · intro p hp
    exact (pp_bound (hk p hp).1 _ (hk p hp).2).2.1
  · rw [Nat.squarefree_iff_factorization_le_one hn] at hsq
    push Not at hsq
    obtain ⟨p, hp⟩ := hsq
    have hmem : p ∈ n.primeFactors := by
      rw [← Nat.support_factorization, Finsupp.mem_support_iff]
      omega
    exact ⟨p, hmem, (pp_bound (hk p hmem).1 _ (hk p hmem).2).2.2 (by omega)⟩

theorem main : Claim := by
  intro n hn
  rw [pillaiInv_eq]
  constructor
  · intro h0
    by_cases hsq : Squarefree n
    · refine ⟨n.primeFactors, fun p hp => Nat.prime_of_mem_primeFactors hp, ?_,
        (Nat.prod_primeFactors_of_squarefree hsq).symm⟩
      by_contra hodd
      rw [Nat.not_odd_iff_even] at hodd
      have h1 := H_prod n.primeFactors (fun p hp => Nat.prime_of_mem_primeFactors hp)
      rw [Nat.prod_primeFactors_of_squarefree hsq, hodd.neg_one_pow, one_mul] at h1
      have h2 := pillai_ge n
      have h3 : (1 : ℤ) ≤ n := by exact_mod_cast hn
      linarith
    · have h1 := abs_H_lt n (by omega) hsq
      have h2 := neg_abs_le (H n)
      linarith
  · rintro ⟨s, hs, hodd, rfl⟩
    rw [H_prod s hs, hodd.neg_one_pow]
    ring

theorem proof : Claim := main

end MathsFactory.OeisA347095
