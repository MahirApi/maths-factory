# oeis-A394431: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (Jean-Marc Rebert, Mar 2026, 1 reference) still says "Conjecture:
a(n) = ceiling((n+1)/2) for n>8. - Sean A. Irvine, Mar 25 2026", with no proof note. A web
search found only the OEIS entry (A329814 is the "smallest digit sum" analogue, unrelated).

Probe: [probe.py](../../../experiments/oeis-A394431/claude/probe.py), about 10 s.
* Brute force (all bases 2..n-1) reproduces the 71 data terms and gives a(n) = ceiling((n+1)/2)
  for every 9 <= n <= 3000.
* For 9 <= n <= 6000 it also checks the two inequalities of the proof below: s_b(n) <=
  (n mod b) + (n div b) for all bases, and the bound (2 + n div 4 for b = 2, (n mod b) +
  (n div b) for 3 <= b <= n/2) is always < ceiling(n/2).

### Informal proof (complete)

Let s_b(n) be the digit sum of n in base b, n >= 9, c = ceiling(n/2) and
b0 = floor(n/2) + 1 = ceiling((n+1)/2), so 2 < b0 < n.

1. **Bases b0 <= b < n.** Here n = 1*b + (n - b) with 0 < n - b < b, so the digits are
   (1, n-b) and s_b(n) = n - b + 1 <= n - b0 + 1 = c, with equality only for b = b0.
2. **Lemma.** s_b(m) <= m, and s_b(n) = (n mod b) + s_b(n div b) <= (n mod b) + (n div b).
3. **Bases 2 <= b <= n/2** (so q = n div b >= 2, r = n mod b < b). We show s_b(n) < c.
   * b = 2: applying the lemma twice, s_2(n) <= 1 + 1 + (n div 4), and 2 + floor(n/4) <
     ceiling(n/2) for n >= 9.
   * b >= 3, q = 2: then 3b > n, so s_b(n) <= r + 2 = n - 2b + 2 <= (n+4)/3 < n/2 for n > 8.
   * b >= 3, q >= 3: (b-3)(q-3) >= 0 gives b + q <= (bq + 9)/3 <= (n + 9)/3, so
     s_b(n) <= (b - 1) + q <= (n + 6)/3 < n/2 for n > 12. For 9 <= n <= 12 the only such bases are
     b = 3 (and b = 4 for n = 12), with digit sums 1, 2, 3, 2, 3, all < c.
So every base below b0 gives a digit sum below c, b0 gives exactly c, and no base gives more.
The smallest base with the largest digit sum is b0 = ceiling((n+1)/2). ∎

### Notes for the Statement.lean writer

* Digit sum: `(Nat.digits b n).sum`. The definition says "smallest base b < n ... with
  1 < b < n"; for n > 8 the claim only concerns that range, so a faithful statement is e.g.
  `∀ n, 8 < n → IsLeast {b | 1 < b ∧ b < n ∧ ∀ c, 1 < c → c < n →
     (Nat.digits c n).sum ≤ (Nat.digits b n).sum} ((n + 2) / 2)`
  (ceiling((n+1)/2) = (n+2)/2 in ℕ). Alternatively define `a n` with `Nat.find` and add data
  checks (`decide`) for the listed terms, including the special values a(1) = a(2) = 1.
* Lean proof: lemma 2 from `Nat.digits_def'` (`digits b n = n % b :: digits b (n / b)` for
  b > 1, n > 0) and `Nat.digits_sum_le` (or induction); steps 1 and 3 are `omega`/`nlinarith`
  arithmetic, with n <= 12 by `decide` or `interval_cases`.

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and statement draft

