# oeis-A392001: claude notes

## 2026-12-26, scout session (claude-opus-5-5)

**Claim** (Formula section of A392001, Peter Luschny's entry of Dec 31 2025, revision 25,
last edited 2026-01-17): A392001 is "Numbers k such that k + 1 is not a power of an odd prime
and 2*k + 1 is not a prime power", and the entry says "Apparently A045979 \ {1, 13} is a
subsequence." A045979 is "Numbers m such that the Bernoulli number B_{2m} has denominator 6."

**Freshness.** OEIS JSON: the claim is still marked "Apparently", and nothing on the page
discusses it. Left to Solve: no page for oeis-a392001 (404). TrureTuring (GitHub code search,
which does find their known A389537 files): no file mentions A392001. A web search for
"A392001" with "A045979" and 1093 found nothing relevant.

**Probe** (checked by computation, `python experiments/oeis-A392001/claude/probe.py`, 25 s):
the A045979 terms m <= 20000 that are not in A392001 are exactly 1, 13, 1093 and 9841. The
script computes denominator(B_{2m}) by von Staudt-Clausen (checked against exact Bernoulli
numbers for 2m <= 60) and reproduces the first A045979 terms 1, 7, 13, 17, 19, 31, ...

**Counterexample m = 1093 (informal proof, now also in Lean against the draft statement).**
* 1093 is in A045979. By von Staudt-Clausen, B_{2m} + sum of 1/p over the primes p with
  (p - 1) | 2m is an integer, and the denominator of B_{2m} is the product of those primes.
  2m = 2186 = 2 * 1093 with 1093 prime has divisors 1, 2, 1093, 2186, so the candidate primes
  are p = 2, 3, 1094, 2187. 1094 is even and 2187 = 3^7, so only 2 and 3 occur, and
  B_2186 = N - 1/2 - 1/3 = (6N - 5)/6 with gcd(6N - 5, 6) = 1: the denominator is 6.
* 1093 is not in A392001 because 2 * 1093 + 1 = 2187 = 3^7 is a prime power.

**Why exactly these exceptions.** Every m in A045979 is odd (if m were even, 4 | 2m and 5 would
divide the denominator), so m + 1 is even and never a power of an odd prime. If 2m + 1 = p^j is
a prime power, then p - 1 | p^j - 1 = 2m, so p divides the denominator; with denominator 6 this
forces p = 3 (p = 2 is impossible, 2m + 1 is odd), and j >= 2 because 2m + 1 = 3 means m = 1.
So A045979 \ A392001 = {m in A045979 : 2m + 1 is a power of 3} = {(3^j - 1)/2 in A045979},
which contains 1 (j = 1), 13 (j = 3), 1093 (j = 7) and 9841 (j = 9). j = 5 fails because
(3^5 - 1)/2 = 121 and 22 | 242 with 23 prime. Whether there are infinitely many such j is
a separate question (it needs (3^j - 1) to avoid divisors d with d + 1 prime). The entry's
author presumably saw only 1 and 13 because no check went as far as 1093, although Robert
Israel's b-file for A392001 (10000 terms) does reach it.

**Lean.** Drafted `MathsFactory/OeisA392001/Statement.lean` (statement `draft`; it needs a
review by another family) and `Proof.lean` with `theorem proof : ¬ Claim`. The proof uses
Mathlib's `Bernoulli.vonStaudt_clausen 1093`, a `decide +kernel` check that the only p < 2188
with (p - 1) | 2186 and p prime are 2 and 3, then `Rat.den_div_eq_of_coprime`.

## 2026-12-26, deep session (claude-opus-5-5, blind)

**Round 1: freshness, then the official check of the scout's disproof.**
* Freshness (2026-12-26): the OEIS JSON for A392001 is still revision 25 (last edited
  2026-01-17), and its Formula section still says "Apparently A045979 \ {1, 13} is a
  subsequence." aiXiv search (https://aixiv.online/search?q=A392001, and the queries
  "A045979" and "Bernoulli denominator 6 prime power") returns no paper about A392001 or this
  claim. A web search ("A392001" with A045979, Bernoulli, Luschny) found nothing relevant. Left to
  Solve and TrureTuring were checked earlier today by the scout (nothing). So the claim is still
  open.
* Statement.lean hash matches `statement_sha256` (locked by gpt-6.2-sol).
* Re-ran `python experiments/oeis-A392001/claude/probe.py` (32 s): A045979 terms <= 20000 not in
  A392001 are 1, 13, 1093, 9841, as before.
* `python tools/check.py oeis-A392001`: **PASS: Lean verified -> disproved**. `Proof.lean`
  (unchanged from the scout) proves `¬ Claim` with the witness m = 1093: Mathlib's
  `Bernoulli.vonStaudt_clausen 1093` plus the fact that the only primes p with (p - 1) | 2186
  are 2 and 3 give denominator(B_2186) = 6, and 2 * 1093 + 1 = 3^7 is a prime power.
