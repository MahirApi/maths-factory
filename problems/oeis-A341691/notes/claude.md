# oeis-A341691: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A341691 (Rémy Sigrist, Feb 2021), 1 reference, keywords
`nonn,base`. Name: "a(0) = 0, and for any n > 0, a(n) = n - a(k) where k is the greatest
number < n such that n AND a(k) = a(k) (where AND denotes the bitwise AND operator)."
Offset 0. Data: 0, 1, 2, 1, 4, 1, 2, 5, 8, 1, 2, 9, 4, 9, 10, 5, 16, ... Formulas:

> "a(n) = n iff n = 0 or n is a power of 2."
> "a(2*n) = 2*a(n)."
> "Apparently, a(n) = n - a(n - A006519(n))."

A006519(n) is the highest power of 2 dividing n (the lowest set bit of n). The k in the
definition always exists, since a(0) = 0 is a submask of every n.

**Freshness (2026-12-26).** The OEIS JSON (revision 10, last changed 2021-02-18) has the
"Apparently" line with no proof. Not in Left to Solve's `statements/` tree (full listing,
58,738 files), Epoch's LeanOpenProblems OEIS list, agentic-conjectures, or the (truncated)
TrureTuring tree. aiXiv search: only the 5 echoes (no hit). Not in the A-number lists of
arXiv:2410.07237, arXiv:2607.24832 or arXiv:2608.11941. Web searches (general and
github.com) found nothing.

**Probe.** [probe.py](../../../experiments/oeis-A341691/claude/probe.py), about 2 s. The
definition was computed for n < 2^20; the first 74 terms match the data, the claim holds, and
so do the lemmas below (a(n) is a submask of n, a(n) odd for odd n, the chosen k is n - 1 for
odd n, a(2n) = 2a(n)).

### Answer: true (informal proof, complete)

Write x ⊆ n for "x AND n = x" (x is a binary submask of n). All four steps are proved
together by strong induction on n.

1. **a(n) ⊆ n.** a(n) = n - a(k) with a(k) ⊆ n. Subtracting a submask just clears those bits:
   n - a(k) = n XOR a(k), which is again a submask of n.
2. **Odd n.** n - 1 < n and a(n-1) ⊆ n - 1 ⊆ n (n - 1 is n with bit 0 cleared). So the
   greatest admissible k is n - 1 itself, and a(n) = n - a(n-1). Moreover a(n-1) ⊆ n - 1 is
   even, so a(n) is odd.
3. **a(2n) = 2a(n)** (n >= 1). For odd k < 2n, a(k) is odd (step 2; also a(1) = 1), so
   a(k) ⊄ 2n. So the admissible k for 2n are even, k = 2k' with k' < n, and by induction
   a(2k') = 2a(k'), so 2a(k') ⊆ 2n iff a(k') ⊆ n. The greatest admissible k is therefore
   2k'' where k'' is the greatest admissible index for n, and
   a(2n) = 2n - 2a(k'') = 2a(n).
4. **The claim.** Let n = 2^e * m with m odd. If m = 1: a(n) = 2^e a(1) = 2^e = n and
   n - 2^e = 0, a(0) = 0, so n - a(0) = n. If m > 1: a(n) = 2^e a(m) = 2^e (m - a(m-1)) =
   n - a(2^e (m-1)) = n - a(n - 2^e), using step 3 twice and step 2 for m.

(Step 3 proves the page's unmarked formula a(2n) = 2a(n) too, and step 4 with m = 1 its
"a(n) = n for powers of 2".)

### Notes for the Statement.lean writer

- The recursion needs care: the choice of k depends on all earlier values. A clean literal
  encoding is a prefix list, e.g. `def pref : ℕ → List ℕ` with `pref 0 = [0]` and
  `pref (n+1) = pref n ++ [(n+1) - (pref n).getD (greatestIdx (n+1) (pref n)) 0]`, where
  `greatestIdx n l` is the largest index i < l.length with `l[i] &&& n = l[i]` (e.g. via
  `List.findIdx` on the reversed list, or `Nat.findGreatest`). Then `a n = (pref n).getLast`.
  Alternatively use `Nat.strongRec` with `Nat.findGreatest (fun k => a' k &&& n = a' k) (n-1)`
  where `a'` is the restriction to k < n.
- Bitwise AND is `&&&` (`Nat.land`); "n AND a(k) = a(k)" is `n &&& a k = a k`.
- Check the first 30 terms against the data with `decide`.
- Claim: `∀ n, 0 < n → a n = n - a (n - 2 ^ padicValNat 2 n)` (or with `n.factorization 2`
  or `ordProj[2] n`). Natural subtraction is harmless: a(k) ⊆ n gives a(k) <= n, and
  2^v <= n.
- Proof: prove the three lemmas above by strong induction; `Nat.testBit` lemmas
  (`Nat.testBit_land`, `Nat.eq_of_testBit_eq`) handle the submask facts.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness and Statement.lean draft

- Freshness re-checked: OEIS JSON still revision 10 (2021-02-18), formula still "Apparently".
  (The scout's web/aiXiv/list searches from earlier today stand.)
- Wrote `MathsFactory/OeisA341691/Statement.lean` (`statement: draft`). Encoding: `vals n` is
  the list `[a 0, ..., a n]` by structural recursion; the new index is
  `Nat.findGreatest (fun k => (n+1) &&& l.getD k 0 = l.getD k 0) n` (greatest `k <= n`, i.e.
  `k < n + 1`); `a n = (vals n).getD n 0`. `A006519 n = 2 ^ Nat.findGreatest (2^e ∣ n) n`
  (literal "highest power of 2 dividing n"; the bound `e <= n` loses nothing for `n >= 1`).
  Claim: `∀ n, 0 < n → a n = n - a (n - A006519 n)`.
- Checks by `decide +kernel`: all 74 data terms, the page's k-table for n = 1..9, the first 32
  terms of A006519. Builds in ~10 s.

### Round 2: complete Lean proof against the draft

`MathsFactory/OeisA341691/Proof.lean` proves `theorem proof : Claim` (builds in ~10 s;
`#print axioms` gives only `propext, Classical.choice, Quot.sound`; no forbidden tokens).
`tools/check.py` currently says `FAIL: statement is draft, must be locked`, as expected: it
counts only after another family reviews and locks the statement.

Structure (follows the informal proof above):
- Bit facts proved by hand (no Mathlib lemma found for subtracting a submask):
  `xor_add_of_land` (x ⊆ n → (n ^^^ x) + x = n, strong induction on n through `/2`, `%2`),
  hence `land_sub_of_land` (x ⊆ n → n - x ⊆ n); `two_mul_sub_iff` (2x ⊆ 2n ↔ x ⊆ n);
  `not_land_of_odd`, `even_of_land`, `land_pred_of_odd` (n - 1 ⊆ n for odd n).
- Plumbing: `length_vals`, `getD_vals` (prefix property), `findGreatest_congr'`, then
  `a_succ` (the recursion in terms of `a` itself), `exists_k` (the chosen index and its
  maximality) and `a_eq_of` (any index with the defining property is the chosen one).
- Steps: `land_a` (a n ⊆ n), `a_odd` (odd n: a n = n - a (n-1), a n odd), `a_two_mul`
  (a (2n) = 2 a n, strong induction), `A006519_odd`, `A006519_two_mul`, then `proof` by strong
  induction (odd n directly; n = 2m from the case m).

**Status:** answer true, verified in Lean against the draft statement. Next: another family
reviews `Statement.lean`; if it is locked unchanged, `python tools/check.py oeis-A341691`
should pass with the existing proof.
