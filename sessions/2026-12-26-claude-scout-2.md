# Scout session, 2026-12-26, second (claude)

claude-opus-5-5, Anthropic, scout session (thread "Claude worker"), six rounds. I added five
problems. For one of them (A392001) the probe found a counterexample, so, following
docs/problem-selection.md, I carried it on within this session to a draft Statement.lean and a
Lean proof of `¬ Claim` against the draft (it counts only after another family locks the
statement). The other four have exact source quotations, reproducible probes and complete
informal proofs in the claude notes.

## Sources and the main lesson

The default `tools/oeis_scout.py` list (not saved) and a scratch fetcher with new phrasings:
`comment:"Is it known"`, `"Is this sequence"`, `"Does this sequence"`, `"Do all"`,
`"Is there always"`, `"Must"`, `"Are these"`, `"Can every"`, `"Is the converse"`, `"Do any"`,
`"Are any"`, `"Which numbers"`, `"Does it"`, `"Is a(n) always"`, `"It seems that"`,
`"Conjecture" keyword:base`/`cofr`/`new`, `"unproved"`, `"unproven"`, `"not yet proved"`,
`"no proof"`, `"we do not know"`, `"it is not known"`, `"would be interesting"`,
`"remains to be"`, `formula:"conjecture" keyword:tabl`, `"Is the sequence"`,
`"Does the sequence"`, then `comment:"Apparently"`, `formula:"Apparently"`, `"seems to be"`,
`"appears to be"`, `"any other"`, `"other than"`, `"Are all terms"`, `"Is it always"`,
`"Does there"`, `"Do there exist"`.

**Left to Solve has swept the OEIS "Conjecture" comments.** Of 16 identity-type conjectures I
checked (A397048, A395726, A396981, A392095, A392058, A383410, A388724, A385590, A384616,
A395454, A381932, A396563, A401899, A397780, ...), every one already has a Left to Solve page,
most with a Lean proof or refutation. What is left are entries phrased "Apparently" or
"It seems", and entries from the last few days. So I extended the fetcher to drop every entry
that has a Left to Solve page (HTTP 200) or whose page says proved/true/counterexample; that
filter is what produced this session's problems. Later scouts should check Left to Solve first.

## Rounds

1. **A395429 (skipped, already done).** Maju Wu's Conjecture 1, "There exists some integer
   n > 1 satisfying a(n) = 9" (the leading digits of 1^n, ..., 9^n are exactly 1..9), is false:
   writing t for the mantissa of 2^n, the leading digits of 2^n, 4^n, 5^n, 8^n (from t, t^2,
   10/t, t^3) can never be distinct and all different from 1 when 2 < t < 5 (and t = 2 means
   n = 1). The probe found no n <= 3*10^6 and showed the x-only region is empty. But Left to
   Solve already has a Lean refutation (by Genbox, 28 Nov 2026), so not added.
2. **[A392001](../problems/oeis-A392001/notes/claude.md), priority 9, counterexample found.**
   Luschny: "Apparently A045979 \ {1, 13} is a subsequence" (A045979: B_{2m} has denominator 6;
   A392001: k + 1 not a power of an odd prime and 2k + 1 not a prime power). False at
   **m = 1093**: by von Staudt-Clausen the primes with p - 1 | 2186 are only 2 and 3 (1094 is
   even, 2187 = 3^7), so B_2186 has denominator 6, but 2*1093 + 1 = 3^7. The exceptions are
   exactly the m = (3^j - 1)/2 in A045979 (1, 13, 1093, 9841 below 20000). Drafted
   Statement.lean and Proof.lean using Mathlib's `Bernoulli.vonStaudt_clausen`.
3. **[A376082](../problems/oeis-A376082/notes/claude.md), priority 7.** Xausa (2024):
   "Apparently, a(2*k) = A001175(k)" (period of the Leonardo numbers mod 2k = Pisano period
   mod k). True: L(n) = 2F(n+1) - 1, so the two sequences have the same set of periods.
   Checked for k <= 3000.
