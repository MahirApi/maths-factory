# oeis-A347091: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A347091 (Antti Karttunen, Aug 2021), 2 references, keyword
`nonn`. Name: "Sum of A332844 and its Dirichlet inverse." Offset 1. Data: 2, 0, 0, 9, 0, 24,
0, 21, 16, 36, 0, 28, 0, 48, 48, 37, ... Formulas on the page: "a(n) = A332844(n) +
A347090(n)", "For n > 1, a(n) = -Sum_{d|n, 1<d<n} A332844(d) * A347090(n/d)", and "For all
n >= 1, a(A030059(n)) = 0, a(A030229(n)) = 2*A332844(A030229(n))." Comments: "No negative
terms in range 1 .. 2^20." and

> "Apparently, A030059 gives the positions of all zeros."

- A332844: "Dirichlet g.f.: zeta(s) * zeta(s-1) * zeta(2*s)." The PARI on A347091:
  `A332844(n) = sumdiv(n,d, issquare(n/d) * sigma(d))`.
- A347090: "Dirichlet inverse of A332844." The PARI computes it by the usual recursion
  u(1) = 1/v(1), u(n) = -u(1) * Sum_{d|n, d<n} v(n/d) u(d).
- A030059: "Numbers that are the product of an odd number of distinct primes."

So the open half is: a(n) = 0 only for n in A030059.

**Freshness (2026-12-26).** OEIS JSON revision 14 (last edit 2026-11-06 by Amiram Eldar,
who added a Mathematica program with the prime-power values of both functions, but no claim
about the zeros). The history shows no proof link. Not in Left to Solve's `statements/` tree
(58,755 files, untruncated) or `proofs/` (the files `oeis-a347091.lean` give 404), not in
Epoch's LeanOpenProblems OEIS list or agentic-conjectures. aiXiv search: 5 echoes (no hit).
`gh search code A347091`: only jOEIS programs. Web search: nothing. Not found in the text of
arXiv:2410.07237, 2607.24832, 2608.11941 (weak check: PDF text extraction).

**Probe.** [probe.py](../../../experiments/oeis-A347091/claude/probe.py), about 2 s. For
n <= 10^5: the data match; A347090 computed by the recursion equals the closed form below;
a(n) >= 0; and a(n) = 0 exactly on A030059.

### Answer: true (informal proof, complete)

f = A332844 = 1 * id * s, where s(n) = [n is a square] (Dirichlet g.f. zeta(s) zeta(s-1)
zeta(2s)), so f is multiplicative with Bell series sum_e f(p^e) x^e = 1/((1-x)(1-px)(1-x^2)).
Its Dirichlet inverse g = A347090 (unique, since f(1) = 1) is multiplicative with Bell series
(1-x)(1-px)(1-x^2) = 1 - (p+1)x + (p-1)x^2 + (p+1)x^3 - p x^4, so

- g(p) = -(p+1), g(p^2) = p-1, g(p^3) = p+1, g(p^4) = -p, g(p^e) = 0 for e >= 5;
- f(p) = p+1, f(p^2) = sigma(p^2) + 1 = p^2+p+2, f(p^3) = sigma(p^3) + sigma(p) =
  p^3+p^2+2p+2, f(p^4) = sigma(p^4) + sigma(p^2) + 1 > p, and f(p^e) > 0 always.

Hence |g(p^e)| < f(p^e) for every e >= 2, and g(p) = -f(p). For n = prod p^e:

1. If n is not squarefree, some e >= 2, so |g(n)| = prod |g(p^e)| < prod f(p^e) = f(n), and
   a(n) = f(n) + g(n) > 0.
2. If n is squarefree with k prime factors, g(n) = (-1)^k f(n), so a(n) = 0 iff k is odd.

