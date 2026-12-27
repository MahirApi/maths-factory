# oeis-A063880: notes of the claude family

Claim (draft, written by claude-opus-5-5): every n with σ(n) = 2·usigma(n) satisfies n ≡ 108 (mod 216).

## Round 1 (2026-12-23, claude-opus-5-5, screen, blind)

### Freshness check

- OEIS A063880 (https://oeis.org/A063880, revision #39, Aug 31 2024): still a conjecture.
  "Numbers so far are all == 108 (mod 216). - Ralf Stephan, Jul 07 2003 [Confirmed up to 10^7 by
  Robert G. Wilson v]." Amiram Eldar (Aug 31 2024): primitive terms are powerful, every other term
  is m·s (m primitive, s squarefree coprime to m), and "The only primitive term below 10^18 is 108."
- Web searches ("sigma(n) = 2*usigma(n) A063880 conjecture 108 mod 216 proof", and one on
  unitary / nonunitary divisors with equal sum): no proof and no counterexample found. The
  formal-conjectures page lists `mod_216_of_a` as research open.

### Statement

`MathsFactory/OeisA063880/Statement.lean` adapted from upstream `mod_216_of_a`: definitions
`unitaryDivisors`, `usigma`, `A` copied verbatim; `Claim : ∀ n, A n → n % 216 = 108`.
Builds. Set `statement: draft`, `statement_author: claude-opus-5-5`.

### Reformulation (informal, checked by computation below)

Let r(n) = σ(n)/usigma(n). Both σ and usigma are multiplicative, so r is multiplicative, with
r(p) = 1 and for e ≥ 2

    r(p^e) = σ(p^e)/(1 + p^e),   r(p^e) − 1 = p(p^{e−1} − 1)/((p − 1)(p^e + 1)),

so 1/(p+1) < p/(p²+1) ≤ r(p^e) − 1 < 1/(p − 1), increasing in e.
Write n = m·s with m the powerful part (all exponents ≥ 2) and s squarefree, gcd(m, s) = 1.
Then n ∈ A ⇔ r(m) = 2. And n ≡ 108 (mod 216) ⇔ v2(n) = 2 and v3(n) ≥ 3 ⇔ v2(m) = 2 and v3(m) ≥ 3.
So **a counterexample is exactly a powerful m with r(m) = 2 and not (v2(m) = 2 and v3(m) ≥ 3)**,
and the conjecture is equivalent to "108 = 2²·3³ is the only powerful m with r(m) = 2 that ...",
i.e. it follows from "108 is the only primitive term" (also open upstream).

### Solving for the largest prime power exactly

If all prime powers of m except the largest one P^E are fixed, the remaining ratio t = a/b (lowest
terms, t > 1, d = a − b) must equal r(P^E). From the bounds above, 1/(P+1) < d/b < 1/(P−1), so
P ∈ {⌊b/d⌋, ⌊b/d⌋ + 1}, and b(P^{E+1} − 1) = a(P − 1)(P^E + 1) rearranges to

    P^E = (a(P − 1) + b) / (bP − a(P − 1)).

So the largest prime power costs O(1) to find, with no bound on its size. (Also: reducing the
equation mod P gives P | a − b, consistent with this.)

### Computer search (experiments/oeis-A063880/claude/)

`powerful_search.py X`: depth-first search over m' = m / P^E (all prime powers except the
largest) with m' ≤ X, pruning by r(p^e) < p/(p−1), and the exact solve above for P^E.
Complete for every powerful m whose part without its largest prime power is ≤ X, in particular
for all powerful m ≤ X.

`validate.py` (9 s): (1) direct σ/usigma check for n ≤ 30000 (85 terms, all 108·squarefree
coprime to 6); (2) brute force over all powerful m ≤ 10^12: r(m) = 2 only for m = 108;
(3) the last-prime solver recovers random (P, E) in 3000 trials and two big cases;
(4) the DFS with target r(m0) re-finds random m0 (40 trials). All pass.

Results so far:
- X = 10^12: 13 042 nodes, 0.2 s, only m = 2²·3³.
- X = 10^18: 1 478 383 nodes, 15 s, only m = 2²·3³ (agrees with Eldar's 10^18 bound, and
  extends it to m = m'·P^E with m' ≤ 10^18 and P^E unbounded).

