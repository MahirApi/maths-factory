import Mathlib
import MathsFactory.OeisA393124.Statement

/-!
# Proof of the A393124 comment

For `n ≥ 4` the least `k > n` with `rev n k = rev (n + 1) k` is `N = 2n² + 3n + 2`
(digits `2 3 2` in base `n`, `1 n 1` in base `n + 1`). Every `k` with `n < k < N` has two or
three digits in either base, and in each of the three ranges `k < n²`, `n² ≤ k < (n+1)²`,
`(n+1)² ≤ k < N` the digit equations force a contradiction through a divisibility argument
(`x * m = y` with `|y| < m` forces `x = 0`). The cases `n = 2, 3` are finite checks.
Every double palindrome `k` satisfies `rev n k = k = rev (n+1) k`, which pins `A048268 n`.
-/

namespace MathsFactory.OeisA393124

/-! ### Two integer facts -/

theorem small_mul (x m y : ℤ) (hm : 0 < m) (h : x * m = y) (h1 : -m < y) (h2 : y < m) :
    x = 0 := by
  rcases lt_trichotomy x 0 with hx | hx | hx
  · have : x ≤ -1 := by omega
    nlinarith
  · exact hx
  · have : 1 ≤ x := by omega
    nlinarith

theorem small_mul2 (x m y : ℤ) (hm : 0 < m) (h : x * m = y) (h1 : -m < y) (h2 : y < 2 * m) :
    x = 0 ∨ x = 1 := by
  have a : -1 < x := by
    by_contra hc
    have : x ≤ -1 := by omega
    nlinarith
  have b : x < 2 := by
    by_contra hc
    have : 2 ≤ x := by omega
    nlinarith
  omega

/-! ### The three ranges, as integer digit equations -/

/-- `k < n²`: two digits in both bases. -/
theorem caseA (n a b c d : ℤ) (hn : 4 ≤ n) (ha0 : 0 ≤ a) (ha : a < n) (hb0 : 1 ≤ b)
    (hb : b < n) (hd0 : 0 ≤ d) (hd : d ≤ n)
    (hk : a + n * b = d + (n + 1) * c) (hr : b + n * a = c + (n + 1) * d) : False := by
  have h1 : (a + b - c - d - 1) * (n + 2) = a + b - (n + 2) := by
    linear_combination hk + hr
  have hx := small_mul _ _ _ (by linarith) h1 (by linarith) (by linarith)
  have hab : a + b = n + 2 := by linear_combination (n + 2) * hx - h1
  have hcd : c + d = n + 1 := by linarith
  have h2 : (b - c - 1) * n = 1 - a := by linear_combination hk + hcd
  have hy := small_mul _ _ _ (by linarith) h2 (by linarith) (by linarith)
  have ha1 : a = 1 := by linear_combination h2 - n * hy
  linarith

/-- `n² ≤ k < (n+1)²`: three digits in base `n`, two in base `n + 1`. -/
theorem caseB (n p q r c d : ℤ) (hn : 4 ≤ n) (hr0 : 0 ≤ r) (hr : r < n) (hq0 : 0 ≤ q)
    (hq : q < n) (hp0 : 1 ≤ p) (hd0 : 0 ≤ d) (hd : d ≤ n)
    (hlt : r + n * (q + n * p) < (n + 1) * (n + 1))
    (hk : r + n * (q + n * p) = d + (n + 1) * c)
    (hrv : p + n * (q + n * r) = c + (n + 1) * d) : False := by
  have hp1 : p = 1 := by
    have : p < 2 := by
      by_contra hc
      push_neg at hc
      have e1 : n * n * 2 ≤ n * n * p := mul_le_mul_of_nonneg_left hc (by positivity)
      have e2 : 0 ≤ n * q := mul_nonneg (by linarith) hq0
      nlinarith
    omega
  subst hp1
  have h1 : ((r - 1) * n - (d - c)) * n = r - 1 := by linear_combination hrv - hk
  have hx := small_mul _ _ _ (by linarith) h1 (by linarith) (by linarith)
  have hr1 : r = 1 := by linear_combination n * hx - h1
  subst hr1
  have hdc : d = c := by linear_combination -hx
  rw [hdc] at hk
  have h2 : (n - 2 + q - c) * (n + 2) = 2 * q - 5 := by linear_combination hk
  rcases small_mul2 _ _ _ (by linarith) h2 (by linarith) (by linarith) with h | h
  · rw [h] at h2
    have : 2 * q = 5 := by linarith
    omega
  · rw [h] at h2
    have h3 : 2 * q = n + 7 := by linarith
    have hm : n * (2 * q) = n * (n + 7) := by rw [h3]
    nlinarith

