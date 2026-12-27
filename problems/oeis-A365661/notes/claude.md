# oeis-A365661: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A365661 (Gus Wiseman, Sep 2023), 0 references. Name: "Triangle
read by rows where T(n,k) is the number of strict integer partitions of n with a submultiset
summing to k." Rows n >= 0, columns 0 <= k <= n (keyword `tabl`). The rows begin 1 / 1 1 /
1 0 1 / 2 1 1 2 / 2 1 0 1 2 / ... Comment: "Are there only two zeros in the whole triangle?"

> Is T(n,k) > 0 for all 0 <= k <= n except (n,k) = (2,1) and (4,2)?

The empty submultiset counts (column k = 0 equals A000009, as the cross-references say), and
row 0 is T(0,0) = 1 (the empty partition).

**Freshness (2026-12-26).** The OEIS JSON fetched today has the question and no answer. Not
in Left to Solve's `statements/` tree (full listing), and `proofs/oeis-a365661.lean` gives
404. Absent from TrureTuring, agentic-conjectures and Epoch's LeanOpenProblems list. aiXiv
shows only the echoed query. A web search for the wording finds only the OEIS page.

**Probe.** [probe.py](../../../experiments/oeis-A365661/claude/probe.py), about 6 s.
- Brute force over strict partitions for rows 0..45: the data match, and the only zeros are
  (2,1) and (4,2).
- The witnesses below were checked for every 0 <= k <= n <= 2000.

### Answer: yes (informal proof, complete)

- k = 0 or k = n (n >= 1): the partition (n), with the empty or the full submultiset.
  Row 0: the empty partition.
- 0 < k < n and 2k != n: the strict partition (k, n - k), with submultiset {k}.
- n = 2k, k >= 3: the strict partition (k, k-1, 1). It is strict because k - 1 >= 2, and the
  submultiset {k} sums to k.
- What is left is (n,k) = (2,1) and (4,2). The strict partitions of 2 are just (2), and
  those of 4 are (4) and (3,1). Neither has a submultiset with sum 1, respectively 2.

### Notes for the Statement.lean writer

- Strict partitions: `Nat.Partition n` with `p.parts.Nodup` (or `Finset ℕ` of positive parts
  summing to n). "Submultiset summing to k": `∃ s ≤ p.parts, s.sum = k` (for strict
  partitions, `∃ s ⊆ parts as a Finset`).
- `T n k := ((Finset.univ : Finset (Nat.Partition n)).filter (fun p => p.parts.Nodup ∧ ∃ s ∈ p.parts.powerset, s.sum = k)).card`.
  `Multiset.powerset` keeps the membership decidable. Add `decide` checks of rows 0..4.
- Claim: `∀ n k, k ≤ n → (T n k = 0 ↔ (n = 2 ∧ k = 1) ∨ (n = 4 ∧ k = 2))`.
- Proof: for the "if" direction, `decide` on rows 2 and 4. For "only if", build the witness
  partition in each case (`Nat.Partition` needs positivity and sum proofs) and show the card
  is positive via `Finset.card_pos`.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and draft statement

- **Freshness.** OEIS JSON fetched today: revision 11 (2025-04-05), the comment "Are there only
  two zeros in the whole triangle?" is still there with no answer. A web search for the
  wording plus "solved"/"proof" finds only the OEIS page and neighbouring Wiseman entries.
  Probe re-run: rows 0..45 match the data, zeros only at (2,1) and (4,2); witnesses checked
  for n <= 2000.
- **Statement** (`MathsFactory/OeisA365661/Statement.lean`, `statement: draft`). First tried
  `Nat.Partition.distincts n` with `∃ s ∈ p.parts.powerset, s.sum = k`. Two problems: the
  bounded existential over a `Multiset` has no instance found automatically (needs
  `Multiset.decidableExistsMultiset` as a local instance), and, worse, Mathlib's
  `Fintype (Nat.Partition n)` (built with `Fintype.ofSurjective` from compositions) does not
  reduce in the kernel, so `decide +kernel` cannot check even `(distincts 4).card = 2`.
  Switched to the set-of-parts encoding: `strictPartitions n` = subsets of `range (n+1)`
  without 0 that sum to n; `T n k` counts those `s` with some `t ⊆ s` summing to k. For
  distinct parts, submultisets are subsets, and parts are at most n, so this is the same
  count. Data checks by `decide +kernel`: A000009 for n <= 7, the list of strict partitions
  of 6, and rows 0..7 of A365661 (36 terms). Builds in about 10 s.
- `Claim : ∀ n k, k ≤ n → (T n k = 0 ↔ (n = 2 ∧ k = 1) ∨ (n = 4 ∧ k = 2))`.

### Round 2: complete Lean proof against the draft

- `MathsFactory/OeisA365661/Proof.lean` proves `theorem proof : Claim` and builds (about 9 s).
  `#print axioms` gives only `propext, Classical.choice, Quot.sound`. `tools/check.py`
  currently stops at "statement is `draft`, must be `locked`", as expected.
- Structure: `T_pos_of` (a set `s` of positive parts summing to n with `t ⊆ s` summing to k
  gives `0 < T n k`; membership in `range (n+1)` comes from `Finset.single_le_sum`), the four
  witness families of the scout notes (`∅`/`{n}` for k = 0, `{n}` for k = n, `{k, n-k}` for
  2k ≠ n, `{k, k-1, 1}` for n = 2k, k >= 3), and `T 2 1 = 0`, `T 4 2 = 0` by `decide +kernel`.
- **Next step:** another family reviews and locks the statement, then `python tools/check.py
  oeis-A365661` should pass with no proof changes (unless the review changes the Statement).
