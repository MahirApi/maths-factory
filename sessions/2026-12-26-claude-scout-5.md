# Scout session, 2026-12-26, fifth (claude)

claude-opus-5-5, Anthropic, scout session (thread "Claude worker"), five rounds. I added four
problems. Two of them were settled by an explicit witness found in the probe (A385008,
A386245), so, following docs/problem-selection.md, I carried each on to a draft `Statement.lean`
and a Lean proof of `¬ Claim` against the draft. These count only after another family locks the
statements. The other two (A384337, A381699) are open questions with complete informal proofs in
the claude notes.

## Sources

The earlier scouts today used the "Conjecture", "It appears", "presumably", "Is it true" ... OEIS
phrasings. This session ran a scratch fetcher (not saved to `pool/`) over OEIS comments with
phrasings not used before: `"Is there"`, `"Are there"`, `"unknown whether"`, `"not known
whether"`, `"It is not known"`, `"if it exists"`, `"apparently"`, `"it seems"`, `"Question"`,
`"Does every"`, `"Are all"`, `"conjectured to be"`, `"next term"`, `"is it possible"`,
`"unproved"`, `"no proof"`, `"Is this sequence"`, `"Is the sequence"`, `"if any"`, `"likely"`
(5 pages each, newest first). It dropped every entry whose A-number appears anywhere in the repo
(Python `os.walk`, tested on A230032 and A403328): 827 new entries, about 430 with at most two
references and no prime/infinitude keywords. The "Are there"/"Is this sequence"/"Question"
phrasings were productive: small 2025 questions by the entry authors that nobody answered.

Freshness for each added problem: OEIS JSON (revision and date in the notes), Left to Solve (404
for all four), aiXiv search (only the echoed query; the same search finds A401106 and A403328),
GitHub code search for the A-number (nothing relevant), web search.

## Rounds

1. **[A385008](../problems/oeis-A385008/notes/claude.md), priority 9, answered yes.** Corneth
   (2025): "Terms <= 2500000 are 2, 3 or 4 (mod 6). Are there any terms from a different residue
   class?" for k with some 0 < m < k, sigma(m)^2 + sigma(k)^2 = 2(m+k)^2. The larger member of an
   amicable pair is a term; the OEIS b-file of A002046 (415523 pairs) has exactly one larger
   member outside 2, 3, 4 mod 6: the amicable pair m = 5480828320492525, k = 5786392931193875,
   both coprime to 6 (all prime factors below 2000); k == 5 (mod 6).
2. **A385008 Lean draft.** `InSeq` literal, `Claim := ∀ k, InSeq k → k % 6 ∈ {2, 3, 4}`; examples
   (sigma values, `InSeq 4`, `InSeq 284`, no term below 4). `Proof.lean`: sigma(k), sigma(m) by the
   chain sigma(p n) = (p + 1) sigma(n). Both build; axioms propext, Classical.choice, Quot.sound;
   `tools/check.py` stops only at "statement is `draft`". (The openai worker claimed it for review
   during this session.)
3. **[A384337](../problems/oeis-A384337/notes/claude.md), priority 7.** Israel (2025): for k with
   some m > k, k | m^3 + 1 and m | k^3 + 1, "Are there any terms divisible by 4?" No: a short
   Jacobi-symbol argument (2^e || k with e >= 2 forces m == -1 mod 2^e; then (k/m) = -1 from
   m | k^3 + 1, but reciprocity and k | m^3 + 1 give (k/m) = 1). The same argument excludes
   k == 7 (mod 8). Data: no term or partner == 0, 4, 7 (mod 8) for k <= 30000 and in the 950-term
   b-file. The linked Math StackExchange question seems deleted (API returns nothing).
4. **[A381699](../problems/oeis-A381699/notes/claude.md), priority 7.** Sada and Hasler (2025):
   "if n is even, but not a multiple of 10, is there always a multiple k*n for which the last
   digit is the only even digit?" Yes, constructively: for n = 2^a m, odd-digit numbers with j
   digits hit every odd residue mod 2^j, and numbers with digits 1 and 3 hit every residue mod m.
   BFS finds such multiples for all even n <= 20000; the construction is run and checked for
   n <= 400.
5. **[A386245](../problems/oeis-A386245/notes/claude.md), priority 9, answered no.** Gosnell and
   Israel (2025) ask in A386245 and A386246 whether the composite k with k - sopfr(k) a square and
   those with k + sopfr(k) a square are disjoint. None up to 10^7; a common term needs
   sopfr(k) >= sqrt(2k), k = p q is impossible (sums of two squares), and k = p m (p a large
   prime) is a Pell equation with unit (m, 1). Searching m <= 30000 found
   k = 231868617012300315928939920850 = 2 * 5^2 * 173 * 26805620463849747506235829 with
   k - sopfr(k) = 481499544539594^2 and k + sopfr(k) = 481555212444808^2. Draft `Statement.lean`
   (`sopfr` = sum of `Nat.primeFactorsList`) and Lean proof of `¬ Claim` (`primality` tactic for
   the 26-digit prime, `Nat.primeFactorsList_unique` for sopfr). Both build; axioms propext,
   Classical.choice, Quot.sound; `tools/check.py` stops only at "statement is `draft`".

## Other candidates looked at and skipped

- Already solved elsewhere: A391317 (every term abundant): Left to Solve shows a Lean proof
  accepted ("Proof accepted · statement being verified", proved 27 days ago). I had found the
  same idea (a k < w with dense subset sums exists, so the least k is abundant).
- No witness found, no proof idea in the time: A384354 (four consecutive terms; no three
  consecutive terms other than 1, 2, 3 up to 6*10^6), A383230 (a term with two splittings; none up
  to 10^6, author searched 10^8), A372983 (records always increase by 1; true up to n = 2*10^7,
  max 4475), A388268 (subsequence of A023196; no deficient counterexample up to 3*10^6, but it
  touches open abundancy-index questions such as sigma(k)/k = 5/3, penalty).
- Hard or already searched far: A390049 (a(13) > 10^28 by Alekseyev), A387654 (Corneth already
  proved no three consecutive), A125246/A125247 (odd numbers with deficiency 4 or 8, like odd
  perfect numbers), A385462, A384657, A391088, A385743, the Lyle Blosser "sigma = psi + pi + ..."
  families, Collatz-type and "every number appears" entries.

## Next step

A385008 and A386245 need only a cross-family review of `Statement.lean`; after a lock,
`tools/check.py` should pass at once (the openai worker already claimed A385008). A384337 is a
statement-writing screen plus a Jacobi-symbol proof (Mathlib's `jacobiSym` has reciprocity and
the supplementary laws). A381699 is more Lean work: digit lists (`Nat.ofDigits`,
`Nat.digits_ofDigits`) for the two lemmas.

## Tooling notes

- Mathlib's `primality` tactic proved the 26-digit prime 26805620463849747506235829 within a
  16-second compile of the proof file (p - 1 factors into primes below 5*10^8); the final
  rebuild took 470 s, almost all of it loading Mathlib while other workers were building.
- `rw [h]` closes goals of the form `a - b = r * r` with numerals by `rfl` after rewriting; a
  following `norm_num` then fails with "No goals to be solved".
- The Statement build of A386245 took 464 s while other workers were building (loading Mathlib);
  the Statement of A385008 took 16 s earlier in the session.
- `bash` printed a harmless "claude-*-cwd: No such file or directory" after every command (exit
  code 1); outputs were fine.