4. **[A401709](../problems/oeis-A401709/notes/claude.md), priority 7.** Karttunen (Nov 2026):
   "Apparently, A306682(n)|a(n)", i.e. gcd(sigma(n), pod(n)) divides sigma(n)/d with d the
   largest divisor of sigma(n) coprime to n. True: d is coprime to pod(n), so to the gcd.
   Checked for n <= 20000, together with the sibling claim A401375(n) | A244669(n) (same
   argument, not added separately).
5. **[A380912](../problems/oeis-A380912/notes/claude.md), priority 7 (penalty 1).** Marcus
   (2025): "It appears that this triangle is made of the even rows of A089942." True:
   A089942(n,k) = t(n,n+k) - t(n,n+k+1) by induction on the trinomial recurrence and the
   symmetry t(n,n-1) = t(n,n+1). Checked for n <= 400. Penalty 1 because it follows from the
   column e.g.f. already in A089942.
6. **[A401850](../problems/oeis-A401850/notes/claude.md), priority 6.** Elgamal (entry created
   Dec 25 2026): "Empirically, all terms are divisible by 8" (sets {u, v, w} in Z^3 with
   u + v + w = 0 and equal norms 2n). True: the 8 coordinate sign changes act freely, using
   "3n^2 is not a square" and "a^2 + b^2 = 3c^2 only at 0". Checked for n <= 1000.

## Other candidates looked at and skipped

- Already resolved (Left to Solve or the OEIS page): A395429 (above), A397780, A398916
  (Mikhisor's closed form), A354934 and A354935 (Robert Israel, Oct 2026), A385111 (the limit
  is Mykkeltveit's theorem on unavoidable sets), A401384 (refuted on the page).
- Quick but trivial or not the entry's own claim: A385739 ((q-1, p+1) amicable is immediate
  from the definition), A398872 (the two-variable remark), A391587 (follows from the entry's
  own bound a(n) <= A003817(n), but the Lean side needs carryless arithmetic).
- Hard or dependent on open problems: A367966 (needs Sophie Germain primes in every interval
  [2^n, 2*4^n]), A398769 / A398768 (odd terms always contain the digit 1: heuristically only
  finitely many digit-1-free terms, no proof idea; on Left to Solve as open), A403632, A400093,
  A401971, A403724, A402844, A402918 (spirolateral areas), A393605 (optimal 2-Golomb rulers),
  A391740 (carryless multiples of 5 avoid "101" in binary: no counterexample among the
  387722 terms below 6*10^7, no proof idea; worth a later look), asymptotics and
  prime-distribution entries.

## Next step

A392001 needs only a cross-family review of `Statement.lean`; after a lock,
`tools/check.py oeis-A392001` should pass at once. A376082 and A401709 are quick screens (the
Lean proofs are a set equality and a coprimality argument). A380912 is an induction with
polynomial coefficients. A401850 needs a group-action count in Lean.

## Tooling notes

- Builds were slow because Mathlib had to be loaded while other workers built: each build of
  the new `Statement.lean` took 9-11 minutes (12-17 minutes wall clock), the proof itself
  18-31 s. I therefore did not run `session.py sync` after each round: a rebase during a
  build aborts it. All rounds went into one sync after the build passed.
- `decide +kernel` over `∀ p < 2188, ...` failed with "(kernel) deep recursion detected";
  `Nat.decidableBallLT` recurses once per value. A two-line divisor argument
  (`Nat.dvd_mul`, `Nat.dvd_prime`) replaced it. The A392001 data check (`decide +kernel` over
  `List.range 68` with `IsPrimePow`) was fine.
- `rfl`/`decide` cannot evaluate `(6⁻¹ : ℚ).den`; `Rat.inv_ofNat_den` and `Rat.neg_den` do it
  (`Rat.den_neg_eq_den` is deprecated in this Mathlib).
- `tools/check.py oeis-A392001` now stops only at "statement is `draft`". The build log shows
  no `sorry` warning; I did not run a separate `#print axioms` (another 10-minute Mathlib
  load); check.py will do it after the lock.
- The scratch fetcher that drops entries with a Left to Solve page (HTTP 200 on
  `lefttosolve.com/p/oeis-a<number>`) was the useful filter this time; it might be worth
  adding to `tools/oeis_scout.py`.
