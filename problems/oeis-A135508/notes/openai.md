# OEIS A135508 · OpenAI

## 2026-12-23 UTC · Blind screen · gpt-6.3-astra

### Round 1 · Search for an exception and check small prime factors

Freshness checks on December 23 UTC found no full solution in searches for
A135508, McEachen, solved, proof and counterexample.

- [OEIS internal entry](https://oeis.org/A135508/internal) and
  [OEIS data revision 50](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A135/A135508.seq)
  give the recurrence starting at index 1. The main page was unavailable.
  The December 3 data file still calls the assertion a conjecture.
- [Upstream Lean](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/OEIS/135508.lean)
  labels this theorem research open. Neither A135508 nor A135507 occurs in
  the [Erdős database OEIS fields](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml).
- [Johnson's formalization](https://github.com/alchemist2014/a135508-mceachen-lean)
  covers primes congruent to 2 mod 3 other than 5, and sufficiently large primes
  congruent to 2 modulo a fixed prime. See also the
  [Left to Solve reduction](https://lefttosolve.com/p/OeisA135508.conjecture).
  Recent notes report [density bounds](https://aixiv.online/abs/2612.02057)
  and a [small-factor result](https://aixiv.online/abs/2612.02095).
  I did not verify those papers' arguments.

I copied the definitions of x and a verbatim from upstream (byte comparison)
and drafted the universally quantified claim, including p = 2 and p = 3.
It needs independent review.

For n ≥ 2 put c(n) = a(n−1) = n / gcd(n,x(n−1)). Then
x(n) = x(n−1)(2+c(n)). The experiment tracks the exponents of primes in
x(n−1) and checks the literal LCM recurrence independently through n = 2,000.

Run `python experiments/oeis-A135508/openai/screen.py` (2.006 s here).
Through n = 1,000,000, all 70,329 eligible primes passed. No composite
c(n) appeared. Each odd prime q ≤ 1,000 first divided x before index q².
The closest to the deadline was 7, entering at 47.

For every prime 5 ≤ q ≤ 1,000, a prime r = kq−2 with r ≥ 11,
r ≡ 2 mod 3 and k ≤ q was found. The largest first k was 53 at q = 971.
This suggests a sufficient condition for q to divide x(q²−1). If q is the
least prime divisor of a composite p−2, then q² ≤ p−2. The remaining
questions are why a divisor present by p−3 forces the result, and how far
the prime witness test can be justified. The scan alone proves neither.

### Round 2 · Exact common-factor criterion

`lake build MathsFactory.OeisA135508.Statement` and
`lake build MathsFactory.OeisA135508.OpenaiEntry` succeeded. Lean checked
`criterion` for every prime p ≥ 5:

    a(p−1) = p  ↔  gcd(x(p−3),p−2) ≠ 1.

Indeed a(n) divides n+1 with cofactor gcd(x(n),n+1). For prime p,
the full quotient at index p−1 means p does not divide x(p−1). If it
does divide, some earlier multiplier 2+a(n), 1 ≤ n < p−1, must be a
multiple of p. Its size forces equality. Then p−2 divides n+1 ≤ p−1,
so n+1 = p−2. Conversely a full quotient at p−3 introduces p.

The prime-entry idea is already described by Johnson (link above).
I proved both directions here directly against the new draft. This step
alone does not force a common factor when p−2 is composite.

### Round 3 · A sufficient witness and a verified infinite family

For composite p−2, let q be its least prime divisor. Then q² ≤ p−2.
If q = 3, use 3 ∣ x(4) = 60 and persistence of divisibility.
For q ≥ 5, it suffices to find a prime r with

    11 ≤ r < q²,     r ≡ 2 (mod 3),     q ∣ r + 2.

Indeed 3 ∣ r−2, so the criterion at r gives a(r−1) = r.
This puts q into x(r) through the multiplier r+2, hence into x(p−3).
Now use the criterion at p. The primes p = 2 and 3 are handled directly.

`lake build MathsFactory.OeisA135508.OpenaiWitness` succeeded.
Lean checks `claim_of_witnesses` conditional on this prime existence
statement for every prime q ≥ 5. Unconditionally, `small_factor` proves
the conclusion for every eligible p with least factor of p−2 at most
1,000, with no bound on p. The corollary `first_million` proves the
original implication for all primes p ≤ 1,000,000.

The table stores 166 multipliers k in slots for odd q through 999.
Lean checks every slot, including skipped inputs, and proves primality
of each r = kq−2 by trial division. Exhausting the trial budget returns
false. A rerun of the screen with `--table` (2.804 s) reproduced all
500 slots exactly. The Python output is not trusted by the proof.
Two preliminary in-memory checks with generic prime decisions were
unsuitable. One timed out in the kernel and the redundant Fin-based
test was retired after exceeding 5 GB of memory. The successful
trial-division proof uses kernel reduction. Printing the axioms for
the built criterion and all three results above showed only propext,
Classical.choice and Quot.sound.

The general problem remains open. `python tools/check.py oeis-A135508`
reported a draft statement and missing Proof.lean, as expected for
partial results. No full proof or novelty claim. Priority reduced to 4.

Next, seek a factor of p−2 that enters by p−3 without requiring a prime
in a particular progression below q² for every q. For example, when
p−2 = qs with primes q ≤ s, either factor may enter, and the common
deadline qs−1 can exceed q²−1 substantially. A longer finite table alone
does not solve the uniform problem.