/-- `(n+1)² ≤ k < 2n² + 3n + 2`: three digits in both bases. -/
theorem caseC (n p q r e f g : ℤ) (hn : 4 ≤ n) (hr0 : 0 ≤ r) (hr : r < n) (hq0 : 0 ≤ q)
    (hq : q < n) (hp0 : 1 ≤ p) (he0 : 0 ≤ e) (he : e ≤ n) (hf0 : 0 ≤ f) (hf : f ≤ n)
    (hg0 : 1 ≤ g)
    (hlt : r + n * (q + n * p) < 2 * n ^ 2 + 3 * n + 2)
    (hk : r + n * (q + n * p) = f + (n + 1) * (e + (n + 1) * g))
    (hrv : p + n * (q + n * r) = g + (n + 1) * (e + (n + 1) * f)) : False := by
  have hg1 : g = 1 := by
    have : g < 2 := by
      by_contra hc
      push_neg at hc
      have e1 : (n + 1) * (n + 1) * 2 ≤ (n + 1) * (n + 1) * g :=
        mul_le_mul_of_nonneg_left hc (by positivity)
      have e2 : 0 ≤ (n + 1) * e := mul_nonneg (by linarith) he0
      have e3 : 0 ≤ n * q := mul_nonneg (by linarith) hq0
      have e4 : 0 ≤ n * n * p := mul_nonneg (by positivity) (by linarith)
      nlinarith
    omega
  subst hg1
  have h1 : ((r - p) * (n - 1) - (f - 1) * (n + 1)) * (n + 1) = 1 - f := by
    linear_combination hrv - hk
  have hx := small_mul _ _ _ (by linarith) h1 (by linarith) (by linarith)
  have hf1 : f = 1 := by linear_combination h1 - (n + 1) * hx
  subst hf1
  have hrp : r = p := by
    have h3 : (r - p) * (n - 1) = 0 := by linear_combination hx
    rcases mul_eq_zero.mp h3 with h | h
    · linarith
    · linarith
  rw [hrp] at hk hlt
  have hp3 : p < 3 := by
    by_contra hc
    push_neg at hc
    have e1 : n * n * 3 ≤ n * n * p := mul_le_mul_of_nonneg_left hc (by positivity)
    have e3 : 0 ≤ n * q := mul_nonneg (by linarith) hq0
    nlinarith
  have hp : p = 1 ∨ p = 2 := by omega
  rcases hp with hp | hp
  · subst hp
    have h2 : (q - 2 - e) * n = e + 1 := by linear_combination hk
    rcases small_mul2 _ _ _ (by linarith) h2 (by linarith) (by linarith) with h | h
    · rw [h] at h2; linarith
    · rw [h] at h2; linarith
  · subst hp
    have h2 : (n + q - 2 - e) * n = e := by linear_combination hk
    rcases small_mul2 _ _ _ (by linarith) h2 (by linarith) (by linarith) with h | h
    · rw [h] at h2; linarith
    · rw [h] at h2
      have hq3 : q = 3 := by linarith
      subst hq3
      nlinarith

/-! ### Digits of two- and three-digit numbers -/

theorem rev2 (b x y : ℕ) (hb : 2 ≤ b) (hx : x < b) (hy0 : 0 < y) (hy : y < b) :
    rev b (x + b * y) = y + b * x := by
  unfold rev
  rw [Nat.digits_add b (by omega) x y hx (Or.inr (by omega)),
    Nat.digits_of_lt b y (by omega) hy]
  simp [Nat.ofDigits_cons]

theorem rev3 (b x y z : ℕ) (hb : 2 ≤ b) (hx : x < b) (hy : y < b) (hz0 : 0 < z)
    (hz : z < b) : rev b (x + b * (y + b * z)) = z + b * (y + b * x) := by
  have hbz : 0 < b * z := Nat.mul_pos (by omega) hz0
  unfold rev
  rw [Nat.digits_add b (by omega) x _ hx (Or.inr (by omega)),
    Nat.digits_add b (by omega) y z hy (Or.inr (by omega)),
    Nat.digits_of_lt b z (by omega) hz]
  simp [Nat.ofDigits_cons]

theorem dec2 (b k : ℕ) (hb : 2 ≤ b) (h1 : b ≤ k) (h2 : k < b * b) :
    ∃ x y, x < b ∧ 0 < y ∧ y < b ∧ k = x + b * y :=
  ⟨k % b, k / b, Nat.mod_lt _ (by omega), Nat.div_pos h1 (by omega),
    (Nat.div_lt_iff_lt_mul (by omega)).mpr h2, (Nat.mod_add_div k b).symm⟩

