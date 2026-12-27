# erdos-699: claude notes

Session 2026-12-25, claude-opus-5-5, screen (blind). Files read: problem.md and upstream.lean only
(plus the public web pages listed below). No other family's files were opened.

## Freshness check (2026-12-25)

- https://www.erdosproblems.com/699 (fetched with curl; the site 403s some fetchers) was last edited
  20 Dec 2026. It has no solved/disproved label. "Recent developments" says a paper claims a proof when
  `j ≤ 3i/2` or `n = 2j`. The site accepted Liam Price's GPT-5.6 Sol Pro proof claim for those cases.
  The data file https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml
  still says `falsifiable` (last update 2025-08-31).
- Forum https://www.erdosproblems.com/forum/discuss/699 (comments suspended):
  - Cong (6 Jan 2026): exhaustive Rust search, no counterexample to the official statement for
    n ≤ 10^7; also n = 2^k (k ≤ 27), n = 3^m + 1 (m ≤ 17). Code: https://github.com/conglu1997/erdos_699_rust
  - Bloom (19 Jul 2026): from C(n,i)C(n-i,j-i) = C(n,j)C(j,i), if V_i(n) (the part of C(n,i) on
    primes ≥ i) is coprime to C(n,j) then V_i(n) | C(j,i).
  - Del Pin (24 Jul 2026): every counterexample has C(2j,i) < C(j,i)^2 (via the EEES78 bound
    V_i(n)^2 > C(n,i), which has 12 exceptions), so for each i the possible bad j form an interval.
  - MaxDKaos (25 Jul 2026): counterexamples need n ≤ j^{i/(i-π(i-1))} and a prime-free window
    (n-i, n]. This settles j ≤ C·i·log²i.
- Proof claims https://www.erdosproblems.com/forum/thread/699/proof-claims:
  - Price (GPT-5.6 Sol Pro), accepted: true when j ≤ 3i/2 or n = 2j.
  - Van Doorn and Rocca (GPT-5.6 Sol Pro), 25 Jul 2026, not accepted: counterexamples only with
    i = 3, or in a finite ineffective set with 4 ≤ i ≤ 1475.
- OEIS https://oeis.org/A399402 (Paul J. Lee, Nov 2026) covers the stronger "p > i" version. Its only
  failures below 10^12 come from an exhaustive search, and every one has p = i dividing both, so none
  is a counterexample to #699.
- Upstream formal-conjectures `erdos_699` is still `research open`, with
  `erdos_699.variants.of_sq_lt` (n > j²) solved by Lee (Palomar registry).
- A web search ("Erdős problem 699 ... solved proof counterexample") found no claim of a full solution.
- **Conclusion: still open, but heavily attacked (several frontier-model campaigns, search to 10^12).**

## Statement

Drafted `MathsFactory/Erdos699/Statement.lean` from upstream `erdos_699`, with the binders
verbatim as a `def Claim : Prop`. The sanity example checks gcd(C(28,5), C(28,14)) = 2^3·3^3·5 from
the source. `j ≤ n / 2` is floor division, which is equivalent to the real inequality for natural j.
It builds (`check.py --statement-only` PASS).

## Round 1: freshness and statement

Done (above). Computation can't add anything: the stronger statement has already been searched
exhaustively to 10^12, and the official one has been searched exhaustively to 10^7 in Rust. A
pure-Python search would not get near either.

**Note:** a counterexample to #699 (no prime ≥ i in the gcd) also fails the stronger "p > i"
property, so it would be a term of A399402. Lee's exhaustive search there therefore also verifies
#699 itself for every n < 10^12 (if that search is correct). Computation is effectively exhausted.

## Round 2: Lean partial results (verified in Lean)

`MathsFactory/Erdos699/ClaudeSmall.lean` builds with only the standard axioms
(propext, Classical.choice, Quot.sound):

- `exists_prime_dvd_gcd`: for 1 ≤ i < j ≤ n/2, some prime divides gcd(C(n,i), C(n,j)).
  This is the Erdős–Szekeres argument: C(n,j)·C(j,i) = C(n,i)·C(n-i,j-i) (`Nat.choose_mul`), so
  coprimality would force C(n,i) | C(j,i), but 0 < C(j,i) < C(n,i).
- `claim_of_le_two` / `claim_small_i`: the full claim holds for every triple with i ≤ 2.
- `claim_of_prime_window`: if a prime p lies in (n-i, n], then p ≥ i and p divides both
  binomials (`Nat.Prime.dvd_choose`). So any counterexample needs n-i+1, …, n all composite.

These are known, elementary facts (ErSz78 and the forum), formalized here as reusable lemmas. They
do not settle anything new.

## Round 2 assessment

The remaining open cases need either the EEES78 bound (V_i(n)^2 > C(n,i)), explicit prime-gap
estimates, or the S-unit / discriminant machinery in the unaccepted Van Doorn–Rocca claim. The case
i = 3 is the one even that claim leaves open. For i = 3, Lucas's theorem turns a counterexample into
digit-domination conditions: j ≼_p n in base p for every prime p ≥ 5 with n mod p ∈ {0,1,2}, plus a
base-3 condition. The family n = 3^m + 1, j = n/2 comes close: there only p = 3 works. I saw no short
argument. This is far from a "small fast result".

Re-scored: obscurity 0 (many AI-lab model campaigns), small 0 (needs deep tools), speed 1,
penalty 1 (searched to 10^12). Status **too-hard**.

## Ideas for a later (informed) session

- Formalize the accepted `n = 2j` case or the `j ≤ 3i/2` case (needs the EEES78 bound in Lean, which
  is heavy).
- Formalize MaxDKaos's Kummer bound U_i(n) ≤ n^{π(i-1)}. Mathlib has `Nat.factorization_choose_le_log` and `Nat.pow_factorization_choose_le`
  (p^{v_p C(n,k)} ≤ n), so this may be moderate work. Combined with the ErSz gcd bound, it reproves
  Lee's n ≤ j² variant.
