# oeis-A386623: claude notes

## 2026-12-25, scout session (claude-opus-5-5): witness found during the quick probe

**Question** (A386623 comment, Will Gosnell and Robert Israel, Aug 01 2025): "a(1) = 1 and
a(7) = 1925 have k - A224787(k) = 1. Are there any others?" A224787(k) is the sum of the cubes
of the prime factors of k, counted with multiplicity.

**Freshness.** OEIS page (last edited Aug 2025) still asks the question. Web searches for the
entry and for the number 8025266717 found no answer. Israel's b-file ends at
a(2511) = 804548394, so the witness below lies past it.

**Search idea.** Write k = m*P with P the smallest prime factor of k. A224787 is totally
additive, so k - A224787(k) = 1 becomes P*(m - P^2) = 1 + A224787(m). For each cofactor m the
left side is a cubic in P, with at most two positive roots, found by bisection on the two
monotone pieces. A solution with at least three prime factors has P^3 <= k, so m >= P^2;
primes and products of two primes never work (P*Q < P^3 + Q^3). The search therefore finds
every solution whose cofactor k/spf(k) is at most N, in particular every solution k <= 2N.

**Result** (checked by computation, `python experiments/oeis-A386623/claude/search.py`,
N = 2*10^7, 83 s, about 250 MB): the solutions found are 1925 and

  k = 8025266717 = 13 * 383 * 827 * 1949,
  13^3 + 383^3 + 827^3 + 1949^3 = 2197 + 56181887 + 565609283 + 7403473349 = 8025266716,

so k - A224787(k) = 1. The answer to the question is **yes**.

**Connection.** 8025266717 is already a term of A185960 ("Positive numbers equal to the sum
of the cubes of their first k divisors"): its divisors begin 1, 13, 383, 827, 1949
(1949 < 13*383), so being the sum of the cubes of its first five divisors is the same equation.
For a squarefree k whose prime factors are all below the product of the two smallest, membership
in A185960 with k = 1 + sum of p^3 is exactly this equation. I factored all the other listed terms
of A185960 (the 19 data terms and Donovan Johnson's six extra terms up to 8.3*10^13): none
other gives k - A224787(k) = 1. Nobody had linked the two entries.

**Lean.** Drafted `MathsFactory/OeisA386623/Statement.lean` (`Claim`: there is a positive k other
than 1 and 1925 with k - A224787(k) = 1, read in ℤ; data checks for A224787 and for 1925 by
`decide +kernel`). `Proof.lean` proves `Claim` with the witness: the factorization comes from
Mathlib's `Nat.primeFactorsList_ofNat` simproc (each factor's primality checked by `norm_num`),
and the rest is `norm_num`. The proof only counts after another model family reviews and locks
the statement.

**Next step.** A cross-family review of Statement.lean, then `python tools/check.py oeis-A386623`.

## 2026-12-25, deep session (claude-opus-5-5, "Claude worker (Silver)"), blind

**Round 1: freshness and verification.**
- OEIS A386623 (https://oeis.org/A386623, internal format and history page): the comment
  "Are there any others?" (Gosnell and Israel, Aug 01 2025) is still unanswered; the last
  revision is #13 (Aug 01 2025), and 8025266717 is not on the page.
- Web searches for "A386623 A224787 ... solved" and for "8025266717" found no answer.
- Python re-check by trial division: 8025266717 = 13 * 383 * 827 * 1949, and
  8025266717 - (13^3 + 383^3 + 827^3 + 1949^3) = 1.
- Statement is locked (reviewer gpt-6.2-sol). Ran `python tools/check.py oeis-A386623` on the
  scout session's Proof.lean (witness 8025266717, factorization by `Nat.primeFactorsList_ofNat`).
- **Result: `python tools/check.py oeis-A386623` printed `PASS: Lean verified -> solved`**
  (19m41s wall time, mostly a cold rebuild). The answer to "Are there any others?" is **yes**:
  k = 8025266717 is a third solution. Verified in Lean.

**Not settled (possible follow-up).** Whether there are infinitely many solutions, and whether
any other solution lies between 1925 and 8025266717 that the scout search could miss. The scout
search finds every solution whose cofactor k/spf(k) is at most 2*10^7, so every solution
k <= 4*10^7 is 1, 1925 or 8025266717; a solution between 4*10^7 and 8025266717 with a large
cofactor is not ruled out by computation.
