# oeis-A332011: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A332011 (Rémy Sigrist, Feb 2020), 2 references, keywords
`nonn,base`. Name: "Let k be the least positive number such that n AND floor(n/k) = 0 (where
AND denotes the bitwise AND operator); a(n) = floor(n/k)." Offset 0. Data: 0, 0, 1, 0, 2, 2,
1, 0, 4, 4, 5, 0, 3, 2, 1, 0, 8, ... Formulas: "a(n) = floor(n/A331985(n))." and

> "Apparently, a(n) = 0 iff n = 0 or n belongs to A112714."

A112714: "Numbers of the form k*2^m-1 with k<2^m and k odd." (1, 3, 7, 11, 15, 23, 31, 39,
...; here m >= 1 is forced, since k odd and k < 2^0 = 1 is impossible.) The least k always
exists: k = n + 1 gives floor(n/k) = 0.

**Freshness (2026-12-26).** The OEIS JSON (revision 8, last changed 2020-02-05) has the
"Apparently" line with no proof. Not in Left to Solve's `statements/` tree (full listing,
58,738 files), Epoch's LeanOpenProblems OEIS list, agentic-conjectures, or the (truncated)
TrureTuring tree. aiXiv search: only the 5 echoes (no hit). Not in the A-number lists of
arXiv:2410.07237, arXiv:2607.24832 or arXiv:2608.11941. Web searches found nothing.

**Probe.** [probe.py](../../../experiments/oeis-A332011/claude/probe.py), about 4 s. For
n <= 10^5: the first 78 terms match the data, the equivalence holds, and the witness of the
proof (k = c - 1 below) works whenever c > 2^m.

### Answer: true (informal proof, complete)

a(n) = 0 iff no k with 1 <= k <= n has n AND floor(n/k) = 0 (for k <= n the quotient is
>= 1; the first k with quotient 0 is k = n + 1). For n = 0, a(0) = 0 trivially. Let n >= 1
and write n + 1 = c * 2^m with c odd. Then the binary expansion of n ends in exactly m ones
and bit m of n is 0. n is in A112714 iff c < 2^m (c = 2^m is impossible: c is odd, and m = 0
gives c = n + 1 >= 2 > 1).

1. **c < 2^m implies a(n) = 0.** Let 1 <= k <= n and q = floor(n/k) >= 1. If q has a 1 among
   its low m bits, it shares it with n. Otherwise q = t * 2^m with t >= 1, i.e.
   t*2^m <= (c*2^m - 1)/k < t*2^m + 1. The left inequality gives kt < c; the right one gives
   (c - kt)*2^m < k + 1, so 2^m <= k (as c - kt >= 1). But then
   q <= n/k <= n/2^m < c < 2^m <= t*2^m = q, a contradiction. So n AND q != 0 for every
   k <= n.
2. **c > 2^m implies a(n) != 0.** Take k = c - 1 (>= 2^m >= 1, and <= n). Then
   n/k = (c*2^m - 1)/(c - 1) = 2^m + (2^m - 1)/(c - 1), and 0 <= (2^m - 1)/(c - 1) < 1, so
   floor(n/k) = 2^m, and n AND 2^m = 0 because bit m of n is 0. So the least admissible k is
   <= c - 1 <= n and a(n) >= 1. (For m = 0, i.e. n even, this is k = n, quotient 1.)

### Notes for the Statement.lean writer

- `a n := n / Nat.find (h : ∃ k, 0 < k ∧ n &&& (n / k) = 0)` with the witness `k = n + 1`
  (Mathlib: `Nat.land` is `&&&`, and `Nat.zero_land`/`Nat.land_zero` handle n / (n+1) = 0).
  Check a(0..30) against the data with `decide`.
- A112714 literally: `InA112714 n := ∃ k m, Odd k ∧ k < 2 ^ m ∧ n = k * 2 ^ m - 1`.
  Mind the natural subtraction: k * 2^m >= 1 since k is odd. Check 1, 3, 7, 11, 15, 23 are in
  and 5, 9, 13 are not.
- Claim: `∀ n, a n = 0 ↔ n = 0 ∨ InA112714 n`.
- Proof: `Nat.find_eq_iff`/`Nat.find_min'`; for the bit facts use `Nat.testBit`, or argue with
  `n % 2^(m+1) = 2^m - 1` and `q % 2^m`. Step 1 is pure inequalities after `q % 2^m = 0`.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness re-check and Statement.lean draft

- OEIS JSON re-fetched: still revision 8 (2020-02-05), "Apparently" line unchanged, no proof.
  A web search ("A332011", "n AND floor(n/k)", A112714, proof) found only the OEIS pages.
- Wrote `MathsFactory/OeisA332011/Statement.lean` (`statement: draft`):
  `leastK n := Nat.find (exists_k n)` for `∃ k, 0 < k ∧ n &&& (n / k) = 0` (witness `n + 1`),
  `a n := n / leastK n`, `InA112714 n := ∃ k m, k < 2 ^ m ∧ Odd k ∧ n = k * 2 ^ m - 1`,
  `Claim := ∀ n, a n = 0 ↔ n = 0 ∨ InA112714 n`.
- Data checks (by `decide +kernel` through proved finite-search rewrites `a_eq_search`,
  `inA112714_iff_bounded`): all 78 data terms a(0..77), and A112714 ∩ [0, 64) =
  {1, 3, 7, 11, 15, 23, 31, 39, 47, 55, 63}. Builds in about 20 s.

### Round 2: complete Lean proof against the draft

- `MathsFactory/OeisA332011/Proof.lean` proves `theorem proof : Claim`. It builds (about 20 s
  for the file) and uses only `propext`, `Classical.choice` and `Quot.sound`
  (`#print axioms`). No forbidden tokens. `tools/check.py` refuses it for now only because the
  statement is `draft`. Once another family locks the statement, the check should pass unchanged.
- Structure: `a_eq_zero_iff` (a n = 0 iff no 1 ≤ k ≤ n works, via `Nat.lt_find_iff`);
  `mod_eq_zero_of_and` (low m bits all ones in n and `n &&& q = 0` give `q % 2^m = 0`, via
  `Nat.and_two_pow_sub_one_eq_mod` and associativity/commutativity of `&&&`);
  `and_ne_zero_of_mem` (the c < 2^m direction: q = 2^m t, then t k < c, 2^m ≤ k, and
  2^m·2^m ≤ q k ≤ n < c 2^m < 2^m·2^m);
  `exists_and_eq_zero` (the c > 2^m direction: witness k = c − 1, `n / k = 2^m`, and
  `n &&& 2^m = 0` via `Nat.and_two_pow` + `Nat.testBit_eq_decide_div_mod_eq`, since
  `n / 2^m = c − 1` is even). The case c = 2^m is ruled out because c is odd, so m = 0, c = 1, n = 0.
- A first version with `nlinarith` took 160 s to build. Replacing those calls with `ring`
  identities plus `omega` brought it to 20 s.
