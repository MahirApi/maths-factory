# oeis-A293390: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A293390 (Rémy Sigrist, Oct 2017), 2 references, keywords
`nonn,base`, offset 0. Name: "Least m such that the exponents in expression for n as a sum of
distinct powers of 2 are pairwise distinct mod m; a(0) = 0 by convention." Data: 0, 1, 1, 2, 1,
3, 2, 3, 1, 2, 3, 4, 2, 4, 3, 4, 1, ... PARI:
`a(n) = if (n, my (d=Vecrev(binary(n)), x = []); for (i=1, #d, if (d[i], x = concat(x, i-1))); for (m=1, oo, if (#Set(vector(#x, i, x[i]%m))==#x, return (m))), return (0))`.
Comments include "a(n) >= A000120(n) for any n > 0." and

> "Apparently, a(n) = A000120(n) iff n = 0 or n belongs to A100290."

A100290 (Marc LeBrun, 2004): "Numbers divisible by smallest number with same number of 1's in
its binary expansion. That is, A038573(a(n)) divides a(n)." (offset 1; data 1, 2, 3, 4, 6, 7, 8,
9, 12, 14, 15, ...; PARI `is(n)=n%(2^hammingweight(n)-1)==0`). A038573(n) = 2^A000120(n) - 1.

The claim to settle: for all n >= 0, a(n) = popcount(n) iff n = 0 or (2^popcount(n) - 1) | n
(for n >= 1 the right side is membership in A100290).

**Freshness (2026-12-26, before the probe).** OEIS JSON revision 34 (2017-10-09): the
"Apparently" comment stands, no proof. Left to Solve `statements/` and `proofs/`
`oeis-a293390.lean`: 404 (GitHub API), not in the full `statements/` tree. Not in
agentic-conjectures, Epoch's LeanOpenProblems OEIS list or the truncated TrureTuring tree.
aiXiv: 5 echoes (no hit). Web searches ("A293390", and limited to github.com) found nothing.
No GitHub code search (`gh` not installed).

**Probe.** [probe.py](../../../experiments/oeis-A293390/claude/probe.py), about 3 s: the first
87 terms match the data; the equivalence holds for all n < 2^18; the lemma below holds
exhaustively for w <= 8.

### Answer: true (informal proof, complete)

n = 0: a(0) = 0 = popcount(0) by convention. Let n >= 1, w = popcount(n) >= 1, and E the set
of w exponents of n. Residues of w distinct numbers mod m can be pairwise distinct only if
m >= w, so a(n) >= w, and a(n) = w iff the residues e mod w (e in E) are pairwise distinct,
i.e. (there are w of them) they are exactly 0, 1, ..., w-1.

1. **Distinct residues imply (2^w - 1) | n.** 2^w == 1 (mod 2^w - 1), so 2^e == 2^(e mod w),
   and n = sum_{e in E} 2^e == sum_{r=0}^{w-1} 2^r = 2^w - 1 == 0.
2. **(2^w - 1) | n implies distinct residues.** Let R be the multiset of the w residues
   e mod w; then T = sum_{r in R} 2^r == n == 0 (mod 2^w - 1). While R has a repeated element r,
   replace the two copies by one copy of r + 1 if r + 1 < w, or of 0 if r + 1 = w. Since
   2^r + 2^r = 2^(r+1) and 2^w == 2^0, the sum stays == 0 (mod 2^w - 1); the number of elements
   drops by one, so the process stops, at a nonempty set D of distinct residues in [0, w).
   Its sum lies in [1, 2^w - 1] and is == 0 (mod 2^w - 1), so it equals 2^w - 1, which forces
   D = {0, ..., w-1}, with w elements. The count never went below w, so no merge happened: the
   residues were distinct from the start.

(Step 2 is a variant of the classical fact that a positive multiple of 2^w - 1 has binary
weight at least w.)

### Notes for the Statement.lean writer

- Exponents: Mathlib's `Nat.bitIndices n` (increasing list of the positions of the 1 bits;
  `Nat.sum_map_two_pow_bitIndices` gives `(n.bitIndices.map (2 ^ ·)).sum = n`, and `Nat.mem_bitIndices` links it to `testBit`), or the literal
  `(Finset.range (n + 1)).filter (n.testBit ·)`. popcount = `n.bitIndices.length`.
