import MathsFactory.OeisA394431.Statement

/-!
Proof of the A394431 formula. Write `c = (n + 1) / 2` (that is, ceiling(n/2)) and
`b₀ = (n + 2) / 2` (that is, ceiling((n+1)/2)).

* In a base `b` with `n < 2b` and `b < n`, `n` has the two digits `1, n - b`, so its digit sum
  is `n - b + 1`. This is `c` for `b = b₀` and smaller for `b > b₀`.
* In a base `b ≥ 2` with `2b ≤ n`, `digitSum b n = n % b + digitSum b (n / b) ≤ n % b + n / b`,
  and an elementary inequality shows this is `< c` once `n ≥ 9` (for `b = 2` use the digit
  formula twice: `digitSum 2 n ≤ 1 + 1 + n / 4`).

So `b₀` is the unique base with the largest digit sum, and in particular the smallest.
-/

namespace MathsFactory.OeisA394431

/-- The first digit splits off: `digitSum b n = n % b + digitSum b (n / b)`. -/
lemma digitSum_eq (b n : ℕ) (hb : 1 < b) : digitSum b n = n % b + digitSum b (n / b) := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [digitSum]
  · simp [digitSum, Nat.digits_def' hb hn]

lemma digitSum_le (b n : ℕ) : digitSum b n ≤ n := Nat.digit_sum_le b n

/-- Two-digit case: for `b < n < 2b` the digit sum is `n - b + 1`. -/
lemma digitSum_two_digits (b n : ℕ) (h1 : b ≤ n) (h2 : n < 2 * b) (hb : 1 < b) :
    digitSum b n = n - b + 1 := by
  rw [digitSum_eq b n hb]
  have hq : n / b = 1 := by
    rw [Nat.div_eq_iff (by omega)]; omega
  have hr : n % b = n - b := by
    have := Nat.div_add_mod n b
    rw [hq] at this; omega
  rw [hq, hr]
  simp [digitSum, Nat.digits_of_lt b 1 one_ne_zero hb]

/-- In a base `b ≥ 2` with `2b ≤ n` the digit sum of `n ≥ 9` is below `(n + 1) / 2`. -/
lemma digitSum_small_base (b n : ℕ) (hb : 1 < b) (h2 : 2 * b ≤ n) (hn : 9 ≤ n) :
    digitSum b n < (n + 1) / 2 := by
  have hdiv := Nat.div_add_mod n b
  have hmod := Nat.mod_lt n (show 0 < b by omega)
  rcases Nat.lt_or_ge b 3 with hb3 | hb3
  · -- base 2: digitSum 2 n ≤ n % 2 + (n / 2) % 2 + n / 4
    have hb2 : b = 2 := by omega
    subst hb2
    rw [digitSum_eq 2 n hb, digitSum_eq 2 (n / 2) hb]
    have h3 := digitSum_le 2 (n / 2 / 2)
    have h4 : n % 2 < 2 := Nat.mod_lt n (by norm_num)
    have h5 : n / 2 % 2 < 2 := Nat.mod_lt _ (by norm_num)
    omega
  · rw [digitSum_eq b n hb]
    have h3 := digitSum_le b (n / b)
    set q := n / b with hq
    set r := n % b with hr
    have hq2 : 2 ≤ q := by
      rw [hq, Nat.le_div_iff_mul_le (by omega)]; omega
    -- it suffices that r + 2q + 1 ≤ b q
    suffices hkey : r + 2 * q + 1 ≤ b * q by omega
    rcases Nat.lt_or_ge q 3 with hq3 | hq3
    · have : q = 2 := by omega
      rw [this] at hdiv ⊢
      omega
    · obtain ⟨b', rfl⟩ : ∃ b', b = b' + 3 := ⟨b - 3, by omega⟩
      obtain ⟨q', hq'⟩ : ∃ q', q = q' + 3 := ⟨q - 3, by omega⟩
      rw [hq'] at hdiv ⊢
      nlinarith [Nat.zero_le (b' * q')]

lemma ceil_eq (n : ℕ) : ⌈((n : ℚ) + 1) / 2⌉₊ = (n + 2) / 2 := by
  rcases Nat.even_or_odd' n with ⟨k, rfl | rfl⟩
  · rw [show (2 * k + 2) / 2 = k + 1 by omega, Nat.ceil_eq_iff (by omega)]
    push_cast
    constructor <;> linarith
  · rw [show (2 * k + 1 + 2) / 2 = k + 1 by omega, Nat.ceil_eq_iff (by omega)]
    push_cast
    constructor <;> linarith

/-- Every base `1 < c < n` gives a digit sum at most `(n + 1) / 2`, with equality only at
`c = (n + 2) / 2`. -/
lemma digitSum_bound (n c : ℕ) (hn : 9 ≤ n) (hc1 : 1 < c) (hcn : c < n) :
    digitSum c n ≤ (n + 1) / 2 ∧ (c ≠ (n + 2) / 2 → digitSum c n < (n + 1) / 2) := by
  rcases Nat.lt_or_ge n (2 * c) with h | h
  · rw [digitSum_two_digits c n (by omega) h hc1]
    omega
  · have := digitSum_small_base c n hc1 h hn
    omega

theorem proof : Claim := by
  intro n hn
  rw [ceil_eq]
  set b₀ := (n + 2) / 2 with hb₀
  have hn9 : 9 ≤ n := hn
  have hmax : digitSum b₀ n = (n + 1) / 2 := by
    rw [digitSum_two_digits b₀ n (by omega) (by omega) (by omega)]
    omega
  have hb : IsMaxBase n b₀ := by
    refine ⟨by omega, by omega, fun c hcn hc1 => ?_⟩
    rw [hmax]
    exact (digitSum_bound n c hn9 hc1 hcn).1
  have hmin : ∀ c < b₀, ¬ IsMaxBase n c := by
    rintro c hc ⟨hc1, hcn, hall⟩
    have h1 := hall b₀ (by omega) (by omega)
    have h2 := (digitSum_bound n c hn9 hc1 hcn).2 (by omega)
    omega
  have hle : sInf {b | IsMaxBase n b} ≤ b₀ := Nat.sInf_le hb
  have hmem : sInf {b | IsMaxBase n b} ∈ {b | IsMaxBase n b} := Nat.sInf_mem ⟨b₀, hb⟩
  have hge : b₀ ≤ sInf {b | IsMaxBase n b} := by
    by_contra h
    exact hmin _ (by omega) hmem
  unfold a
  split_ifs <;> omega

end MathsFactory.OeisA394431