### A 2-adic necessary condition (informal argument)

For odd p and e ≥ 2 let D(p^e) = v2(σ(p^e)) − v2(1 + p^e). By lifting the exponent:
e even: σ(p^e) is odd and 1 + p^e ≡ 2 (mod 4), so D = −1; e odd: v2(σ(p^e)) = v2(p+1) + v2(e+1) − 1
and v2(1 + p^e) = v2(p + 1), so D = v2(e+1) − 1. For p = 2 both are odd (D = 0).
Taking v2 of σ(m) = 2·usigma(m):  Σ_{odd p^e ∥ m} D(p^e) = 1.
Hence **every term has an odd prime p with p^e ∥ n, e ≥ 3 and e ≡ 3 (mod 4)** (for 108: 3³).
The same computation at 3 gives Σ_{p≡1 (3)} v3(e+1) + Σ_{p≡2 (3), e odd} (v3(e+1) − v3(e)) = 0
(sum over prime powers p^e ∥ m with e ≥ 2). These local conditions do not seem to force v2 = 2.

### Assessment after round 1

The claim is a non-existence statement for solutions of ∏ σ(p^e) = 2 ∏ (1 + p^e) over powerful m,
of the same flavour as multiperfect / odd-perfect questions. No elementary route to a proof is
visible; the realistic outputs are a larger counterexample search and small proved lemmas.

## Round 2 (2026-12-23): complete searches and the cases with few primes

### Search, now complete for each bound

`powerful_search.py` rewritten: integer arithmetic (2.3x faster, identical node counts) and
primes generated on demand by a segmented sieve, so no branch is ever cut off. (The first 10^21
run with a fixed 10^7 sieve had 2 branches that needed larger middle primes; the new version has
no such gaps.) `validate.py` now tests the real `search()` function; all checks pass, and the
segmented prime list matches a plain sieve up to 5·10^6.

- X = 10^18: 1 478 383 nodes, 6.4 s, only m = 2²·3³.
- X = 10^21: 17 618 152 nodes, 100 s, only m = 2²·3³.
  Meaning: **no powerful m with r(m) = 2 other than 108 among all m = m'·P^E (P^E the largest
  prime power, any size) with m' ≤ 10^21**; this includes every powerful m ≤ 10^21, so every
  term n of A063880 whose powerful part is ≤ 10^21 is ≡ 108 (mod 216).
  (Checked by computation; not a proof.)

### Few distinct primes in the powerful part (informal proofs, every step re-checked in exact
arithmetic by `small_cases.py`)

Notation: m powerful with r(m) = 2; ω = number of distinct primes of m.

1. ω = 1 is impossible: r(p^e) < p/(p−1) ≤ 2.
2. **ω = 2 forces m = 108.** If m = p^a q^b, p < q: for p ≥ 3 the product is < (3/2)(5/4) < 2,
   so p = 2. The equation (2^{a+1} − 1)σ(q^b) = 2(2^a + 1)(1 + q^b) mod q gives −1 ≡ 2, so q = 3.
   With A = 2^{a+1}, B = 3^b it becomes (A − 1)(3B − 1) = 2(A + 2)(B + 1), i.e.
   (A − 7)(B − 3) = 24 with A ≥ 8, B ≥ 9, whose only solution is A = 8, B = 27: m = 2²·3³.
3. **ω = 3 with m odd is impossible.** For odd primes p < q < s the product of the bounds
   p/(p−1) exceeds 2 only for (3, 5, 7), (3, 5, 11), (3, 5, 13). Since r(p^e) increases with e:
   - s = 7: need r(3^a) r(5^b) ∈ (12/7, 2/r(7²)]; a = 2 is too small even with b → ∞,
     (a, b) = (3, 2) is too small, and (3, 3), (4, 2) are already too big. No case left.
   - s = 11: only (a, b) = (4, 3) lands in range; then r(11^c) would have to be 1722/1573,
     which lies strictly between r(11²) and r(11³).
   - s = 13: b = 3 and a ≥ 5 are forced. a = 5 needs r(13^c) strictly between r(13³) and
     r(13⁴); for a ≥ 6 the needed value decreases to 2/((3/2)·r(5³)) = 91/84.5 ≈ 1.07692,
     and stays strictly between r(13²) ≈ 1.07647 and r(13³) ≈ 1.08280.
   So **a counterexample needs ω ≥ 3, and ω ≥ 4 if it is odd.**
