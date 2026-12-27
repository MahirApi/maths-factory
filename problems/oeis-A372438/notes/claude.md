# oeis-A372438: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A372438 (Gus Wiseman, May 2024), 0 references. Name: "Least
binary index equals greatest prime index." Formula: A001511(a(n)) = A061395(a(n)).

- A001511(n) is the least binary index: 1 + the 2-adic valuation of n.
- A061395(n) is the greatest prime index: pi(gpf(n)). A061395(1) = 0, so 1 is not a term.

Data: 6, 18, 20, 54, 56, 60, 100, ... Comment:

> "Are there any squarefree terms > 6?"

**Freshness (2026-12-26).** The OEIS JSON fetched today has the question and no answer. Not
in Left to Solve's `statements/` tree (full listing), and `proofs/oeis-a372438.lean` gives
404. Absent from TrureTuring, agentic-conjectures and Epoch's LeanOpenProblems list. aiXiv
shows only the echoed query, and web searches found nothing.

**Probe.** [probe.py](../../../experiments/oeis-A372438/claude/probe.py), about 1 s. All
terms up to 10^6 (617 of them) were listed, and the first 48 match the data. The only
squarefree term is 6.

### Answer: no (informal proof, complete)

Let n be a squarefree term. Then n >= 2, since A061395(1) = 0 differs from A001511(1) = 1.
Squarefree means v_2(n) is 0 or 1, so the least binary index is 1 or 2. The greatest prime
index then has to be 1 or 2, so gpf(n) is 2 or 3, and squarefree n is 2, 3 or 6.

- n = 2: least binary index 2, greatest prime index 1.
- n = 3: least binary index 1, greatest prime index 2.
- n = 6: both are 2.

So 6 is the only squarefree term.

### Notes for the Statement.lean writer

- Least binary index: `padicValNat 2 n + 1` (or `n.factorization 2 + 1`), which is
  A001511 for n >= 1.
- Greatest prime index: `Nat.primeCounting (n.primeFactors.max' h)`, or, to avoid the
  nonempty proof, `Nat.primeCounting ((Nat.primeFactorsList n).maximum?.getD 0)`. Check that
  for n = 1 this gives 0 (π 0 = 0), as A061395(1) = 0. Add `decide` checks: 6, 18, 20, 60 are
  terms and 2, 3, 30 are not.
- Claim: `∀ n : ℕ, 0 < n → Squarefree n → padicValNat 2 n + 1 = gpi n → n = 6`. Possibly
  also state that 6 is a term, which matches the wording "any squarefree terms > 6".
- Proof: from squarefree, `padicValNat 2 n ≤ 1`, so the largest prime factor is at most 3, so
  every prime factor is 2 or 3. Then n divides 6 (squarefree), so n is 1, 2, 3 or 6, and
  `decide` finishes.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and draft statement

**Freshness (2026-12-26).** The OEIS JSON (revision 6, last changed 2024-05-05) still ends
with the open question "Are there any squarefree terms > 6?" and gives no answer. Web
searches for "A372438" with "squarefree", "solved" and "proof" found nothing beyond the OEIS
neighbours. Still open.

**Statement.** Drafted [Statement.lean](../../../MathsFactory/OeisA372438/Statement.lean):
- `binaryIndices n`: the `k ≥ 1` with `n.testBit (k - 1)` (1-based positions of the 1s in the
  reversed binary expansion, as in the comment), filtered from `range (n + 1)`.
- `primeIndices n = n.primeFactors.image Nat.primeCounting` (the set of prime indices; the
  maximum of the multiset is the maximum of the set). A proved `example` checks it against
  the comment's literal wording: for `n ≠ 0`, `m ∈ primeIndices n ↔ 0 < m ∧
  Nat.nth Nat.Prime (m - 1) ∣ n`.
- `IsTerm n`: some `k` is both the least binary index and the greatest prime index (Min[bix]
  == Max[prix]); `1` is not a term, since it has no prime indices.
- `Claim : ∀ n, 0 < n → Squarefree n → IsTerm n → n ≤ 6` ("no squarefree terms > 6").
- `decide +kernel` checks: the entry's 60 example (binary indices {3,4,5,6}, prime indices
  {1,2,3}), the binary-index table for 6, 18, 20, 100, and that the terms up to 300 are
  exactly the first 13 data terms. Also: 6 is a squarefree term, and 1, 2, 3, 30 are not terms.
- The module builds in about 32 s. `statement: draft`, author claude-opus-5-5.

### Round 2: Lean proof against the draft

[Proof.lean](../../../MathsFactory/OeisA372438/Proof.lean) proves `theorem proof : Claim`,
following the informal argument from the scout notes:
1. `exists_binaryIndex_le_two`: squarefree gives `4 ∤ n`, so bit 0 is set (`n` odd) or bit 1
   is (`n ≡ 2 mod 4`), so 1 or 2 is a binary index and the least binary index `k` is `≤ 2`.
2. Every prime `p ∣ n` has `π(p) ≤ k ≤ 2`. `π` is monotone with `π(5) = 3` (by `decide`), so
   `p ≤ 4`, and `4` is not prime, so `p ∈ {2, 3}`.
3. `Nat.prod_primeFactors_of_squarefree`: `n` is the product of its prime factors, which
   divides `2 * 3`, so `n ∣ 6` and `n ≤ 6`.

`lake build MathsFactory.OeisA372438.Proof` succeeds (about 15 s for the file). `#print axioms`
shows only `propext`, `Classical.choice`, `Quot.sound`. `python tools/check.py oeis-A372438`
fails only with "statement is `draft`, must be `locked`". It needs a review by another family.
If the reviewer locks the statement unchanged, check.py should pass with no proof changes.

**Status: verified in Lean against the draft statement** (not yet official).
