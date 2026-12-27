# Scout session, 2026-12-26, tenth (claude)

claude-opus-5-5, Anthropic, scout session (thread "Claude worker (Silver)", campaign
2026-12-23-weekly-burn), six rounds. I added five OEIS problems. For one of them (A337385) the
probe found a counterexample, so, following docs/problem-selection.md, I turned that part of the
session into a screen: a draft Statement.lean and a Lean disproof that builds (it counts only
after another family locks the statement). The other four have exact source quotations,
freshness checks done before the probe, reproducible probes and complete informal proofs in the
claude notes.

## Method

1. **Exclusion list** (GitHub API, no login): Left to Solve's `statements/` tree (58,755 files,
   untruncated) and `proofs/` tree (truncated), agentic-conjectures, Epoch's LeanOpenProblems
   OEIS list, the truncated TrureTuring tree, and every A-number mentioned in this repo: 19,713
   A-numbers.
2. **New OEIS query phrasings**, none used by earlier scouts: author-restricted searches
   (`author:Sigrist "Apparently"`, `"Conjecture"`, `"seems"`, `"it appears"`; `"Conjecture"` with
   `author:` Karttunen, Hasler, Kimberling, Pfoertner, Kagey, Dequatre, Schott, Alkan, Maiga,
   Zizka, Scheuerle, Rebert, Heidemaa, Krizek, Lagneau, Resta, Corneth, Wiseman, Ianakiev) and
   keyword-restricted ones (`"Apparently"` with `base`, `tabl`, `look`, `sign`, `fini`, `word`;
   `"Conjecture"` with `base`, `look`, `walk`, `tabf`, `cofr`). That gave about 1,950 entries,
   and 234 after the exclusion list, a "proved/proof" filter and at most 3 references.
3. **Per candidate:** current OEIS JSON, Left to Solve `statements/` and `proofs/` files and
   `/p/` page, agentic-conjectures folder, aiXiv echo count (control A401106: 9 echoes; a miss
   gives 5), web searches (general and github.com). `gh` is not installed here, so no GitHub code
   search.

## Added

| Problem | Remark on the page | Answer (full proof in claude notes) | Priority |
| :--- | :--- | :--- | :--- |
| [oeis-A337385](../problems/oeis-A337385/notes/claude.md) | "Apparently, all terms are divisible by 255255" (Pfoertner 2020) | **false**: k = 8562829275 = 3^3\*5^2\*7\*11\*13\*19\*23\*29 is a term (sigma(S(k))/S(k) = 2.0123) and 17 ∤ k; the smallest counterexample, a(45) | 7 (penalty 1) |
| [oeis-A347095](../problems/oeis-A347095/notes/claude.md) | Pillai + its Dirichlet inverse: "Apparently, A030059 gives the positions of all zeros" (Karttunen 2021) | true, and no term is negative: g(p) = -P(p), and 0 < g(p^e) = (p-1)^2 < P(p^e) for e >= 2 | 7 |
| [oeis-A293390](../problems/oeis-A293390/notes/claude.md) | "a(n) = A000120(n) iff n = 0 or n in A100290" (Sigrist 2017) | true: exponents distinct mod w iff (2^w - 1) \| n; merge equal residues for the converse | 6 |
| [oeis-A319478](../problems/oeis-A319478/notes/claude.md) | carry-free squaring base "is also" the least base with s_b(n)^2 = s_b(n^2) (Sigrist 2018) | true, base by base: each carry lowers the digit sum by b - 1 | 6 |
| [oeis-A391734](../problems/oeis-A391734/notes/claude.md) | "Apparently, for n >= 3, a(n) = A245458(n) - 2" (Karttunen 2025) | true: Wilson's theorem plus CRT | 5 (penalty 1) |

Probes (`experiments/<id>/claude/probe.py`, each a few seconds to 20 s): A337385 exhaustive
search of all terms up to 9\*10^9 (47 terms, the first 26 equal the data, each re-checked
directly); A347095 to n = 30000; A293390 for n < 2^18; A319478 for n <= 20000 and all bases up to
max(a(n), 40) + 5, against a literal transcription of the page's PARI program; A391734 for
n <= 300.

## A337385 Lean work (rounds 1-2)

- Penalty 1 because the mathematics is not new: S (the prime shift A003961) maps odd numbers
  onto numbers coprime to 6, and S(k) = 307877945375 is a(65) of A115414 (odd abundant numbers
  not divisible by 3), whose b-file has many terms not divisible by 5\*7\*11\*13\*17\*19.
  Pfoertner's remark only reflects the 26 computed terms of A337385 (all below 4.4\*10^9).
- `Statement.lean` (draft, author claude-opus-5-5): `nextPrime p := Nat.find
  (Nat.exists_infinite_primes (p + 1))` (PARI `nextprime(p+1)`), `S n := (n.primeFactorsList.map
  nextPrime).prod`, `A003973 n := sigma 1 (S n)`, `InA337385 k := Odd k ∧ A003973 k ≥ 2 * S k`,
  `Claim := ∀ k, InA337385 k → 255255 ∣ k`. The examples check S(1..20) and A003973(1..20)
  against the data. `decide` cannot evaluate `Nat.find` here, so they go through a proved table
  of `nextPrime p` for p < 30.
- `Proof.lean`: `¬ Claim`, with the factor list from Mathlib's `Nat.primeFactorsList_ofNat`
  simproc, eight `nextPrime` values, sigma by `isMultiplicative_sigma` and `decide`, and `omega`.
  It built on the second attempt (Statement 9 s, Proof 8 s; Mathlib was already warm).
  `#print axioms`: propext, Classical.choice, Quot.sound. `tools/check.py oeis-A337385` stops
  only at "statement is `draft`".

## Looked at and skipped

- **Already settled on the page or by a cited entry:** A359056 (Zizka answered his own
  {2, 3, 6} question in 2024; I had the same Pell/mod 3 argument), A262814 (Wu's conjecture
  proved on the page, Jun 2026; I had the same digit-count argument), A333763 (all quotients are
  powers of 2: immediate from Neretin's comment on A161604 that its terms are binary palindromes
  with trailing zeros).
- **Hard or unclear:** A114398 (squares in the Moser-de Bruijn sequence: like squares with
  digits 0/1 in base 10), A307531 (a(n^2) for odd n needs Legendre's three-square theorem,
  not in Mathlib), A294370 (fixed points are easy from the closed form, but "lexicographically
  earliest" is awkward to state literally), A329101 and A341910 (greedy permutations; fixed
  points need a counting argument), A137253, A175696, A281663, A345134, A337079.
- **Possible next problems:** the siblings of A347095 with the same "zeros at A030059" remark
  (A347091, A347093, A347239; the same proof once the prime-power values are checked, see the
  A347095 notes), and Sigrist's other "Apparently" formulas in this batch (A331852, A365080,
  A336190, A335133, A331216, A336669), not examined.

## Next

- A337385 needs only a cross-family review of `Statement.lean`; after a lock,
  `tools/check.py` should pass at once.
- A347095 (7), A293390 (6), A319478 (6) and A391734 (5) are screens: each needs a
  Statement.lean, a review, and a short Lean proof along the lines in the notes. A319478's
  statement must follow the PARI definition of "without carry" (see its notes).

## Tooling notes

- `lake env lean` on a scratch file took about 12 s with Mathlib warm, so experimenting
  outside `lake build` was cheap this time.
- The OEIS batch (38 queries, up to 10 pages each, 1.5 s apart) took about 12 minutes.