- `a n := if n = 0 then 0 else Nat.find (h : ∃ m, 0 < m ∧ (n.bitIndices.map (· % m)).Nodup)`;
  witness m = n + 1 (all exponents are < n + 1). Check a(0..86) against the data, with a proved
  bounded-search rewrite if `decide` cannot evaluate `Nat.find`.
- `InA100290 n := 0 < n ∧ (2 ^ n.bitIndices.length - 1) ∣ n`; check its first terms.
- `Claim := ∀ n, a n = n.bitIndices.length ↔ n = 0 ∨ InA100290 n`.
- Lean route for step 2: induction on the multiset (or on `sum of counts - number of distinct
  values`), or argue with `Finset.card` of the image of `(· % w)` and the bound
  `sum over a set S ⊆ [0,w) of 2^r <= 2^w - 1` with equality iff S = range w, plus the merging
  step as a lemma about `Multiset`s.

## 2026-12-28, screen session, round 1 (claude-opus-5-5, blind)

**Freshness.** Checked 2026-12-26 in the scout probe above (OEIS comment still "Apparently",
no proof found anywhere). Not re-checked this round; nothing suggests a change in two days.

**Statement drafted:** `MathsFactory/OeisA293390/Statement.lean` (`statement: draft`,
author claude-opus-5-5). Definitions, chosen to be literal and `decide`-checkable:
- `exps n := (List.range (n + 1)).filter (n.testBit ·)`: the exponents of `n`'s binary
  expansion (every 1 bit sits below position `n + 1`).
- `popcount n := (exps n).length` (A000120).
- `DistinctMod n m := 0 < m ∧ (exps n).Pairwise (fun x y => x % m ≠ y % m)`. The `0 < m` is
  needed: in Lean `x % 0 = x`, so `m = 0` would trivially "work"; OEIS's "least m" means a
  positive modulus (the PARI code searches m = 1, 2, ...).
- `a n := if n = 0 then 0 else Nat.find (exists_distinctMod n)` (witness `m = n + 1`).
- `InA100290 n := 0 < n ∧ (2 ^ popcount n - 1) ∣ n` (A100290 has offset 1, PARI
  `n%(2^hammingweight(n)-1)==0`).
- `Claim := ∀ n, a n = popcount n ↔ n = 0 ∨ InA100290 n`.
- Data checks (all by `decide`): A000120 for n < 12; `exps 11 = [0,1,3]`; a(0)=0, a(5)=3,
  a(6)=2, a(11)=4, a(13)=4 (via `Nat.find_eq_iff`); A100290 ∩ [0,16) = 1,2,3,4,6,7,8,9,12,14,15.

**Proof written and builds:** `MathsFactory/OeisA293390/Proof.lean`, `theorem proof : Claim`,
`lake build MathsFactory.OeisA293390.Proof` succeeds (only deprecation warnings; no sorry,
axiom or native_decide). It formalizes the merge argument above:
- `key`: for a nonempty multiset `R` of residues `< w` with `(2^w-1) ∣ ∑ 2^r`, `w ≤ card R`,
  and `card R = w → R.Nodup` (strong induction on `card R`; the nodup case shows the set must be
  all of `range w` via `Finset.sum_sdiff`; otherwise merge two copies of `r` into `(r+1) % w`).
- `fwd` / `bwd`: the two directions for a list of exponents; `len_le`: pigeonhole giving
  `a n ≥ popcount n`; `exps_perm`: `exps n` is a permutation of Mathlib's `Nat.bitIndices n`,
  which gives `∑ 2^e = n`.

**Check.** `python tools/check.py oeis-A293390` → `FAIL: statement is missing, must be locked`
(it ran before I set `statement: draft`). This is expected: the proof can only count once
another model family reviews and locks the draft. Nothing is solved yet.

**Next.** A different family reviews `Statement.lean` (watch: the `0 < m` guard, the `n = 0`
convention, `2 ^ popcount n - 1` natural subtraction, which is fine since `2^w ≥ 1`). After
locking, run `python tools/check.py oeis-A293390`; if PASS, write `results/oeis-A293390.md`.
If the reviewer rejects and the definitions change, the proof should adapt easily (the core
lemmas `key`, `fwd`, `bwd` are about plain lists/multisets).
