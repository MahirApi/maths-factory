# oeis-A347095: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A347095 (Antti Karttunen, Aug 18 2021), 1 reference, keywords
`nonn`, offset 1. Name: "Sum of Pillai's arithmetical function (A018804) and its Dirichlet
inverse." Data: 2, 0, 0, 9, 0, 30, 0, 21, 25, 54, 0, 35, 0, 78, 90, 49, 0, ... Formulas:
"a(n) = A018804(n) + A101035(n)." and "For all n >= 1, a(A030059(n)) = 0,
a(A030229(n)) = 2*A018804(A030229(n))." PARI: `A018804(n) = sumdiv(n, d, n*eulerphi(d)/d)`,
and the Dirichlet inverse by `DirInverseCorrect` (u[1] = 1/v[1], u[n] = -u[1] * sum over
d | n, d < n, of v[n/d] u[d]). Comments:

> "No negative terms in range 1 .. 2^20."
>
> "Apparently, A030059 gives the positions of all zeros."

A018804 (Pillai's function): "Pillai's arithmetical function: Sum_{k=1..n} gcd(k, n)."
A030059: "Numbers that are the product of an odd number of distinct primes." (= mu(n) = -1.)

The claim to settle: for n >= 1, P(n) + g(n) = 0 iff n is a product of an odd number of
distinct primes, where P = A018804 and g = A101035 is its Dirichlet inverse.

**Freshness (2026-12-26, before the probe).** OEIS JSON revision 11 (2021-08-30): both comments
stand, no proof. Left to Solve `statements/` and `proofs/` `oeis-a347095.lean`: 404, not in the
full `statements/` tree. Not in agentic-conjectures, Epoch's LeanOpenProblems OEIS list or the
truncated TrureTuring tree. aiXiv: 5 echoes (no hit). Web searches found only the sibling
entries below, none with a proof.

**Siblings with the same remark** (Karttunen, Aug 2021; none in the exclusion lists): A347091
(A332844 = zeta(s)zeta(s-1)zeta(2s)), A347093 (A322577 = psi * phi), A347239 (A347236), and
A347229 (not multiplicative; its page explains why the zeros at A030059 still occur). The
argument below applies to each multiplicative one once the prime-power values are checked
(for A347091: the inverse has Euler factor (1-x)(1-px)(1-x^2), so g(p) = -(p+1) = -f(p) and
|g(p^e)| in {p-1, p+1, p, 0} < f(p^e) for e >= 2).

**Probe.** [probe.py](../../../experiments/oeis-A347095/claude/probe.py), a few seconds: the
data matches; for n <= 30000 the zeros are exactly the n with mu(n) = -1 and the minimum term is
0; the prime-power formulas below hold for every prime power <= 30000. (Pillai's function is
computed as sum_{d|n} d phi(n/d), cross-checked against sum_k gcd(k, n) for n <= 2000.)

### Answer: true, and all terms are >= 0 (informal proof, complete)

1. P = id * phi (Dirichlet convolution): grouping k in [1, n] by d = gcd(k, n), there are
   phi(n/d) such k, so P(n) = sum_{d|n} d phi(n/d). Hence P is multiplicative, and
   P(p^e) = sum_{i=0}^{e} p^i phi(p^(e-i)) = p^e + e(p^e - p^(e-1)) = p^(e-1)((e+1)p - e).
2. The Dirichlet inverse of id is mu*id (id is completely multiplicative), and
   phi = mu * id has inverse zeta * (mu*id). So g = (mu*id) * zeta * (mu*id), multiplicative.
   At p^e, (mu*id) * (mu*id) takes the values 1, -2p, p^2, 0, 0, ...; convolving with zeta takes
   partial sums: g(p) = 1 - 2p and g(p^e) = 1 - 2p + p^2 = (p-1)^2 for e >= 2.
3. So g(p) = -P(p), and for e >= 2, 0 < g(p^e) = (p-1)^2 < p(3p - 2) <= P(p^e).
4. n = 1: P + g = 2. n squarefree with w >= 1 prime factors: g(n) = prod (1 - 2p) =
   (-1)^w prod (2p - 1) = (-1)^w P(n), so P(n) + g(n) = (1 + (-1)^w) P(n), which is 0 iff w is
   odd (and 2P(n) > 0 otherwise). n not squarefree: |g(n)| = prod |g(p^e)| < prod P(p^e) = P(n)
   (strict at a prime with e >= 2, equal elsewhere), so P(n) + g(n) > 0.

Hence the zeros are exactly A030059, and there are no negative terms at all.

### Notes for the Statement.lean writer

- Mathlib: `ArithmeticFunction.dirichletInverse f hf` (with `hf : Invertible (f 1)`) and
  `ArithmeticFunction.self_mul_dirichletInverse`. Work over `ℤ`. Define the Pillai function
  literally, `P n = ∑ k ∈ Finset.Icc 1 n, Nat.gcd k n` (an `ArithmeticFunction ℤ`; `P 0 = 0` by
  the empty sum), `P 1 = 1` gives the `Invertible` instance (`invertibleOne` after rewriting).
  Mathlib's `dirichletInverseFun` follows the same recursion as the page's PARI.
- A030059 literally: `∃ s : Finset ℕ, (∀ p ∈ s, p.Prime) ∧ Odd s.card ∧ n = ∏ p ∈ s, p`, or
  `Squarefree n ∧ Odd n.primeFactors.card`; check a few terms (2, 3, 5, 7, 11, 13, 17, 19, 23,
  29, 30, 31, ...) and the data a(1..20).
- `Claim := ∀ n, 1 ≤ n → (P n + Pinv n = 0 ↔ InA030059 n)`.
- Proof route: show `h := (pmul μ id) * ζ * (pmul μ id)` satisfies `P * h = 1`; then
  `Pinv = h` by uniqueness of inverses in the commutative ring `ArithmeticFunction ℤ`. Use
  `IsMultiplicative.mul`, `IsMultiplicative.pmul`, `isMultiplicative_moebius`,
  `isMultiplicative_zeta`, and `IsMultiplicative.multiplicative_factorization` to reduce to
  prime powers. The identity P = id * phi needs the gcd grouping (Mathlib's proof of
  `Nat.sum_totient` does the same grouping).