theorem dec3 (b k : ℕ) (hb : 2 ≤ b) (h1 : b * b ≤ k) (h2 : k < b * b * b) :
    ∃ x y z, x < b ∧ y < b ∧ 0 < z ∧ z < b ∧ k = x + b * (y + b * z) := by
  refine ⟨k % b, k / b % b, k / b / b, Nat.mod_lt _ (by omega), Nat.mod_lt _ (by omega),
    ?_, ?_, ?_⟩
  · rw [Nat.div_div_eq_div_mul]; exact Nat.div_pos h1 (by positivity)
  · rw [Nat.div_div_eq_div_mul]; exact (Nat.div_lt_iff_lt_mul (by positivity)).mpr (by rw [← Nat.mul_assoc]; exact h2)
  · rw [Nat.mod_add_div (k / b) b, Nat.mod_add_div k b]

/-! ### No solution below `2n² + 3n + 2` for `n ≥ 4` -/

theorem no_small (n k : ℕ) (hn : 4 ≤ n) (hk1 : n < k) (hk2 : k < 2 * n ^ 2 + 3 * n + 2) :
    rev n k ≠ rev (n + 1) k := by
  intro h
  have hN3 : 2 * n ^ 2 + 3 * n + 2 ≤ n * n * n := by nlinarith
  have hcube : n * n * n ≤ (n + 1) * (n + 1) * (n + 1) :=
    Nat.mul_le_mul (Nat.mul_le_mul (Nat.le_succ n) (Nat.le_succ n)) (Nat.le_succ n)
  have hsq : n * n ≤ (n + 1) * (n + 1) := Nat.mul_le_mul (Nat.le_succ n) (Nat.le_succ n)
  by_cases hA : k < n * n
  · obtain ⟨a, b, ha, hb0, hb, rfl⟩ := dec2 n k (by omega) hk1.le hA
    obtain ⟨d, c, hd, hc0, hc, hkc⟩ := dec2 (n + 1) (a + n * b) (by omega) (by omega)
      (by omega)
    rw [rev2 n a b (by omega) ha hb0 hb, hkc, rev2 (n + 1) d c (by omega) hd hc0 hc] at h
    have hk' : ((a : ℤ) + n * b) = d + (n + 1) * c := by exact_mod_cast hkc
    have hr' : ((b : ℤ) + n * a) = c + (n + 1) * d := by exact_mod_cast h
    exact caseA n a b c d (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)
      (by omega) hk' hr'
  by_cases hB : k < (n + 1) * (n + 1)
  · obtain ⟨r, q, p, hr, hq, hp0, hp, rfl⟩ := dec3 n k (by omega) (by omega) (by omega)
    obtain ⟨d, c, hd, hc0, hc, hkc⟩ := dec2 (n + 1) (r + n * (q + n * p)) (by omega)
      (by omega) hB
    rw [rev3 n r q p (by omega) hr hq hp0 hp, hkc, rev2 (n + 1) d c (by omega) hd hc0 hc] at h
    have hk' : ((r : ℤ) + n * (q + n * p)) = d + (n + 1) * c := by exact_mod_cast hkc
    have hr' : ((p : ℤ) + n * (q + n * r)) = c + (n + 1) * d := by exact_mod_cast h
    have hlt : ((r : ℤ) + n * (q + n * p)) < (n + 1) * (n + 1) := by exact_mod_cast hB
    exact caseB n p q r c d (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)
      (by omega) (by omega) hlt hk' hr'
  · obtain ⟨r, q, p, hr, hq, hp0, hp, rfl⟩ := dec3 n k (by omega) (by omega) (by omega)
    obtain ⟨f, e, g, hf, he, hg0, hg, hkc⟩ := dec3 (n + 1) (r + n * (q + n * p)) (by omega)
      (by omega) (by omega)
    rw [rev3 n r q p (by omega) hr hq hp0 hp, hkc,
      rev3 (n + 1) f e g (by omega) hf he hg0 hg] at h
    have hk' : ((r : ℤ) + n * (q + n * p)) = f + (n + 1) * (e + (n + 1) * g) := by
      exact_mod_cast hkc
    have hr' : ((p : ℤ) + n * (q + n * r)) = g + (n + 1) * (e + (n + 1) * f) := by
      exact_mod_cast h
    have hlt : ((r : ℤ) + n * (q + n * p)) < 2 * n ^ 2 + 3 * n + 2 := by exact_mod_cast hk2
    exact caseC n p q r e f g (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)
      (by omega) (by omega) (by omega) (by omega) (by omega) hlt hk' hr'