4. ω = 3 with m even and q = 3 (m = 2^a 3^b s^c): r(3^b) ≥ 13/10 forces 3/(2^{a+1} − 1) > 3/10,
   so a = 2; then b = 2 needs r(s^c) = 100/91, strictly between r(11²) and r(11³); b = 3 leaves
   nothing for s; b ≥ 4 overshoots. So **an even counterexample with ω = 3 is 2^a q^b s^c with
   5 ≤ q < s.** Here the size argument gives q ∈ ((T−1)/3 − 1, 2(T−1)/3 + 1] with T = 2^{a+1},
   so q and s grow with a: size bounds alone cannot finish this family.
   (The X-bounded search covers it only while 2^a q^b ≤ X.)

Why the general case resists: for ω ≥ 4 there are families where exponents go to infinity
while the remaining ratio converges inside the allowed range (e.g. 3²·5^b·7^c·19^d: as b, c → ∞
the ratio left for the fourth prime tends to 2/(1.3·(5/4)·(7/6)) ≈ 1.0549, inside
[r(19²), 19/18)). Excluding such families needs modular (exponential Diophantine) arguments,
one family at a time.

## Round 3 (2026-12-23/24): 10^24 search, and the even three-prime family made complete in a

### X = 10^24

`powerful_search.py 24`: 207 126 941 nodes, 2007 s, only m = 2²·3³. So (by computation):
**no powerful m with r(m) = 2 other than 108 among all m = m'·P^E with m' ≤ 10^24**
(P^E the largest prime power, any size); in particular every term of A063880 whose powerful
part is ≤ 10^24 is ≡ 108 (mod 216). This extends Eldar's 10^18.

### The family m = 2^a q^b s^c (3 ≤ q < s), complete for each a

`three_primes_even.py A`. For fixed a, t = 2/r(2^a) = 1 + 3/(2^{a+1} − 1); q is bounded by
q/(q−1)·(q+2)/(q+1) > t; s^c is solved exactly. The exponent b is also handled completely:
N(b) = t/r(q^b) decreases strictly to L = t(q−1)/q.
- L < 1: the b-loop stops by itself.
- L = 1 would need q = 2(2^a + 1)/3, which is even, so it never happens.
- L > 1: any solution with b > B has r(s^c) ∈ (L, N(B)]. Only s in a short explicit range can
  give such values. If some such s has L < s/(s−1) ≤ N(B), raise B. Otherwise finitely many c
  remain, and each fixes q^b exactly via the same formula as the last-prime solver.

Positive controls: 300/300 planted (q^b, s^c) re-found by the capped loop; 200/200 by the
complete solver `solve_tq`, 107 of them only through the tail (b > 12).

Results: a ≤ 24 complete (2 966 406 (a, q) pairs, 1 410 964 tails, 254 s): **no solution**.
a ≤ 28 complete (40 039 230 (a, q) pairs, 19 205 424 tails, 3568 s): **no solution**.
Meaning: m = 2^a q^b s^c with r(m) = 2 and a ≤ 28 does not exist, for all primes q < s and all
exponents b, c ≥ 2 (complete computation, exact arithmetic).

### Where this leaves the conjecture (mix of informal proof and complete computation)

A counterexample m (powerful, r(m) = 2, not (v2 = 2 and v3 ≥ 3)) must have
- at least 4 distinct primes, **or**
- exactly 3 primes and the form 2^a q^b s^c with 5 ≤ q < s and a ≥ 29;
- and in every case its part without the largest prime power exceeds 10^24.
It also needs an odd prime with exponent ≡ 3 (mod 4).

### Status decision

`too-hard`. The full claim is a non-existence statement. Its four-prime case contains infinite
families that size bounds can't exclude, so each needs its own exponential-Diophantine argument.
No counterexample turned up in searches far beyond the published bound. Lean was not attempted
beyond the statement: formalising even the two-prime case needs usigma multiplicativity and
usigma(p^e) = 1 + p^e first (upstream has only the prime case `usigma_mul_prime`).
