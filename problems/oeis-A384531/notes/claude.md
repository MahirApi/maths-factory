# oeis-A384531: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (Werner Schulte, Jun 2025, 1 reference) still lists
"Conjecture: a(n) = Sum_{i=1..n} gcd(i, n) * gcd(i+1, n)", with no proof note. A web search
for this gcd sum found only material on Pillai's function Sum gcd(i,n) (A018804).

Probe: [probe.py](../../../experiments/oeis-A384531/claude/probe.py), about 10 s for N = 4000.
* The multiplicative formula reproduces the OEIS data.
* The conjectured identity holds for every n <= 4000.
* Both proof ingredients below hold numerically: gcd(i,n)gcd(i+1,n) = gcd(i(i+1),n)
  (n < 300), and S(n) = n * Sum_{d|n} phi(d) 2^omega(d) / d (n < 600).

### Informal proof (complete)

Let S(n) = Sum_{i=1..n} gcd(i,n) gcd(i+1,n). The summand depends only on i mod n.

1. Since gcd(i, i+1) = 1, gcd(i,n) gcd(i+1,n) = gcd(i(i+1), n).
2. Multiplicativity: if n = rs with gcd(r,s) = 1, then gcd(x, rs) = gcd(x,r) gcd(x,s), and
   i -> (i mod r, i mod s) is a bijection Z/n -> Z/r x Z/s (CRT). So
   S(rs) = Sum_{i mod rs} gcd(i(i+1),r) gcd(i(i+1),s) = S(r) S(s).
3. Prime powers: p cannot divide both i and i+1, so at least one factor is 1 and
   gcd(i,p^e) gcd(i+1,p^e) = gcd(i,p^e) + gcd(i+1,p^e) - 1. Summing over i mod p^e gives
   S(p^e) = 2 P(p^e) - p^e, where P(m) = Sum_{i mod m} gcd(i,m) is Pillai's function,
   P(p^e) = Sum_{j=0..e} p^j phi(p^(e-j)) = p^(e-1)((e+1)p - e). Hence
   S(p^e) = 2p^(e-1)((e+1)p - e) - p^e = p^(e-1)((2e+1)p - 2e) = a(p^e).
Both sides are multiplicative and agree on prime powers, so S = a. ∎

An alternative that avoids the CRT bijection in step 2: gcd(x,n) = Sum_{d | gcd(x,n)} phi(d)
gives S(n) = Sum_{d|n} phi(d) (n/d) N(d) with N(d) = #{i mod d : d | i(i+1)}; but N(d) = 2^omega(d)
needs CRT anyway.

### Notes for the Statement.lean writer

* `a n = ∏ p ∈ n.primeFactors, ((2 * e p + 1) * p - 2 * e p) * p ^ (e p - 1)` with
  `e p = n.factorization p` (natural subtraction is safe: (2e+1)p >= 2e). Add `decide` checks
  of the first data terms.
* Claim: `∀ n ≥ 1, ∑ i ∈ Finset.Icc 1 n, Nat.gcd i n * Nat.gcd (i+1) n = a n`.
* Mathlib has `Nat.Coprime.gcd_mul`, `ArithmeticFunction.IsMultiplicative` and
  `ZMod.chineseRemainder`; Pillai's function may need to be proved at prime powers by hand.

## 2026-12-25, blind screen (claude-opus-5-5): already solved

Freshness check, before any Lean work. The OEIS entry (https://oeis.org/A384531, last revised
Dec 05 2025, revision #29) still writes the formula as "Conjecture: a(n) = Sum_{i=1..n}
gcd(i, n) * gcd(i+1, n)", but its LINKS section lists

> David Radcliffe, Notes on two arithmetical functions (contains a proof that
> a(n) = Sum_{i=1..n} gcd(i, n) * gcd(i+1, n)), https://oeis.org/A384531/a384531.pdf

I read the PDF (3 pages, dated June 1, 2025). It contains a complete elementary proof:
* b(n) = Sum_{k=1..n} gcd(k,n) gcd(k+1,n) is multiplicative: for coprime m, n write k = jm + k'
  and use that {jm + k' : 0 <= j < n} is a complete residue system mod n (the CRT step).
* At n = p^e, one of gcd(k,n), gcd(k+1,n) is 1, so the summand is gcd(k,n) + gcd(k+1,n) - 1
  and b(p^e) = 2 P(p^e) - p^e with Pillai's P(p^e) = p^(e-1)((p-1)e + p), proved in the same
  note. Then 2p^(e-1)((p-1)e + p) - p^e = p^(e-1)((2e+1)p - 2e) = a(p^e).
This is the same argument as the scout's informal proof above. (Small typo in the PDF: one
line of the multiplicativity computation has the outer sum up to n instead of m; harmless.)

So the claim is proved on paper and published as an OEIS link. Per AGENTS.md this is
`already-solved`: no Statement.lean or Lean proof was written in this session.

Lesson for scouts: the scout probe said the entry had "no proof note" because the FORMULA line
still says "Conjecture". Check the LINKS section too: proofs are often attached as PDFs there
while the formula text is never updated.

What would still be possible (not a new result): a Lean formalization of Radcliffe's proof. It
needs multiplicativity of the gcd-product sum (CRT bijection) and Pillai's function at prime
powers, both elementary.
