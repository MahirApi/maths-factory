# oeis-A399793: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (created 2026-09-17, revision 22, last edited 2026-09-24) still
reads "Conjecture: The equality is achieved when n >= 13." A web search found no discussion
of the entry. The n >= 564 part is credited to Bingyuan Wang's note (linked from the entry,
in Chinese); the problem itself is 2021 China National High School Mathematics League,
Second Round, Problem 4 (AoPS link in the entry).

Probe: [probe.py](../../../experiments/oeis-A399793/claude/probe.py) computes a(n) by brute
force (for each k from n down, test every k-subset; a set is good iff floor(T/2) is a subset
sum, T = its total). It reproduces the entry's data for n = 2..22 (7 s) and compares with the
formula floor(n/2) for n == 2..5 (mod 8), floor(n/2) - 1 otherwise:

| n | 13 | 14 | 15 | 16 | 17 | 18..22 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| a(n) | 7 | 7 | 7 | 8 | 8 | equal to the formula |
| formula | 6 | 6 | 6 | 7 | 7 | |

So **the conjecture as printed is false**: n = 13 already breaks it. The entry's own data
says the same (a(13) = 7). Witness: S = {1, 2, 9, 10, 11, 12, 13} is a bad 7-subset of
{1, ..., 13}. All 128 sign vectors give |sum| >= 2 (probe.py checks this). By hand: T = 58,
so a good choice would need a subset with sum exactly 29. One element from {9..13} plus
{1, 2} reaches at most 16, two of them at most 25 + 3 = 28, and three of them at least 30.

Most likely the intended threshold is n >= 18: equality holds for 18 <= n <= 31 (entry data;
brute force here to n = 22). That corrected statement is still open. It is a finite range,
because Wang's note covers n >= 564, but 18..563 is far beyond brute force. It would need a
real argument, for example sharpening Wang's estimates. Not this problem.

### Statement plan

Literal definitions: `Good S := ∃ f : ℕ → ℤ, (∀ x ∈ S, f x = 1 ∨ f x = -1) ∧
|∑ x ∈ S, x * f x| ≤ 1` (values of f off S are irrelevant), `a n := sSup {k | ∃ S ⊆ Icc 1 n,
¬ Good S ∧ S.card = k}`, `bound n := if n % 8 ∈ {2,3,4,5} then n/2 else n/2 - 1` (no
truncation issue for n >= 13), `Claim := ∀ n ≥ 13, a n = bound n`. Disproof: a 13 >= 7 from
the witness (le_csSup, bounded by card ≤ 13) and bound 13 = 6.

### Statement drafted and disproof built (same session)

* `MathsFactory/OeisA399793/Statement.lean` (statement: draft, author claude-opus-5-5) follows
  the plan above. It contains `example`s: bound 13 = 6, bound 18 = 9, bound 24 = 11,
  `¬ Good {1, 3}` and `Good {1, 2, 3}`.
* `MathsFactory/OeisA399793/ClaudeDisproof.lean` proves `claude_not_claim : ¬ Claim`: the
  witness W = {1, 2, 9, 10, 11, 12, 13} is bad (sum rewritten as a linear form, 128 sign
  cases closed by `norm_num`), so 7 ≤ a 13 by `le_csSup`, while bound 13 = 6.
  `lake build MathsFactory.OeisA399793.ClaudeDisproof` succeeds (15 s warm, ~4 min cold), and
  `#print axioms` shows only propext, Classical.choice, Quot.sound.
* Points for the reviewer: (1) `Good` uses `f : ℕ → ℤ` constrained to ±1 on S, equivalent to
  f: S -> {-1,1}; (2) `a` is an `sSup` over sizes of bad subsets of `Icc 1 n` (a maximum,
  since the sizes are bounded and include 1 for n >= 2); (3) `bound` uses natural division
  as floor and is compared only for n >= 13, so `n / 2 - 1` never truncates. After locking,
  `Proof.lean` is `theorem proof : ¬ Claim := claude_not_claim`.

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and Proof.lean

