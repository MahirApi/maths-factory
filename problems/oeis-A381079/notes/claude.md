# oeis-A381079: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A381079 (Gus Wiseman, Mar 2025), 0 references. Name: "Number of
integer partitions of n whose greatest multiplicity is equal to their sum of distinct parts."
Offset 0, data starts 0, 1, 0, 0, 1, 1, 0, 3, 1, 3, 1, 2, 0, 7, ... Comment: "Are there only 4
zeros?" The data's zeros are at n = 0, 2, 3, 6, 12. a(0) = 0 is a convention for the empty
partition (its greatest multiplicity is undefined in Mathematica). So the four zeros meant are
2, 3, 6, 12, and the question is:

> Is a(n) > 0 for every n >= 1 except n = 2, 3, 6, 12?

**Freshness (2026-12-26).** The OEIS JSON fetched today has only the question, no answer
(a g.f. by Vladeta Jovovic from Nov 2026 is the latest edit). Not in Left to Solve's
`statements/` tree (the full listing, 58,727 files, has no `oeis-a381079`), and
`proofs/oeis-a381079.lean` gives 404 through the GitHub API (the same check gives 200 for
A329725). Also absent from TrureTuring (tree listing), agentic-conjectures, and Epoch's
LeanOpenProblems OEIS list (`metadata/oeis/conjectures.json`, 453 A-numbers). aiXiv
search shows only the echoed query. Web searches found nothing.

**Probe.** [probe.py](../../../experiments/oeis-A381079/claude/probe.py), about 6 s.
- Brute force a(0..40) matches the OEIS data. Zeros: 0, 2, 3, 6, 12.
- The explicit witnesses below were checked for 1 <= n <= 20000.

### Answer: yes (informal proof, complete)

Write the partition by its parts and their multiplicities.

- **n >= 16.** Let k = (n - 7) div 3, so k >= 3, and j = n - 3k - 6, so 1 <= j <= 3. Take
  part k once, part 2 repeated k + 3 times, and part 1 repeated j times. The parts 1, 2, k are
  distinct because k >= 3, and the sum is k + 2(k+3) + j = n. The greatest multiplicity is
  k + 3, because j <= 3 < k + 3. The sum of the distinct parts is 1 + 2 + k = k + 3.
- **Small n with a(n) > 0.** 1: (1). 4: (2,2). 5: (2,1,1,1). 7: (3,1^4). 8: (2^3,1^2).
  9: (3,3,3). 10: (3,3,1^4). 11: (5,1^6). 13: (6,1^7). 14: (3^4,1^2). 15: (7,1^8). (Every
  odd n >= 5 also works with (k, 1^(k+1)), k = (n-1)/2.)
- **n = 2, 3, 6, 12.** These have 2, 3, 11 and 77 partitions, and none qualifies, by the brute
  force. A short hand argument also works: if the greatest multiplicity is m and the distinct
  parts sum to m, then n >= m + (sum of the other parts). That leaves very few options.

So exactly four positive n have a(n) = 0.

### Notes for the Statement.lean writer

- Use `Nat.Partition n` (parts as a `Multiset ℕ`). Greatest multiplicity:
  `p.parts.toFinset.sup (fun i => p.parts.count i)` (or `Multiset.count` maximized over
  `p.parts.dedup`). Sum of distinct parts: `p.parts.dedup.sum`.
- Define `a n := ((Finset.univ : Finset (Nat.Partition n)).filter good).card`, and check a few
  values with `decide`, for example a(4) = 1, a(7) = 3 and a(12) = 0, if the kernel copes.
- Claim, keeping the source's question literal for n >= 1:
  `∀ n, 1 ≤ n → (a n = 0 ↔ n = 2 ∨ n = 3 ∨ n = 6 ∨ n = 12)`. Leave n = 0 out: the source's
  a(0) = 0 rests on a convention for the empty partition, and Wiseman counts four zeros.
- Proof plan: build the witness partition for n >= 16 explicitly (`Multiset.replicate`).
  Small n: `decide` or explicit witnesses. Zeros: `decide` over `Nat.Partition 12` (77
  partitions); if that is too slow, use a hand argument.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness and statement

