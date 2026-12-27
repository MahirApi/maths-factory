# oeis-A374318: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A374318 (created 2024-07-06), 0 references. Name: "For any
n > 0, let b_n(n+1) = 0, and for k = 1..n, if b_n(k+1) >= k then b_n(k) = b_n(k+1) - k
otherwise b_n(k) = b_n(k+1) + k; a(n) = b_n(1)." Offset 0, a(0) = 0. The PARI program runs
k = n, n-1, ..., 1 starting from b = 0: `if (b >= k, b -= k, b += k)`.
Two open observations on the page:

1. Comment: "Apparently, the sequence only contains 0's, 1's and 2's."
2. Formula: "Empirically, a(n) = 1 iff n belongs to A042963" (A042963: n == 1 or 2 mod 4).

**Freshness (2026-12-26).** Both are still marked "Apparently"/"Empirically" in the OEIS
JSON fetched today. Not in Left to Solve's `statements/` tree (full listing), and
`proofs/oeis-a374318.lean` gives 404 (API). Absent from TrureTuring, agentic-conjectures and
Epoch's LeanOpenProblems list. aiXiv shows only the echoed query, and web searches found
nothing.

**Probe.** [probe.py](../../../experiments/oeis-A374318/claude/probe.py), about 3 s. It checks
n <= 4000 against the data, both claims, and the invariant below at every step. Counts:
730 zeros, 2000 ones, 1271 twos.

### Proof of both claims (informal, complete)

Fix n >= 2 and write b(k) = b_n(k).

- **Invariant: b(k) <= 2k - 1 for 2 <= k <= n.** Downward induction. b(n) = n, since
  b(n+1) = 0 < n, and n <= 2n - 1. Step from k+1 to k (2 <= k < n), assuming
  b(k+1) <= 2k + 1. If b(k+1) >= k, then b(k) = b(k+1) - k <= k + 1 <= 2k - 1. Otherwise
  b(k) = b(k+1) + k <= (k - 1) + k = 2k - 1.
- **a(n) <= 2.** b(2) <= 3. If b(2) >= 1, then a(n) = b(2) - 1 <= 2. Otherwise
  a(n) = b(2) + 1 = 1. Directly, a(0) = 0 and a(1) = 1.
- **Parity.** Each step adds or subtracts k, so a(n) == 1 + 2 + ... + n = n(n+1)/2 (mod 2),
  which is odd exactly when n == 1 or 2 (mod 4).

Together: a(n) is in {0, 1, 2}, and a(n) = 1 exactly when n == 1 or 2 (mod 4). (Which of 0
or 2 occurs for n == 0, 3 mod 4 is irregular and not claimed.)

### Notes for the Statement.lean writer

- Literal definition: `def a (n : ℕ) : ℕ := (List.range' 1 n).foldr (fun k b => if k ≤ b then b - k else b + k) 0`.
  `foldr` over [1, ..., n] applies k = n first, as in the source. The truncated subtraction
  is harmless because it only happens when k <= b. Add `decide` checks of the first terms
  (0, 1, 1, 0, 2, 1, 1, 2, 0, ...).
- Claim: `(∀ n, a n ≤ 2) ∧ (∀ n, a n = 1 ↔ n % 4 = 1 ∨ n % 4 = 2)`. Alternatively, state the
  first part as `a n = 0 ∨ a n = 1 ∨ a n = 2`, matching the source's wording.
- Proof: generalize to the fold over [k, ..., n] starting from 0, prove the bound
  `≤ 2k - 1` by induction on the list length, then do the last step and the parity (`Nat.mod_two`,
  or work with `a n % 2 = (n * (n + 1) / 2) % 2`).

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and draft statement

**Freshness (2026-12-26).** OEIS JSON (revision 8, unchanged since 2024-07-06): both
observations still say "Apparently"/"Empirically". Left to Solve: `proofs/oeis-a374318.lean`
and `statements/oeis-a374318.lean` give 404 (public GitHub API), and so does the page
https://lefttosolve.com/p/oeis-a374318. TrureTuring, agentic-conjectures and Sequencelib
(provables/sequencelib) full file trees: no file named for A374318. aiXiv search
(https://aixiv.online/search?q=A374318) only echoes the query. The HTML versions of the three
OEIS-proof papers the web search surfaced (arXiv 2410.07237, 2607.24832, 2608.11941) never
mention 374318. Two web searches ("A374318 OEIS add or subtract proof", "\"A374318\"
sequence 0 1 2 proof Lean") found only the OEIS entry. Still open.

**Statement.** Wrote `MathsFactory/OeisA374318/Statement.lean` (`statement: draft`):
- `step k x := if x ≥ k then x - k else x + k` (the subtraction only happens when `k ≤ x`);
- `b n k := (List.range' k (n + 1 - k)).foldr step 0` is b_n(k) (fold over `[k, ..., n]`,
  `step n` applied first); `a n := b n 1`, so `a 0 = 0`;
- `Claim := (∀ n, a n = 0 ∨ a n = 1 ∨ a n = 2) ∧ (∀ n, a n = 1 ↔ n % 4 = 1 ∨ n % 4 = 2)`.
- Checks for the reviewer: `b n (n+1) = 0` and the recursion `b n k = step k (b n (k+1))` for
  `k ≤ n` are proved in general; the b_n rows for n = 6, 7, 10 from the Example section are
  checked by `decide`, and all 87 data terms a(0)..a(86) by `decide +kernel`.
  A042963's name was confirmed from its OEIS JSON: "Numbers congruent to 1 or 2 mod 4."
- Builds in about 9 s.

### Round 2: full Lean proof against the draft

`MathsFactory/OeisA374318/Proof.lean` proves `theorem proof : Claim`. It builds in about 9 s,
and `#print axioms` shows only `propext, Classical.choice, Quot.sound`. `tools/check.py`
correctly answers `FAIL: statement is draft, must be locked`: the proof counts only after
another family reviews and locks the statement.

How it goes (it follows the informal proof above):
- `g k m := (List.range' k m).foldr step 0` (the fold over `[k, ..., k+m-1]`), with
  `g_succ : g k (m+1) = step k (g (k+1) m)` (from `List.range'_succ`) and `a n = g 1 n`.
- `g_le : 2 ≤ k → g k m ≤ 2k - 1`, by induction on `m` (`split_ifs <;> omega`). Then
  `a (m+1) = step 1 (g 2 m)` with `g 2 m ≤ 3` gives `a n ≤ 2`.
- `step_mod_two : step k x % 2 = (x + k) % 2`, so `g k m % 2 = (List.range' k m).sum % 2`.
  `sum_range'_one_mod_two`: `(List.range' 1 n).sum % 2 = 1 ↔ n % 4 = 1 ∨ n % 4 = 2`, by
  induction with `List.range'_concat` (omega handles the `↔`).
- Only one slip on the way: after `rw [g_succ]` the term is `g (1 + 1) m`, not `g 2 m`, so
  the bound had to be stated in that form for `omega`.