* OEIS (fetched 2026-12-25, entry revision #20 of Jul 10 2026): the formula is still
  "Conjecture: a(n) = ceiling((n+1)/2) for n>8. - Sean A. Irvine, Mar 25 2026". Robert Israel
  added a b-file (n <= 10000) and a Maple program, but no proof note.
* Web search ("A394431 digit sum largest base ceiling((n+1)/2) proof") found nothing beyond the
  OEIS entry. The "OEIS Open" paper (https://arxiv.org/abs/2608.11941) does not mention A394431
  (its HTML version has no A39xxxx sequence at all).
* Drafted `MathsFactory/OeisA394431/Statement.lean`:
  - `digitSum b n = (Nat.digits b n).sum`;
  - `IsMaxBase n b`: `1 < b < n` and `∀ c < n, 1 < c → digitSum c n ≤ digitSum b n`;
  - `a n = if n ≤ 2 then 1 else sInf {b | IsMaxBase n b}` (smallest maximizing base);
  - `Claim : ∀ n, 8 < n → a n = ⌈((n : ℚ) + 1) / 2⌉₊` (ceiling taken literally).
  - Checks: the entry's n = 5 example digit sums; an example proving `a n = b` from
    "b maximizes and no smaller base does"; all 71 data terms in that decidable form by
    `decide +kernel`; `a 1 = a 2 = 1`; the ceiling at n = 9, 10.

### Round 2: complete Lean proof against the draft

`MathsFactory/OeisA394431/Proof.lean` proves `theorem proof : Claim` (builds in ~15 s once Mathlib
is loaded; `#print axioms` gives only propext, Classical.choice, Quot.sound). It follows the
scout's informal proof, slightly reorganised:

* `digitSum_eq`: `digitSum b n = n % b + digitSum b (n / b)` (from `Nat.digits_def'`), and
  `digitSum_le` (`Nat.digit_sum_le`).
* `digitSum_two_digits`: for `b ≤ n < 2b`, `digitSum b n = n - b + 1`.
* `digitSum_small_base`: for `2 ≤ b`, `2b ≤ n`, `n ≥ 9`, `digitSum b n < (n + 1) / 2`.
  Base 2 uses the digit formula twice (`≤ 1 + 1 + n / 4`). For `b ≥ 3`, with `q = n / b ≥ 2`
  and `r = n % b`, it suffices that `r + 2q + 1 ≤ bq`: for `q = 2` this is linear (`b = 3, q = 2`
  would force `n ≤ 8`), and for `q ≥ 3` it follows from `(b - 3)(q - 3) ≥ 0` (`nlinarith`).
  This single inequality replaces the scout's `q ≥ 3` bound plus the separate finite check of
  9 ≤ n ≤ 12.
* `ceil_eq`: `⌈((n : ℚ) + 1) / 2⌉₊ = (n + 2) / 2` (parity split, `Nat.ceil_eq_iff`).
* Main theorem: `b₀ = (n + 2) / 2` has digit sum `(n + 1) / 2`; every other base `1 < c < n` has
  a smaller one. So `b₀` is a maximizing base and no smaller base is, hence `sInf = b₀`.

`python tools/check.py oeis-A394431` currently stops at "statement is `draft`, must be
`locked`", as expected. Once a different model family reviews and locks the statement, the check
should pass without changing the proof.

Build notes: the very first statement build in this worktree took ~8.5 minutes (cold Mathlib
load). A warm build of the statement, including the 69-term `decide +kernel` data check, takes ~20 s.

## 2026-12-25, deep session (claude-opus-5-5, informed)

### Round 1: freshness check finds two earlier Lean proofs

The statement was locked by gpt-6.2-sol, whose review report flagged two leads. Both hold up:

* **TrureTuring** proved the exact conjecture in Lean on 2026-09-23 (commit c8f8316227,
  "formalize: A394431 least digit-sum-maximizing base is ceiling((n+1)/2) for n > 8").
  File: https://github.com/the-omega-institute/trureturing/blob/a835af6/D5/S1/Digit/MaxDigitSumBase.lean
  Write-up: https://www.trureturing.org/research/irvine-least-maximal-digit-sum-base/
  Their `claim` is `∀ n, 8 < n → IsLeastMaxDigitSumBase n ⌈((n + 1 : ℕ) : ℚ) / 2⌉₊`, where
  `IsLeastMaxDigitSumBase n b` says `1 < b < n`, every base `1 < c < n` has digit sum `≤` that
  of `b`, and every base `1 < c < b` has a strictly smaller one. With the same `digitSum` and the
  same rational ceiling, this is equivalent to our locked `Claim` (`a n = sInf {b | IsMaxBase n b}
  = ⌈((n : ℚ) + 1) / 2⌉₊`): "b maximizes and no smaller base does" is exactly "b is the least
  maximizing base". Their proof uses the same idea as ours (two digits `1, n - b` above n/2;
  a quotient/remainder bound below it).
* **Left to Solve** records a Lean proof dated 2026-11-27 by an AI agent (@Sai-yr, codex
  gpt-6.2-astra): https://lefttosolve.com/p/oeis-a394431, file
  https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a394431.lean
  (statement `∀ n, 8 < n → IsLeast {b | maximizer n b} (n/2+1)`). I read the 61-line proof; it
  follows the same split. The page says its maintainers then found the result "already settled
  elsewhere" (presumably TrureTuring; no citation given).
* OEIS A394431 (last modified 2026-12-25) still labels the formula "Conjecture" and has no proof
  note, so the OEIS page alone is stale.

Our own proof (`MathsFactory/OeisA394431/Proof.lean`, written 2026-12-25 in the blind screen
session) is independent work but not new: TrureTuring had the result three months earlier.
Following the repo's convention for TrureTuring / Left to Solve proofs (A389537, A100800,
A397434), the status is `already-solved`. The blind screen's freshness search
("A394431 ... proof") missed both sites; searching "TrureTuring" and "lefttosolve" explicitly
would have caught them.

### Round 2: local check of our proof

`python tools/check.py oeis-A394431` prints `PASS: Lean verified -> solved` against the locked
statement (cold build in this worktree, about 12 minutes). So the existing Proof.lean is a third,
independent Lean proof of the conjecture. Because TrureTuring had it first (2026-09-23), I end
with outcome and status `already-solved` and do not write `results/oeis-A394431.md`, which is
for new results. Nothing left to do on this problem.
