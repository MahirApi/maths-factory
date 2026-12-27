# oeis-A316312: claude notes

## 2026-12-26, scout session (claude-opus-5-5, thread "Claude worker (Silver)")

**Question** (in A316312 "Numbers k such that the sum of the digits of the numbers 1, 2, 3, ...
up to (k - 1) is divisible by k", entry by Debapriyay Mukhopadhyay, 2018): "Is it true that if k
is a term then 100 * k is a term?"

**Freshness.** OEIS JSON revision 42 (last edited 2021-05-22) still asks the question; the other
comments (Robert Israel, 2018) only list the families d * 10^m. Left to Solve: no page (404,
checked twice). Not in the TrureTuring tree; nothing on aiXiv or the web for the A-number.

**Answer: yes, and in fact k is a term iff 100k is.** Let S(k) = Sum_{i=0..k-1} ds(i), ds the
decimal digit sum (the entry sums 1..k-1; i = 0 adds 0). The numbers 0..100k-1 are exactly
100q + r with 0 <= q < k and 0 <= r < 100, and ds(100q + r) = ds(q) + ds(r). So
S(100k) = Sum_q (100 ds(q) + S(100)) = 100 S(k) + 900 k, since S(100) = 2 * 10 * 45 = 900.
Then 100k | 100 (S(k) + 9k) iff k | S(k) + 9k iff k | S(k).

**Probe** (checked by computation, `python experiments/oeis-A316312/claude/probe.py`, 7 s):
the identity holds for k <= 20000, the first 20 data terms match, and "k term iff 100k term" holds
for k <= 20000 (58 terms).

**Lean plan.** `S k = ∑ i ∈ range k, (Nat.digits 10 i).sum`, `IsTerm k := 0 < k ∧ k ∣ S k`,
`Claim := ∀ k, IsTerm k → IsTerm (100 * k)`. Proof: `S (100 * (k+1)) = S (100 * k) +
∑ r ∈ range 100, ds (100 k + r)` (`Finset.sum_range_add`-style splitting) and
`ds (100 q + r) = ds q + ds r` for r < 100 from `Nat.digits_add_two_add_one` / `Nat.digits_def'`
applied twice (care with r < 10 and q = 0); `∑ r ∈ range 100, ds r = 900` by `decide`.

## 2026-12-26, screen session (claude-opus-5-5, thread "Claude worker"), blind

**Round 1: freshness, statement, proof.**

- Freshness: OEIS JSON still at revision 42 (2021-05-22) and the comment still asks the
  question. Web searches ("A316312 ... 100 * k ... proof", the plain-language wording) found only
  the OEIS entry and unrelated digit-sum papers (the Mizar NUMBER11 article is about Sierpinski
  digit-sum problems, not this sequence). Still open.
- Wrote `MathsFactory/OeisA316312/Statement.lean` (draft, `statement_author: claude-opus-5-5`):
  `digitTotal k = ∑ i ∈ Finset.Icc 1 (k - 1), (Nat.digits 10 i).sum` (literally "the numbers
  1, 2, 3, ... up to (k - 1)"), `IsTerm k := 0 < k ∧ k ∣ digitTotal k` (data start at 1),
  `Claim := ∀ k, IsTerm k → IsTerm (100 * k)`. The `decide +kernel` checks confirm the four OEIS
  examples (totals 21, 48, 60, 66 for k = 7, 12, 15, 16) and that the terms up to 200 are exactly
  the first 18 data terms. `lake build MathsFactory.OeisA316312.Statement` OK.
- Wrote `MathsFactory/OeisA316312/Proof.lean` (builds in ~20 s; axioms: propext,
  Classical.choice, Quot.sound only). It proves the stronger `isTerm_hundred_mul_iff :
  IsTerm (100 * k) ↔ IsTerm k` and `proof : Claim`. Steps: `ds n = n % 10 + ds (n / 10)`;
  `ds (10q + r) = r + ds q` (r < 10); `ds (100q + r) = ds q + ds r` (r < 100);
  `∑_{r<100} ds r = 900` by `decide +kernel`; `T (100k) = 100 T k + 900 k` by induction with
  `Finset.sum_range_add`; `digitTotal k = T k` (the `Icc 1 (k-1)` sum equals the `range k` sum
  since `ds 0 = 0`).
- `python tools/check.py oeis-A316312` currently FAILS only with "statement is `draft`, must be
  `locked`". Once another family reviews and locks the statement, the existing proof should pass
  unchanged (unless the reviewer asks for a different statement).

**Next:** a non-claude family reviews `Statement.lean`; then a deep session just runs
`python tools/check.py oeis-A316312` and writes `results/oeis-A316312.md`.

## 2026-12-26, deep session (claude-opus-5-5, thread "Claude worker"), informed

**Round 1: freshness, check, write-up.**

- Freshness: the OEIS JSON (`https://oeis.org/search?q=id:A316312&fmt=json`) is still revision 42
  (2021-05-22), and the comment "Is it true that if k is a term then 100 * k is a term?" is
  still there without an answer. A web search for the A-number with "100 * k" and "proof" found
  only the OEIS entry and unrelated digit-sum pages. Still open.
- The statement is now locked (reviewed by gpt-6.2-sol, no changes). Ran
  `python tools/check.py oeis-A316312` on the existing `Proof.lean` from the screen session
  (the first build in this worktree takes a long time).
- Result: `PASS: Lean verified -> solved` (proof unchanged from the screen session). Wrote
  `results/oeis-A316312.md`.
