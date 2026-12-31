import Mathlib
import MathsFactory.Mo519623.ClaudeReductions

/-!
# mo-519623: the slices `a = 1` and `b = 1` have no solution (claude)

Elementary proof (no Catalan / Mihăilescu needed).

* Slice `a = 1`: `1 + b^(b+c) = c^(c+1)`. Take a prime `p ∣ c`. Then
  `b^(2(b+c)) ≡ 1 (mod p^(c+1))`, and the multiplicative order of `b` divides
  `gcd(2(b+c), φ(p^(c+1)))`, which divides `p - 1` (p odd) or `2` (p = 2).
  So `p^(c+1) ≤ b^(p-1) - 1 < c^(p-1) < p^(c+1)` (or `2^(c+1) ≤ b^2 - 1 < c^2 < 2^(c+1)`).
* Slice `b = 1`: `a^(a+1) + 1 = c^(c+a)` with `c < a`; the same with a prime `p ∣ a`.
-/

namespace MathsFactory.Mo519623

/-- Order argument: if `x^k = 1` modulo `p^s` then `x^gcd(k, φ(p^s)) = 1` modulo `p^s`. -/
theorem claude_gcd_pow_eq_one {p s x k : ℕ} (hp : p.Prime)
    (hx : Nat.Coprime x p) (h : (x : ZMod (p ^ (s + 1))) ^ k = 1) :
    (x : ZMod (p ^ (s + 1))) ^ (Nat.gcd k (p ^ s * (p - 1))) = 1 := by
  have ht : x ^ (p ^ s * (p - 1)) ≡ 1 [MOD p ^ (s + 1)] := by
    have := Nat.ModEq.pow_totient (x := x) (n := p ^ (s + 1)) (Nat.Coprime.pow_right _ hx)
    rwa [Nat.totient_prime_pow_succ hp] at this
  rw [← ZMod.natCast_eq_natCast_iff] at ht
  push_cast at ht
  rw [← orderOf_dvd_iff_pow_eq_one] at h ht ⊢
  exact Nat.dvd_gcd h ht

/-- `m^(p-1) < p^(m+1)` whenever the prime `p` divides `m > 0`. -/
theorem claude_bound {p m : ℕ} (hp : p.Prime) (hm : 0 < m) (hpm : p ∣ m) :
    m ^ (p - 1) < p ^ (m + 1) := by
  obtain ⟨t, rfl⟩ := hpm
  have hp2 := hp.two_le
  have ht : 0 < t := by
    rcases Nat.eq_zero_or_pos t with h0 | h0
    · subst h0; simp at hm
    · exact h0
  have ht1 : t ≤ p ^ (t - 1) := by
    have h1 : t - 1 < 2 ^ (t - 1) := Nat.lt_two_pow_self
    have h2 : 2 ^ (t - 1) ≤ p ^ (t - 1) := Nat.pow_le_pow_left hp2 _
    omega
  have e1 : (p - 1) + (t - 1) * (p - 1) = t * (p - 1) := by
    have : t = (t - 1) + 1 := by omega
    conv_rhs => rw [this]
    rw [Nat.add_mul, one_mul, Nat.add_comm]
  have e2 : t * (p - 1) ≤ p * t := by
    calc t * (p - 1) ≤ t * p := Nat.mul_le_mul_left _ (Nat.sub_le _ _)
      _ = p * t := Nat.mul_comm _ _
  calc (p * t) ^ (p - 1) = p ^ (p - 1) * t ^ (p - 1) := mul_pow _ _ _
    _ ≤ p ^ (p - 1) * (p ^ (t - 1)) ^ (p - 1) :=
        Nat.mul_le_mul_left _ (Nat.pow_le_pow_left ht1 _)
    _ = p ^ ((p - 1) + (t - 1) * (p - 1)) := by rw [← pow_mul, ← pow_add]
    _ = p ^ (t * (p - 1)) := by rw [e1]
    _ ≤ p ^ (p * t) := Nat.pow_le_pow_right hp.pos e2
    _ < p ^ (p * t + 1) := Nat.pow_lt_pow_right hp.one_lt (by omega)

/-- `m^2 < 2^(m+1)` for every `m`. -/
theorem claude_sq_lt_two_pow (m : ℕ) : m ^ 2 < 2 ^ (m + 1) := by
  induction m with
  | zero => norm_num
  | succ k ih =>
    rcases Nat.lt_or_ge k 3 with hk | hk
    · interval_cases k <;> norm_num
    · have h1 : (k + 1) ^ 2 ≤ 2 * k ^ 2 := by nlinarith [hk]
      have h2 : 2 ^ (k + 1 + 1) = 2 * 2 ^ (k + 1) := by rw [pow_succ]; ring
      omega

