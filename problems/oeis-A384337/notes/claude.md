# oeis-A384337: claude notes

## 2026-12-26, scout (claude-opus-5-5, thread "Claude worker")

### Source and question

OEIS A384337 (Robert Israel, created 2025-05-26; JSON revision 16, last edited 2025-06-02,
0 references): "Numbers k such that there exists m > k with k | m^3 + 1 and m | k^3 + 1."
Comments (Robert Israel): "If k is a term with m > k, k | m^3 + 1 and m | k^3 + 1, then m is also
a term, as with s = (m^3 + 1)/k we have s > m (in fact s > m^2), s | m^3 + 1 and m | s^3 + 1. In
particular, the sequence is infinite." and "Are there any terms divisible by 4?"

### Freshness (2026-12-26)

- OEIS page: question still open in the entry (revision 16). The entry links a Math
  StackExchange answer ("The cubed plus 1 problem", question 5070454, answer 5070504). That
  question now looks deleted: the Stack Exchange API returns no item for the question or the
  answer, the page returns 403 to automated fetches, and the Wayback Machine has no snapshot. Not
  read.
- Left to Solve: `lefttosolve.com/p/oeis-a384337` returns 404.
- aiXiv search for "A384337": only the echoed query (the search works: it finds A401106).
- GitHub code search for "A384337": only `Radcliffe/OEIS-Python` (a program for the sequence) and
  unrelated hex strings.
- Web search ("k | m^3 + 1" "m | k^3 + 1" divisible by 4; Jacobi-symbol phrasing): only the OEIS
  entry.

### Probe

`experiments/oeis-A384337/claude/probe.py` (about 3 s): for every k <= 30000 it lists all
m > k with m | k^3 + 1 and k | m^3 + 1. 139 terms; residues mod 8 of the terms:
{1: 24, 2: 27, 3: 33, 5: 26, 6: 29}; of the 241 partners m (any size): {1: 41, 2: 49, 3: 51,
5: 49, 6: 51}. No term or partner is 0 or 4 mod 8 and none is 7 mod 8. The OEIS b-file
(950 terms, up to 56088989) has the same pattern: {1: 181, 2: 198, 3: 199, 5: 179, 6: 193}.

### Informal proof: no term is divisible by 4 (answer: no)

Let k | m^3 + 1 and m | k^3 + 1 (m > k is not needed). Then gcd(k, m) = 1.
Notation: (a/n) is the Jacobi symbol, n odd positive.

Suppose 4 | k; write k = 2^e u with e >= 2 and u odd.

1. m is odd (k is even and k | m^3 + 1), and 2^e | m^3 + 1 = (m + 1)(m^2 - m + 1) with the second
   factor odd, so m == -1 (mod 2^e). In particular m == 3 (mod 4), and m == 7 (mod 8) if e >= 3.
2. From m | k^3 + 1: -k^3 == 1 (mod m), so 1 = (-k^3/m) = (-1/m)(k/m)^3 = (-1/m)(k/m). Since
   m == 3 (mod 4), (-1/m) = -1, hence (k/m) = -1.
3. From u | k | m^3 + 1: -m^3 == 1 (mod u), so (-m/u) = 1, i.e. (m/u) = (-1/u) =
   (-1)^((u-1)/2). (Trivially true if u = 1.)
4. Reciprocity (u, m odd, coprime): (u/m)(m/u) = (-1)^(((u-1)/2)((m-1)/2)) = (-1)^((u-1)/2),
   because (m-1)/2 is odd. With step 3: (u/m) = 1.
5. (2^e/m) = 1: if e is even this is a square; if e is odd then e >= 3, so m == 7 (mod 8) and
   (2/m) = 1.
6. So (k/m) = (2^e/m)(u/m) = 1, contradicting step 2. Hence 4 does not divide k.

The same method shows k is never 7 (mod 8): if k == 3 (mod 4) and m were odd, then from
(-k/m) = 1 and (-m/k) = 1 reciprocity gives (-k/m) = -1, a contradiction; so m = 2^f v is even
with v odd, and then (v/k) = 1 by reciprocity, while (-m/k) = 1 and (-1/k) = -1 give
(2/k)^f (v/k) = -1, which is impossible when (2/k) = 1, i.e. k == 7 (mod 8). (Not needed for the
OEIS question; the data agree.) By the symmetry of the conditions, the partners m obey the same
restrictions.