/-! ### Palindromes and `A048268` -/

theorem rev_of_pal (b k : ℕ) (h : (Nat.digits b k).reverse = Nat.digits b k) : rev b k = k := by
  unfold rev
  rw [h, Nat.ofDigits_digits]

/-- If `M` is a double palindrome above `n` and every `k > n` with equal reversals is `≥ M`,
then `A048268 n = M` and `M` is the least such `k`. -/
theorem key (n M : ℕ) (hM : n < M) (h1 : (Nat.digits n M).reverse = Nat.digits n M)
    (h2 : (Nat.digits (n + 1) M).reverse = Nat.digits (n + 1) M)
    (hlow : ∀ k, n < k → rev n k = rev (n + 1) k → M ≤ k) :
    IsLeast {k : ℕ | n < k ∧ rev n k = rev (n + 1) k} (A048268 n) := by
  have hmem : M ∈ {k : ℕ | n < k ∧ (Nat.digits n k).reverse = Nat.digits n k ∧
      (Nat.digits (n + 1) k).reverse = Nat.digits (n + 1) k} := ⟨hM, h1, h2⟩
  have hA : A048268 n = M := by
    unfold A048268
    apply le_antisymm (Nat.sInf_le hmem)
    apply le_csInf ⟨M, hmem⟩
    rintro k ⟨hk, hk1, hk2⟩
    exact hlow k hk (by rw [rev_of_pal _ _ hk1, rev_of_pal _ _ hk2])
  rw [hA]
  refine ⟨⟨hM, by rw [rev_of_pal _ _ h1, rev_of_pal _ _ h2]⟩, ?_⟩
  rintro k ⟨hk, hk'⟩
  exact hlow k hk hk'

theorem main_ge4 (n : ℕ) (hn : 4 ≤ n) :
    IsLeast {k : ℕ | n < k ∧ rev n k = rev (n + 1) k} (A048268 n) := by
  have e1 : 2 * n ^ 2 + 3 * n + 2 = 2 + n * (3 + n * 2) := by ring
  have e2 : 2 * n ^ 2 + 3 * n + 2 = 1 + (n + 1) * (n + (n + 1) * 1) := by ring
  have d1 : Nat.digits n (2 * n ^ 2 + 3 * n + 2) = [2, 3, 2] := by
    rw [e1, Nat.digits_add n (by omega) 2 _ (by omega) (Or.inl (by omega)),
      Nat.digits_add n (by omega) 3 2 (by omega) (Or.inl (by omega)),
      Nat.digits_of_lt n 2 (by omega) (by omega)]
  have d2 : Nat.digits (n + 1) (2 * n ^ 2 + 3 * n + 2) = [1, n, 1] := by
    rw [e2, Nat.digits_add (n + 1) (by omega) 1 _ (by omega) (Or.inl (by omega)),
      Nat.digits_add (n + 1) (by omega) n 1 (by omega) (Or.inr (by omega)),
      Nat.digits_of_lt (n + 1) 1 (by omega) (by omega)]
  apply key n (2 * n ^ 2 + 3 * n + 2) (by nlinarith) (by rw [d1]; rfl) (by rw [d2]; rfl)
  intro k hk hr
  by_contra hc
  exact no_small n k hn hk (by omega) hr

theorem main_3 : IsLeast {k : ℕ | 3 < k ∧ rev 3 k = rev (3 + 1) k} (A048268 3) := by
  apply key 3 10 (by norm_num) (by norm_num) (by norm_num)
  intro k hk hr
  by_contra hc
  interval_cases k <;> norm_num [rev, Nat.ofDigits_cons] at hr

theorem main_2 : IsLeast {k : ℕ | 2 < k ∧ rev 2 k = rev 3 k} 47 := by
  refine ⟨⟨by norm_num, by norm_num [rev, Nat.ofDigits_cons]⟩, ?_⟩
  rintro k ⟨hk, hr⟩
  by_contra hc
  interval_cases k <;> norm_num [rev, Nat.ofDigits_cons] at hr

theorem proof : Claim := by
  refine ⟨fun n hn => ?_, main_2⟩
  rcases Nat.lt_or_ge n 4 with h | h
  · obtain rfl : n = 3 := by omega
    exact main_3
  · exact main_ge4 n h

end MathsFactory.OeisA393124