/-- Core lemma: no `2 ≤ x < m` with `x^k ≡ 1 (mod p^(m+1))` for a prime `p ∣ m`, when
`p ∤ k` (p odd) or `4 ∤ k` (p = 2). -/
theorem claude_core {p m x k : ℕ} (hp : p.Prime) (hm : 0 < m) (hpm : p ∣ m)
    (hx2 : 2 ≤ x) (hxm : x < m) (hx : Nat.Coprime x p)
    (hodd : p ≠ 2 → ¬ p ∣ k) (htwo : p = 2 → ¬ 4 ∣ k)
    (h : (x : ZMod (p ^ (m + 1))) ^ k = 1) : False := by
  set d := Nat.gcd k (p ^ m * (p - 1)) with hd
  have hd' : (x : ZMod (p ^ (m + 1))) ^ d = 1 := claude_gcd_pow_eq_one hp hx h
  have hp2 := hp.two_le
  have hdpos : 0 < d := Nat.gcd_pos_of_pos_right _
    (Nat.mul_pos (Nat.pow_pos hp.pos) (by omega))
  have hxd1 : 2 ≤ x ^ d := by
    calc 2 ≤ x := hx2
      _ = x ^ 1 := (pow_one x).symm
      _ ≤ x ^ d := Nat.pow_le_pow_right (by omega) hdpos
  -- `p^(m+1) ∣ x^d - 1`
  have hdvd : p ^ (m + 1) ∣ x ^ d - 1 := by
    have h1 : ((x ^ d : ℕ) : ZMod (p ^ (m + 1))) = ((1 : ℕ) : ZMod (p ^ (m + 1))) := by
      push_cast; exact hd'
    rw [ZMod.natCast_eq_natCast_iff] at h1
    exact (Nat.modEq_iff_dvd' (by omega)).mp h1.symm
  have hle : p ^ (m + 1) ≤ x ^ d - 1 := Nat.le_of_dvd (by omega) hdvd
  have hdk : d ∣ k := Nat.gcd_dvd_left _ _
  have hdm : d ∣ p ^ m * (p - 1) := Nat.gcd_dvd_right _ _
  by_cases hp2' : p = 2
  · subst hp2'
    -- `d ∣ 2^m`, and `4 ∤ d`, so `d ≤ 2`
    have hdm2 : d ∣ 2 ^ m := by simpa using hdm
    obtain ⟨j, -, hj⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hdm2
    have hj1 : j ≤ 1 := by
      by_contra hj2
      have h4 : 4 ∣ d := by
        rw [hj]
        have : (4 : ℕ) = 2 ^ 2 := by norm_num
        rw [this]
        exact Nat.pow_dvd_pow 2 (by omega)
      exact htwo rfl (dvd_trans h4 hdk)
    have hd2 : d ≤ 2 := by
      rw [hj]
      calc 2 ^ j ≤ 2 ^ 1 := Nat.pow_le_pow_right (by norm_num) hj1
        _ = 2 := by norm_num
    have h1 : x ^ d ≤ x ^ 2 := Nat.pow_le_pow_right (by omega) hd2
    have h2 : x ^ 2 < m ^ 2 := Nat.pow_lt_pow_left hxm (by norm_num)
    have h3 := claude_sq_lt_two_pow m
    omega
  · -- `p` odd: `d` is coprime to `p`, so `d ∣ p - 1`
    have hcop : Nat.Coprime d (p ^ m) := by
      apply Nat.Coprime.pow_right
      rw [Nat.coprime_comm, Nat.Prime.coprime_iff_not_dvd hp]
      intro hpd
      exact hodd hp2' (dvd_trans hpd hdk)
    have hdp : d ∣ p - 1 := Nat.Coprime.dvd_of_dvd_mul_left hcop hdm
    have hdle : d ≤ p - 1 := Nat.le_of_dvd (by omega) hdp
    have h1 : x ^ d ≤ x ^ (p - 1) := Nat.pow_le_pow_right (by omega) hdle
    have h2 : x ^ (p - 1) < m ^ (p - 1) := Nat.pow_lt_pow_left hxm (by omega)
    have h3 := claude_bound hp hm hpm
    omega

/-- **Slice `a = 1`**: `1^(1+b) + b^(b+c) = c^(c+1)` has no solution in positive integers. -/
theorem claude_slice_a_one {b c : ℕ} (hb : 0 < b) (hc : 0 < c)
    (h : 1 ^ (1 + b) + b ^ (b + c) = c ^ (c + 1)) : False := by
  have hbc := claude_b_lt_c Nat.one_pos hb hc h
  rw [one_pow] at h
  have hb2 : 2 ≤ b := by
    by_contra hb1
    have hb1' : b = 1 := by omega
    subst hb1'
    rw [one_pow] at h
    have h1 : c ^ 2 ≤ c ^ (c + 1) := Nat.pow_le_pow_right hc (by omega)
    have h2 : 2 ^ 2 ≤ c ^ 2 := Nat.pow_le_pow_left hbc 2
    omega
  obtain ⟨p, hp, hpc⟩ := Nat.exists_prime_and_dvd (show c ≠ 1 by omega)
  have hpow : p ^ (c + 1) ∣ c ^ (c + 1) := pow_dvd_pow_of_dvd hpc _
  have hpc1 : p ∣ c ^ (c + 1) := dvd_trans (dvd_pow_self p (by omega)) hpow
  have hpb : ¬ p ∣ b := by
    intro hpb
    have h1 : p ∣ b ^ (b + c) := dvd_pow hpb (by omega)
    rw [← h] at hpc1
    have h2 : p ∣ 1 := (Nat.dvd_add_left h1).mp hpc1
    exact hp.one_lt.ne' (Nat.dvd_one.mp h2)
  have hcop : Nat.Coprime b p := (Nat.Prime.coprime_iff_not_dvd hp).mpr hpb |>.symm
  -- in `ZMod (p^(c+1))`: `b^(b+c) = -1`, so `b^((b+c)*2) = 1`
  have hz : (b : ZMod (p ^ (c + 1))) ^ ((b + c) * 2) = 1 := by
    have h0 : ((c ^ (c + 1) : ℕ) : ZMod (p ^ (c + 1))) = 0 :=
      (ZMod.natCast_eq_zero_iff _ _).mpr hpow
    rw [← h] at h0
    push_cast at h0
    have h3 : (b : ZMod (p ^ (c + 1))) ^ (b + c) = -1 := by
      linear_combination h0
    rw [pow_mul, h3]; norm_num
  refine claude_core hp hc hpc hb2 hbc hcop ?_ ?_ hz
  · intro hp2 hpk
    rcases (Nat.Prime.dvd_mul hp).mp hpk with h1 | h1
    · exact hpb ((Nat.dvd_add_left hpc).mp h1)
    · have := Nat.le_of_dvd (by norm_num) h1
      have := hp.two_le
      omega
  · intro hp2 h4
    subst hp2
    have hbodd : ¬ 2 ∣ b := hpb
    omega

/-- **Slice `b = 1`**: `a^(a+1) + 1^(1+c) = c^(c+a)` has no solution in positive integers. -/
theorem claude_slice_b_one {a c : ℕ} (ha : 0 < a) (hc : 0 < c)
    (h : a ^ (a + 1) + 1 ^ (1 + c) = c ^ (c + a)) : False := by
  rcases claude_orderings ha Nat.one_pos hc h with ⟨hab, hbc⟩ | ⟨hbc, hca⟩
  · have ha1 : a = 1 := by omega
    subst ha1
    exact claude_slice_a_one Nat.one_pos hc h
  · rw [one_pow] at h
    have hc2 : 2 ≤ c := hbc
    obtain ⟨p, hp, hpa⟩ := Nat.exists_prime_and_dvd (show a ≠ 1 by omega)
    have hpow : p ^ (a + 1) ∣ a ^ (a + 1) := pow_dvd_pow_of_dvd hpa _
    have hpa1 : p ∣ a ^ (a + 1) := dvd_trans (dvd_pow_self p (by omega)) hpow
    have hpc : ¬ p ∣ c := by
      intro hpc
      have h1 : p ∣ c ^ (c + a) := dvd_pow hpc (by omega)
      rw [← h] at h1
      have h2 : p ∣ 1 := (Nat.dvd_add_right hpa1).mp h1
      exact hp.one_lt.ne' (Nat.dvd_one.mp h2)
    have hcop : Nat.Coprime c p := (Nat.Prime.coprime_iff_not_dvd hp).mpr hpc |>.symm
    have hz : (c : ZMod (p ^ (a + 1))) ^ (c + a) = 1 := by
      have h0 : ((a ^ (a + 1) : ℕ) : ZMod (p ^ (a + 1))) = 0 :=
        (ZMod.natCast_eq_zero_iff _ _).mpr hpow
      have h3 : ((c ^ (c + a) : ℕ) : ZMod (p ^ (a + 1))) =
          ((a ^ (a + 1) + 1 : ℕ) : ZMod (p ^ (a + 1))) := by rw [h]
      push_cast at h0 h3
      rw [h3, h0, zero_add]
    refine claude_core hp ha hpa hc2 hca hcop ?_ ?_ hz
    · intro _ hpk
      exact hpc ((Nat.dvd_add_left hpa).mp hpk)
    · intro hp2 h4
      subst hp2
      have hcodd : ¬ 2 ∣ c := hpc
      omega

end MathsFactory.Mo519623