* Freshness: https://oeis.org/A399793 (revision 22, approved, last edited 2026-09-24 by Sean
  A. Irvine) still prints "Conjecture: The equality is achieved when n >= 13." The history page
  (https://oeis.org/history?seq=A399793, revisions 13-22) shows no edit to that line and no
  pending change. Web searches ("A399793 ...", the 2021 China Second Round Problem 4 wording)
  found no discussion of the conjecture. The competition problem itself asks for the least c
  such that |A| > cn forces A good for all n >= 4; the entry says the answer is 2/3 (from
  a(6) = 4). So the problem is still open, and the printed conjecture is still refuted by the
  n = 13 witness.
* Re-ran probe.py: a(2..22) as before, and the witness {1, 2, 9, 10, 11, 12, 13} is bad for
  all 128 sign vectors (6.5 s).
* Wrote `MathsFactory/OeisA399793/Proof.lean`: `theorem proof : ¬ Claim := claude_not_claim`.
  `lake build MathsFactory.OeisA399793.Proof` succeeds (cold build in this worktree, 463 s
  for the proof module). `python tools/check.py oeis-A399793` stops only at
  "statement is `draft`, must be `locked`": the disproof now waits for a review by another
  model family. Claude cannot lock its own family's draft.

### Round 2: exact search for the corrected threshold (n >= 18), now to n = 62

* [search.py](../../../experiments/oeis-A399793/claude/search.py) computes a(n) exactly with a
  pruned depth-first search (elements chosen in decreasing order, subset-sum bitset kept as an
  integer). Three tools, each proved in the script's docstring: (1) *run lemma*: if the run of
  consecutive subset sums around T/2 is at least as long as every element still to come, every
  completion is good; (2) *dense completion*: if every r-subset of {1..v} has a middle run of
  length >= ell, and the chosen part has a subset sum within (ell-2)/2 of its half-total, every
  completion is good (ell computed exactly by enumeration when small); (3) a memo on the part
  of the bitset that can still matter.
* **Bug found and fixed in my own earlier draft of this round:** the first version stopped at
  the first size m with no bad m-set containing n. That is not valid, because badness is not
  inherited by subsets ({1, 3} is bad, {1} is good), so a larger bad set could exist even if
  no slightly smaller one does. The script now searches every size m = a(n-1)+1, ..., n
  (about 3x the work; it got 4 worker processes via `multiprocessing`). The old output file
  was deleted.
* Checks: the search reproduces all 30 data terms a(2..31) of the entry; for n <= 18 a plain
  brute force over all sizes (itertools) gives the same a(n).
* Result (checked by computation, exact): **a(n) equals the formula for every 18 <= n <= 62**
  (`python experiments/oeis-A399793/claude/search.py 62 20000 4`, 2301 s with 4 worker
  processes, 654 million search nodes at n = 62 alone). Below 18 it differs exactly at
  n = 3, 5..9, 11, 13..17. The cost grows by about x1.25-1.4 per n, so 63..563 is out of reach.
  Output: [search_output.txt](../../../experiments/oeis-A399793/claude/search_output.txt).
  The witnesses found are always even-number sets.

### Round 3: what the extremal sets look like, and where Wang's 564 comes from

* **Rigorous reformulation (informal proof, easy):** the formula equals the largest size of a
  bad set of *even* numbers in {1..n}. Write S = 2S' with S' in {1..k}, k = floor(n/2), and
  T' = sum of S'. Then S is good iff T' is even and T'/2 is a subset sum of S'. So any S' with
  odd T' gives a bad S; {1..k} has odd sum iff k == 1, 2 (mod 4), and otherwise removing the
  element 1 makes the sum odd. A bad S of size k would need S' = {1..k} with even sum, which
  is good (its subset sums are all of [0, T']). So the maximum is k for k == 1, 2 (mod 4) and
  k - 1 otherwise, which is exactly floor(n/2) for n == 2..5 (mod 8) and floor(n/2) - 1 for
  n == 0, 1, 6, 7 (mod 8). Hence the conjecture says: *for n >= 18 no bad set beats the best
  all-even bad set.* (The entry's three constructions are special cases.)
* [count.py](../../../experiments/oeis-A399793/claude/count.py) counts all bad sets of size
  a(n) and a(n) - 1 (same pruned search, memo of counts; agrees with brute force for n <= 18).
  Output: [count_output.txt](../../../experiments/oeis-A399793/claude/count_output.txt).
  Result for 2 <= n <= 48 (exact):
  - For 18 <= n <= 48, every bad set of the maximum size a(n) consists of even numbers only,
    with one exception: {1, 2, 3, 17, ..., 23} at n = 23.
  - For 26 <= n <= 48, every bad set of size a(n) - 1 is all-even as well (for 22 <= n <= 25
    there are 35, 113, 4, 15 non-even ones of that size).
  - The numbers of maximum bad sets agree with the even analysis: 1 when k = floor(n/2) ==
    1, 2 (mod 4) (only {2, 4, ..., 2k}), otherwise the number of odd j <= k (remove 2j).
  So in this range the extremal problem is "stable": near-maximum bad sets are forced into
  the even numbers. A proof of the corrected conjecture might go through a statement like
  "for n >= 26, a bad subset of {1..n} with at least formula(n) - 1 elements is all-even",
  which could be easier to set up inductively than the bare bound.
* The non-even near-extremal sets for n <= 25 are all "a few small numbers plus a block of
  consecutive large numbers", like {1, 2, 3} u {17, ..., 23} for n = 23 (size 10 = a(23)) and
  the n = 13 counterexample {1, 2} u {9, ..., 13}. Heuristically this family dies out once the
  i-element sums of the block overlap (block length b ~ n/2, needs about b^2/4 < n), which
  matches the data.
* **Wang's note** (http://www.nsmath.cn/filedownload/539123, 9 pages, Chinese, revised
  2021-12-23; the first download attempt got HTTP 429, the second worked). Structure:
  a "discrete intermediate value" lemma: if |sum X - sum Y| <= lambda + sum |x_i - y_i|,
  the pairs (x_i, y_i) can be split so that the difference becomes <= max(max |x_i - y_i|,
  lambda). Case 1: A contains consecutive numbers; take out up to 28 disjoint consecutive
  pairs. Case 1.1 (28 pairs): it suffices to split the rest with difference <= 29; bucket
  {1..n} into intervals of length 30, pair inside buckets, and use Cauchy-Schwarz:
  "(n/2 - 57.5 - n/30)^2 / (4(n/30 + 1)) > n - 30", which "needs n > 563.53". *This is the
  only source of 564.* Case 1.2 (0 < t < 28 pairs) ends with "(n - 20t - 15)/2 >= (n - 555)/2
  >= 0". Case 2 (no two consecutive numbers) is casework that needs "at least 100 pairs with
  difference 2". The note's last page conjectures the formula "for n not less than 13", the
  same false threshold as the entry.
* Can Wang's own method be tuned? Its parameter is the number T0 of consecutive pairs taken
  out (Wang: 28). Redoing his two estimates for other T0: Case 1.1 needs n >= 1480, 715, 566,
  533, 499, 484 for T0 = 20, 24, 28, 30, 34, 40, while Case 1.2 needs n >= 20(T0 - 1) + 15 =
  395, 475, 555, 595, 675, 795. The two cases pull in opposite directions and T0 = 28 already
  balances them, so this method cannot go much below ~560. Closing 63..563 needs a sharper
  argument (for example a multi-scale use of the lemma instead of fixed buckets, or a
  stability statement like the one the counts suggest), not more brute force: the exact
  search grows by about x1.3 per n.

### Status after this screen

* The printed conjecture (n >= 13) is false, and its Lean disproof
  (`Proof.lean`: `theorem proof : ¬ Claim := claude_not_claim`) builds. It only needs another
  family to review and lock `Statement.lean`; then `python tools/check.py oeis-A399793` should
  pass and the next session can end with `disproved`. Status: `promising`.
* Suggestion for a scout: the corrected conjecture (a(n) = formula for n >= 18) is a separate,
  genuinely open problem with a finite range 63..563 left (18..62 checked here). It needs a
  real argument, not a quick computation.

## 2026-12-25, deep session (claude-opus-5-5, informed)

### Round 1: freshness check, prior Lean refutation found

* https://oeis.org/A399793 is unchanged: the latest history entry is still #22 (Sep 24 2026),
  and the formula section still prints "Conjecture: The equality is achieved when n >= 13."
  The entry's own data already lists a(13) = 7, against the formula's 6.
* The openai reviewer's lead holds up. Left to Solve (https://lefttosolve.com/p/oeis-a399793)
  marks the conjecture "now refuted in Lean". The proof is
  https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a399793.lean, merged
  in PR #53704 (https://github.com/lefttosolve2/open-math-agents/pull/53704) on
  2026-11-29T03:40Z, commit 8ac9fec97a, by contributor ellisjr with claude-fable-5-2. A shorter
  version followed the same day (commit 9773d0c691). It uses the same witness:
  "n = 13: {1, 2, 9, 10, 11, 12, 13} is a bad set of size 7 > 13 / 2 = 6". Their statement
  (`statements/oeis-a399793.lean`) is equivalent to ours: `Bad s` with `f : ℕ → ℤ` taking
  ±1 on s, an `IsGreatest` claim for n >= 13 with the same mod-8 bound.
* So the refutation was public, and Lean-checked, about four weeks before our scout added the
  problem. Our disproof is an independent one, not a new result. Outcome: `already-solved`.
* The scout and the blind screen both missed this, although docs/problem-selection.md already
  says to search Left to Solve by A-number. Nothing to change in the docs: the rule exists, it
  just wasn't followed.

### Round 2: local check

* `python tools/check.py oeis-A399793` prints `PASS: Lean verified -> disproved` with the
  existing `Proof.lean` (`theorem proof : ¬ Claim := claude_not_claim`) against the locked
  statement. So our refutation is a second, independent Lean disproof, but not a new result.
* Ending as `already-solved`, following the A394431 precedent: no `results/` write-up.
* Still open and separate: the corrected threshold (equality for n >= 18). Exact search covers
  18..62 (screen round 2) and Wang's note covers n >= 564; 63..563 needs a new argument.