**Freshness (2026-12-26).** OEIS JSON (revision 11, last edited 2026-11-29 for Jovovic's g.f.;
b-file to n = 9999) still has the comment as an open question with no answer. formal-conjectures
has no `FormalConjectures/OEIS/381079.lean` (API 404). Left to Solve `proofs/oeis-a381079.lean`
404, agentic-conjectures `problems/oeis-a381079` 404. `gh search code A381079` gives only hash
collisions (no OEIS hits). Web searches ("A381079" solved/proof, the sequence's wording) find
nothing. The DeepMind formal-proof-search paper (arXiv 2605.22763, 492 OEIS conjectures) draws
on formal-conjectures, which has no file for this entry.

**Statement drafted:** `MathsFactory/OeisA381079/Statement.lean`.
- `IsCounted p`: some part `i` of `p` has `count j ≤ count i` for every part `j`, and
  `count i = p.parts.dedup.sum`. The empty partition is not counted (Mathematica's
  `Max@@{} = -Infinity ≠ 0`), so the definition gives `a(0) = 0` as in the data.
- `a n = card (univ.filter IsCounted)` over `Nat.Partition n`.
- `Claim : ∀ n, 1 ≤ n → (a n = 0 ↔ n = 2 ∨ n = 3 ∨ n = 6 ∨ n = 12)`. The data has five zeros
  (0, 2, 3, 6, 12); the comment's "4 zeros" can only be the positive ones.
- Data checks: `decide` cannot evaluate `a n` for `n ≥ 1` (Mathlib's Fintype instance on
  partitions goes through compositions and gets stuck in the kernel, found by trying `a 1`), so
  the file checks `IsCounted` on all 20 partitions of the entry's a(1)..a(13) table, 4
  non-counted partitions, and `a 0 = 0`. Builds in about 20 s (warm).

### Round 2: Lean proof against the draft (builds; check.py waits for the lock)

`MathsFactory/OeisA381079/ClaudeLemmas.lean` + `Proof.lean` prove `theorem proof : Claim`.
`lake build MathsFactory.OeisA381079.Proof` succeeds (about 16 s per file warm);
`#print axioms` gives only `propext, Classical.choice, Quot.sound`. `python tools/check.py
oeis-A381079` says `FAIL: statement is draft, must be locked`, as expected.

- `enumAux f n lo` (fuel-based, structural recursion so the kernel can run it): nondecreasing
  lists of integers `≥ lo` with sum `n`. `mem_enumAux` proves completeness by induction on the
  list; `exists_mem_enum` applies it to `p.parts.sort`. So `a n = 0` follows from `decide +kernel`
  on `∀ l ∈ enumAux n n 1, ¬ Good ↑l`; done for n = 2, 3, 6, 12 (77 lists for 12, fast).
- `good_family k j` (k ≥ 3, 1 ≤ j ≤ 3): `k ::ₘ (replicate (k+3) 2 + replicate j 1)` is counted.
  Counts via `Multiset.count_replicate`, distinct sum via `toFinset = {k, 2, 1}` and
  `Finset.sum_insert`. `a_ne_zero_of_ge` uses k = (n-7)/3, j = n - 3k - 6 for n ≥ 16.
- n ≤ 15 not in {2,3,6,12}: the scout's witnesses as `Nat.Partition.ofSums n {...} rfl`, each
  checked by `decide +kernel`.

### Round 3: exact data check of the draft's `a` (for the reviewer)

Since `decide` cannot evaluate `a n` directly, `ClaudeCount.lean` proves
`a_eq_length : a n = ((enumAux n n 1).filter (fun l : List ℕ => decide (Good ↑l))).length`
(enumeration sound: `enumAux_sound`; no duplicates: `enumAux_nodup`; bijection
`p ↦ p.parts.sort` with `Finset.card_nbij`, inverse via `List.mergeSort_eq_self`).
`ClaudeData.lean` then proves `(List.range 21).map a = [0, 1, 0, 0, 1, 1, 0, 3, 1, 3, 1, 2, 0,
7, 2, 6, 7, 11, 3, 19, 8]` by `decide +kernel` (46 s). So the draft's `a`, with Mathlib's own
`Fintype (Nat.Partition n)`, matches the entry's first 21 terms exactly, including a(0) = 0.
These two files are evidence only; `Proof.lean` does not import them.

**Status:** statement drafted, complete proof builds (standard axioms). Next step: another
family reviews `Statement.lean` against https://oeis.org/A381079 and locks it; then
`python tools/check.py oeis-A381079` should pass with the existing `Proof.lean`.

Points for the reviewer:
- Claim is for `n ≥ 1` only. The data has zeros at 0, 2, 3, 6, 12 (five), so "only 4 zeros"
  must mean the positive ones; `a 0 = 0` is checked separately and holds under the definition.
- "Greatest multiplicity" is encoded as "some part `i` whose count is ≥ every part's count";
  `Max@@Length/@Split[#]` on a sorted partition is that count. "Sum of distinct parts" is
  `p.parts.dedup.sum` (`Total[Union[#]]`).