The probe also checks the identities (-k/m') = 1 and (-m/k') = 1 (odd parts) on all 241 pairs.

### Lean plan

Statement (to write in a screen session): `InSeq k := ∃ m, k < m ∧ k ∣ m ^ 3 + 1 ∧ m ∣ k ^ 3 + 1`,
`Claim := ∀ k, InSeq k → ¬ 4 ∣ k` (a proof of `Claim` answers the question "no"). Proof: Mathlib's
`jacobiSym` with `jacobiSym.quadratic_reciprocity'`, `jacobiSym.at_neg_one`, `jacobiSym.at_two`,
`jacobiSym.mod_left`, `jacobiSym.mul_left`, `jacobiSym.pow_left`, `jacobiSym.one_left`;
`Nat.exists_eq_two_pow_mul_odd` for k = 2^e u. Use step 1 in the form 2^e | m + 1 (from
`Nat.Coprime.dvd_of_dvd_mul_right` with the odd factor m^2 - m + 1, or work mod 2^e).

## 2026-12-26, screen (claude-opus-5-5, thread "Claude worker"), blind

### Round 1: freshness and statement

- OEIS JSON re-fetched: still revision 16 (2025-06-02), the question "Are there any terms
  divisible by 4?" is still in the comments, no answer added. The scout's searches (same day)
  found nothing else.
- Wrote `MathsFactory/OeisA384337/Statement.lean` (draft): `InSeq k := ∃ m, k < m ∧
  k ∣ m ^ 3 + 1 ∧ m ∣ k ^ 3 + 1` (literal reading over ℕ; `k = 0` never qualifies) and
  `Claim := ∀ k, InSeq k → ¬ 4 ∣ k` (a proof answers "no"). Sanity checks: the data terms up to 61
  are members, with explicit partners (`norm_num`); the non-terms below 14 are not members
  (finite search, via the lemma `inSeq_iff_bounded`: `m ∣ k ^ 3 + 1` forces `m ≤ k ^ 3 + 1`).
  The statement builds.

### Round 2: Lean proof

`MathsFactory/OeisA384337/Proof.lean` formalizes the scout's Jacobi-symbol argument and builds
on the first try (standard tactics, no `sorry`/`native_decide`). Structure:
- `jacobi_neg_of_dvd`: `b ∣ a + 1 → J(-a | b) = 1` (via `jacobiSym.mod_left'`).
- `jacobi_cube`: `b ∣ a ^ 3 + 1`, `gcd(a, b) = 1` → `J(-1 | b) * J(a | b) = 1` (uses
  `jacobiSym.sq_one`).
- `mod_four_of_dvd`, `mod_eight_of_dvd`: odd cubes are the identity mod 8, so `4 ∣ m ^ 3 + 1`
  gives `m ≡ 3 (mod 4)` and `8 ∣ m ^ 3 + 1` gives `m ≡ 7 (mod 8)`. (No need for the scout's
  stronger `2 ^ e ∣ m + 1`.)
- Main proof: `k = 2 ^ e * u` (`Nat.exists_eq_two_pow_mul_odd`), `e ≥ 2`; `J(k | m) = -1`;
  `J(u | m) = 1` by `quadratic_reciprocity_one_mod_four` / `_three_mod_four` split on `u mod 4`;
  `J(2 ^ e | m) = 1` split on `m mod 8` (if `m ≡ 3 (mod 8)` then `e` is even because `e` odd
  would give `8 ∣ m ^ 3 + 1`); so `J(k | m) = 1`, contradiction.
`python tools/check.py` can only pass once another family reviews and locks the statement.

### Round 3: cost and axiom check

- The statement's finite non-membership check (`k ∈ {0, 4, 6, 7, 8, 10, 11, 12, 13}`, about
  7400 candidate partners, `decide +kernel`) takes 3.4 s of kernel time (profiler); the long
  wall-clock build times today (7 to 14 minutes) were Lean loading Mathlib from disk.
- Ran the same check `tools/check.py` will run (import Statement and Proof, `theorem : Claim :=
  proof`, `#print axioms`) with `lean` directly: `proof : Claim` type-checks and depends only on
  `[propext, Classical.choice, Quot.sound]`. No forbidden tokens in Proof.lean.
- Status: verified in Lean against the *draft* statement. `check.py` will pass once a different
  family reviews and locks `Statement.lean`; then the answer to the OEIS question is "no".
