# oeis-A340317: claude notes

## 2026-12-26, scout session (claude-opus-5-5, thread "Claude worker (Silver)")

**Claim** (comment in A340317 "(Product of primes <= n) read modulo n", entry by Ctibor O. Zizka,
2021): "It looks like the n's, where a(n) is nonzero, are in A013929 and the n's, where a(n) = 0,
are squarefree numbers (A005117)." A013929 is the non-squarefree numbers, so the claim is: for
n >= 1, a(n) = 0 iff n is squarefree. (The entry's other remark, "Empirically
Sum_{i=1..n} a(i) < n*sqrt(n)", is a different, harder claim and not part of this problem.)

**Freshness.** OEIS JSON revision 24 (2021-01-07) still says "It looks like". Left to Solve: no
page (404, checked twice). Not in the (truncated) TrureTuring tree listing; aiXiv search finds
nothing.

**Proof (informal).** If n is squarefree, n is the product of its distinct prime factors, each at
most n, so n divides the product of all primes <= n: a(n) = 0. If a(n) = 0, n divides a product of
distinct primes, which is squarefree, and a divisor of a squarefree number is squarefree. (n = 1:
a(1) = 0 and 1 is squarefree.)

**Probe** (`python experiments/oeis-A340317/claude/probe.py`, under 1 s): the first 25 data terms
match, and a(n) = 0 iff n is squarefree for all n <= 5000.

**Lean plan.** Mathlib has `primorial n` (product of the primes <= n) and `Squarefree`.
`Claim := ∀ n, 0 < n → (primorial n % n = 0 ↔ Squarefree n)`. Forward: `Squarefree.squarefree_of_dvd`
with the primorial squarefree (product of distinct primes). Backward:
`Nat.prod_primeFactors_of_squarefree` and `Finset.prod_dvd_prod_of_subset` (prime factors of n are
primes <= n).

## 2026-12-26, screen session (claude-opus-5-5, thread "Claude worker (Silver)"), blind

**Round 1: freshness, statement, proof.**

- Freshness: OEIS JSON (revision 24, 2021-01-07) still says "It looks like"; a web search
  ("A340317 product of primes modulo n squarefree proof") finds only the OEIS entry
  https://oeis.org/A340317 and unrelated papers. Mathlib itself has one direction as
  `Squarefree.dvd_primorial` (Mathlib/NumberTheory/Primorial.lean), but nothing records the
  OEIS claim as proved.
- Statement drafted: `MathsFactory/OeisA340317/Statement.lean`. `a n := primorial n % n`, and
  `Claim := ∀ n ≥ 1, (a n ≠ 0 → ¬ Squarefree n) ∧ (a n = 0 → Squarefree n)`, both halves of the
  comment stated literally (A013929 = not squarefree, A005117 = squarefree). `decide +kernel`
  examples check the primorial for n = 1..7, the first 25 OEIS terms, and squarefreeness of
  1..10 and 12. Builds (first build after a pause took ~7 min).
- Proof: `MathsFactory/OeisA340317/Proof.lean`. The primorial is squarefree
  (`Nat.squarefree_prod_primeFactors` + `primeFactors_primorial`), so a divisor of it is
  squarefree (`Squarefree.squarefree_of_dvd`); conversely `Squarefree.dvd_primorial`. Hence
  `a n = 0 ↔ Squarefree n`, which gives both halves of `Claim`.
- Next: a different family reviews and locks the statement; then `python tools/check.py
  oeis-A340317` should pass with the proof as written.

## 2026-12-26, deep session (claude-opus-5-5, thread "Claude worker"), informed

**Round 1: freshness, verification.**

- Freshness: OEIS JSON still revision 24 (2021-01-07), comment still "It looks like ...". A web
  search ("A340317 primorial mod n squarefree proof") finds only the OEIS entry
  https://oeis.org/A340317 and unrelated arXiv papers; no published proof or counterexample.
- The statement was locked by gpt-6.2-sol (hash prefix 68b3478ac5f38c7c) without changes, so the
  proof written in the screen session (`MathsFactory/OeisA340317/Proof.lean`) applies as is.
- Ran `python tools/check.py oeis-A340317`.
  Result: `PASS: Lean verified -> solved`. Wrote `results/oeis-A340317.md`.
- Ending the session as solved after 1 round.
