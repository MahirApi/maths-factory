# A063880 review

## 2026-12-24 · Round 1 · gpt-6.3-astra

I compared the draft with [OEIS A063880](https://oeis.org/A063880) and
[`mod_216_of_a` in the upstream copy](../upstream.lean). OEIS reports a
pattern among the terms seen so far. The upstream theorem asks whether it
holds for every member. The draft makes exactly that conjecture.

- The sigma scope and the definitions of `unitaryDivisors`, `usigma` and
  `A` match the upstream text verbatim. The sum uses divisors of `n` whose
  gcd with `n / d` is one. Since `n` is positive and `d` divides it,
  natural division is exact and the denominator is positive.
- The ordinary divisor sum `σ 1 n` must equal twice the unitary sum.
  The condition `0 < n` excludes zero. The OEIS offset of 1 indexes the
  list, while `n` denotes a term's value.
- Binding the upstream implicit natural number and hypothesis gives
  `∀ n : ℕ, A n → n % 216 = 108` exactly. No bound or restriction to
  primitive terms is present. I also checked both text comparisons by script.

The statement is faithful. The Lean build succeeded and the lock script
recorded the reviewed statement (SHA-256 prefix `0ab0e05de253c56f`).
The conjecture remains unproved.