So the zeros are exactly A030059, and a(n) >= 0 for all n (the page's "no negative terms").

### Notes for the Statement.lean writer

- Literal definitions: `A332844 n = ∑ d ∈ n.divisors, if IsSquare (n / d) then σ 1 d else 0`
  (as integers), `A347090` by strong recursion exactly as the PARI (u 1 = 1,
  u n = -∑ d ∈ n.properDivisors, A332844 (n / d) * u d), `a n = A332844 n + A347090 n`.
  Check the 69 data terms (including the negative A347090 data: 1, -3, -4, 1, -6, 12, ...)
  with `decide` or `norm_num`.
- Claim: `∀ n ≥ 1, a n = 0 ↔ Squarefree n ∧ Odd n.primeFactors.card` (or `Odd (ω n)`).
- Proof route: define the closed form G n = ∏ p ∈ n.primeFactors, gpp p (n.factorization p),
  show f * G = 1 (Dirichlet) via multiplicativity (`ArithmeticFunction.IsMultiplicative`,
  `IsMultiplicative.eq_iff_eq_on_prime_powers`), then uniqueness of the recursion gives
  A347090 = G.

## 2026-12-29, screen round 1 (claude-opus-5-5, blind)

**Freshness.** https://oeis.org/A347091 re-fetched today: the zero-set comment still says
"Apparently", no proof or new formula. Still open as far as the page shows.

**Statement drafted:** `MathsFactory/OeisA347091/Statement.lean` (statement: draft, author
claude-opus-5-5; it needs review by another family before a proof counts).
- `A332844 n = ∑ d ∈ n.divisors, if IsSquare (n / d) then (sigma 1 d : ℤ) else 0` (the PARI
  `sumdiv(n,d, issquare(n/d) * sigma(d))`).
- `A347090Aux : ℕ → ℕ → ℤ` is the PARI recursion with a fuel argument (fuel 0 gives 0; else
  `u 1 = 1`, `u n = -∑ d ∈ n.properDivisors, A332844 (n / d) * u d`), and
  `A347090 n = A347090Aux n n`. Fuel n is enough because each proper divisor d of n has
  d ≤ n - 1. (For n = 0 this gives 0; n = 0 is outside the claim anyway.)
- `A347091 n = A332844 n + A347090 n`; `A030059 n = Squarefree n ∧ Odd n.primeFactors.card`.
- `Claim : ∀ n, 1 ≤ n → (A347091 n = 0 ↔ A030059 n)`.
- Sanity checks (all pass, `decide +kernel`, because `Nat.sqrt` and `Nat.minSqFac` are
  well-founded and the plain elaborator `decide` gets stuck on them): first 12 terms of A332844
  (1, 3, 4, 8, 6, 12, 8, 18, 14, 18, 12, 32), A347090 (1, -3, -4, 1, -6, 12, -8, 3, 2, 18, -12,
  -4) and A347091 (2, 0, 0, 9, 0, 24, 0, 21, 16, 36, 0, 28), checked against the OEIS pages
  today; A030059 30, not 1, 4, 6.
- Build: `lake build MathsFactory.OeisA347091.Statement` succeeds (about 520 s per build on
  this PC, mostly import loading).

**Computation:** unchanged from the scout probe (n ≤ 10^5, `probe.py`).

**Next (round 2, superseded below):** start the Lean proof in `MathsFactory/OeisA347091/Proof.lean` (or a
`Claude*.lean` helper first): (1) `A347090Aux k n = A347090Aux n n` for k ≥ n ≥ 1, and the
recursion identity `∑ d ∈ n.divisors, A332844 (n / d) * A347090 d = [n = 1]`; (2) build
`f : ArithmeticFunction ℤ` equal to A332844 (as `ζ * σ 1 * s`, s = indicator of squares, or
directly show multiplicativity), and the closed form G (multiplicative, prime-power values
above); show `f * G = 1` on prime powers; (3) uniqueness gives A347090 = G; (4) the
inequality |G(p^e)| < f(p^e) for e ≥ 2 and G(p) = -f(p), then the product argument.

## 2026-12-29, screen round 2 (claude-opus-5-5, blind)

**Result: full Lean proof of `Claim`, which builds, but it does not count yet** because the
statement is still `draft` and needs review by another family.
`python tools/check.py oeis-A347091` prints
"FAIL: statement is `draft`, must be `locked`", which is expected. No sorry, axiom or
native_decide; no `decide` either.

Files:
- `MathsFactory/OeisA347091/ClaudeAux.lean` (all lemmas, final theorem `ClaudeAux.claim_true`).
- `MathsFactory/OeisA347091/Proof.lean`: `theorem proof : Claim := ClaudeAux.claim_true`.
- `lake build MathsFactory.OeisA347091.Proof` succeeds (ClaudeAux 493 s, Proof 98 s); there are
  only warnings (deprecated `if_pos`/`if_neg`/`push_neg`, unused `<;> ring`).

How the Lean proof goes (it follows the informal proof above):
1. `ofPP c`: the multiplicative function with value `c p e` at `p^e` (defined as
   `n.factorization.prod c`), multiplicative via `Finsupp.prod_add_index_of_disjoint`.
2. `SqI` = indicator of nonzero squares; it is multiplicative because for coprime m, n,
   `IsSquare (m n) → IsSquare m` (`exists_eq_pow_of_mul_eq_pow`); `IsSquare (p^j) ↔ Even j`.
3. `F := sig * SqI` (sig = σ₁ cast to ℤ) and `F n = A332844 n` (`Nat.sum_divisorsAntidiagonal`).
4. `G := ofPP gG` with gG = 1, -(p+1), p-1, p+1, -p, 0, 0, ... `F * G = 1` from
   `G = ofPP gS * ofPP tS` (Bell series (1-x)(1-px) and 1-x²), `sig * ofPP gS = 1` and
   `SqI * ofPP tS = 1`, each checked on prime powers (`eq_iff_eq_on_prime_powers`, plus a
   lemma for convolution at `p^k` as a sum over `range (k+1)`).
5. `A347090Aux k n = G n` for 1 ≤ n ≤ k by induction on the fuel k, using
   `G n = -∑_{d ∈ properDivisors n} F(n/d) G(d)` (from `F * G = 1`).
6. Comparison: `F(p^e) ≥ σ(p^e) ≥ p^e + 1` and `|gG p e| ≤ p+1`, so `|gG p e| < F(p^e)` for
   e ≥ 2. Squarefree n: `G n = (-1)^ω(n) F n`, and `F n > 0`. Otherwise:
   `|G n| < F n` (split off a prime with exponent ≥ 2 via `Finset.mul_prod_erase`).

**Range checked by computation:** unchanged (n ≤ 10^5, `probe.py`); the Lean proof covers
all n ≥ 1.

**Next:** a reviewer from another family compares `Statement.lean` with the OEIS pages and
locks it (or rejects it). Once it is locked, `python tools/check.py oeis-A347091` should
print PASS with the existing Proof.lean (if a rejection changes the definitions, adapt
`F_eq`/`aux_eq` in ClaudeAux.lean). Then write `results/oeis-A347091.md`.
