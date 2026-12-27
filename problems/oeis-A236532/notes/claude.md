# oeis-A236532: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A236532 (Alex Ratushnyak, Jan 2014), 1 reference, keywords `nonn,easy,tabl`. Name:
"Triangle T(n,k) read by rows: T(n,k) = floor(n*k/(n+k)), with 1 <= k <= n." Data (rows):
0; 0, 1; 0, 1, 1; 0, 1, 1, 2; ... Comment:

> "It appears that the least m such that T(m, n) = n-1 is given by A103505(n) for n>= 1.
> - _Michel Marcus_, Feb 25 2020"

A103505: "Denominator in expansion of (1-x)*log(1-x)." Offset 0, data 1, 1, 2, 6, 12, 20,
30, 42, ... T(m, n) is an entry of the triangle only for 1 <= n <= m, so "least m" ranges
over m >= n (it makes no difference: floor(mn/(m+n)) < m, so the value n - 1 needs m >= n
anyway).

**Freshness (2026-12-26).** The OEIS JSON (revision 23, last changed 2025-08-07) has the
remark with no proof. Not in Left to Solve's `statements/` tree (full listing, 58,738 files),
Epoch's LeanOpenProblems OEIS list, agentic-conjectures, or the (truncated) TrureTuring tree.
aiXiv search: only the 5 echoes (no hit). Not in the A-number lists of arXiv:2410.07237,
arXiv:2607.24832 or arXiv:2608.11941. Web searches found nothing.

**Probe.** [probe.py](../../../experiments/oeis-A236532/claude/probe.py), about 3 s.
A103505 recomputed from the series with exact fractions matches its data (41 terms); the least
m equals A103505(n) for 1 <= n <= 10^5 (binary search, valid since the value is nondecreasing
in m) and for n <= 300 by plain linear search.

### Answer: true (informal proof, complete)

1. **A103505.** log(1-x) = -sum_{j>=1} x^j/j, so
   (1-x)log(1-x) = -x + sum_{n>=2} (1/(n-1) - 1/n) x^n = -x + sum_{n>=2} x^n/(n(n-1)).
   The coefficients are 0, -1, 1/(n(n-1)) (lowest terms), so A103505(0) = 1, A103505(1) = 1
   and A103505(n) = n(n-1) for n >= 2.
2. **Least m.** For m, n >= 1: mn/(m+n) < n, so floor(mn/(m+n)) = n - 1 iff
   mn >= (n-1)(m+n) iff m >= n(n-1).
   - n = 1: every m >= 1 works, the least is 1 = A103505(1).
   - n >= 2: the least m is n(n-1) (which is >= n, so T(m, n) is an entry) = A103505(n).

### Notes for the Statement.lean writer

- A103505 must be defined as on the page, the denominator of the n-th coefficient of
  (1-x)log(1-x), not as n(n-1). A literal option: the coefficient as a rational,
  `c n : ℚ := (if n = 0 then 0 else -1/n) - (if n ≤ 1 then 0 else -1/(n-1))` (the
  coefficients of log(1-x) are 0, -1, -1/2, -1/3, ...), and `A103505 n := (c n).den`. More
  literal still: Mathlib's `PowerSeries` with `PowerSeries.mk (fun j => if j = 0 then 0 else
  -(1 : ℚ)/j)` for log(1-x), multiplied by `1 - X`, and `(PowerSeries.coeff ℚ n _).den`.
  The reviewer should check the first 15 values against the data by `decide`/`norm_num`.
- Least m: `Nat.find (h : ∃ m, n ≤ m ∧ m * n / (m + n) = n - 1)` (witness m = n * n), or the
  "is least" form: `n ≤ A103505 n ∧ A103505 n * n / (A103505 n + n) = n - 1 ∧ ∀ m, n ≤ m →
  m * n / (m + n) = n - 1 → A103505 n ≤ m`.
- Claim: `∀ n ≥ 1, leastM n = A103505 n`. Proof: compute `(c n).den = n * (n-1)` for n >= 2
  (`Rat.den` of `1/(n(n-1))`), then `Nat.div` inequalities (`Nat.le_div_iff_mul_le`,
  `Nat.div_lt_iff_lt_mul`) and `nlinarith`.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness check

- OEIS JSON https://oeis.org/search?q=id:A236532&fmt=json : revision 23, last changed
  2025-08-07T14:48:10-04:00. Name "Triangle T(n,k) read by rows: T(n,k) = floor(n*k/(n+k)),
  with 1 <= k <= n.", offset 1. The only comment is Marcus's "It appears that ..." remark, with
  no proof and nothing newer. Formula: "T(n, n) = floor(n/2). See A004526."
- OEIS JSON https://oeis.org/search?q=id:A103505&fmt=json : revision 46 (2026-06-30). Name
  "Denominator in expansion of (1-x)*log(1-x).", offset 0, data 1, 1, 2, 6, 12, 20, 30, 42, 56,
  72, 90, 110, 132, 156, 182, 210, 240, 272, 306, 342, 380, 420, 462, 506, 552, 600, 650, 702.
- Web search "A236532 floor(n*k/(n+k)) least m A103505 proof": only the OEIS page itself.
- Verdict: still open (as an unproved OEIS remark). The scout's informal proof above stands.

### Round 2: Statement.lean drafted

`MathsFactory/OeisA236532/Statement.lean` (draft, `statement_author: claude-opus-5-5`):
- `T n k := n * k / (n + k)` (ℕ division = floor).
- `logOneSubX := PowerSeries.mk fun j => if j = 0 then 0 else -(1 / (j : ℚ))` (log(1-x)),
  `a103505 n := (PowerSeries.coeff n ((1 - X) * logOneSubX)).den`, the literal "denominator in
  expansion of (1-x)*log(1-x)".
- `Claim := ∀ n, 1 ≤ n → IsLeast {m | n ≤ m ∧ T m n = n - 1} (a103505 n)`. The range `n ≤ m`
  is "T(m, n) is an entry of the triangle"; it matters only to exclude m = 0 at n = 1 (where
  0*1/(0+1) = 0 = n - 1).
- Data checks: the 88 data terms of A236532 (rows n = 1..13, k = 1..n) and the 51 data terms of
  A103505 (n = 0..50) by `decide +kernel` (A103505 after rewriting the coefficient as
  L(n) - L(n-1) with `PowerSeries.coeff_succ_X_mul`). Builds with no warnings (~20 s warm).

### Round 3: full Lean proof against the draft

`MathsFactory/OeisA236532/Proof.lean`, `theorem proof : Claim`, builds (~15 s warm) with
`#print axioms`: propext, Classical.choice, Quot.sound only. Steps:
- `coeff_eq`: coefficient n of (1 - X) * logOneSubX = L(n) - L(n-1) (`sub_mul`, `map_sub`,
  `PowerSeries.coeff_succ_X_mul`, `PowerSeries.coeff_mk`).
- `a103505_one : a103505 1 = 1` (`norm_num`), `a103505_add_two : a103505 (k+2) = (k+2)(k+1)`
  (the coefficient is `((k+2)(k+1) : ℚ)⁻¹` by `field_simp; ring`, then
  `Rat.inv_natCast_den_of_pos`).
- `T_eq_iff : T m (k+1) = k ↔ k(k+1) ≤ m` (`Nat.div_lt_iff_lt_mul` for the upper bound,
  `Nat.le_div_iff_mul_le`, `nlinarith`).
- `proof`: n = k + 1, cases k = 0 / k = j + 1.
`python tools/check.py oeis-A236532` stops at "statement is `draft`, must be `locked`", as
expected. **Next step:** another family reviews and locks Statement.lean, then run check.py
(the proof should pass unchanged).
