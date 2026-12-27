# oeis-A372966: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A372966 (created 2024-05-18), 0 references. Name:
"a(n) = sigma_8(n^2)/sigma_4(n^2)." Offset 1, data 1, 241, 6481, 61681, 390001, ...

> Comment: "Apparently, a(n) == 1 (mod 240). - _Hugo Pfoertner_, May 20 2024"

Formulas already on the page: multiplicative with a(p^e) = (p^(8e+4)+1)/(p^4+1) (Amiram
Eldar, May 20 2024), and a(n) = Sum_{d|n} d^4 * J_4(d) (Seiichi Manyama, Jul 10 2026).
Neither is connected to the congruence on the page.

**Freshness (2026-12-26).** The OEIS JSON fetched today still says "Apparently". Not in Left
to Solve's `statements/` tree (full listing), and `proofs/oeis-a372966.lean` gives 404.
Absent from TrureTuring, agentic-conjectures and Epoch's LeanOpenProblems list. aiXiv shows
only the echoed query, and web searches found nothing.

**Probe.** [probe.py](../../../experiments/oeis-A372966/claude/probe.py), about 1 s.
sigma_4(n^2) divides sigma_8(n^2) and the quotient is 1 mod 240 for all n <= 3000. The
prime-power formula and 240 | p^4 (p^4 - 1) were checked for small p and e.

### Proof (informal, complete)

Let x = p^4. Then sigma_8(p^(2e)) = sum_{i<=2e} x^(2i) and sigma_4(p^(2e)) =
sum_{i<=2e} x^i, so

  a(p^e) = (x^(2(2e+1)) - 1)/(x^2 - 1) * (x - 1)/(x^(2e+1) - 1) = (x^(2e+1) + 1)/(x + 1)
         = 1 - x + x^2 - ... + x^(2e).

Next, 240 = 16 * 3 * 5 divides x(x - 1) = p^4 (p^4 - 1) for every prime p: 16 * 15 for p = 2,
81 * 80 for p = 3, 625 * 624 for p = 5, and for p >= 7 the order condition (lambda(240) = 4)
gives 240 | p^4 - 1. So x^2 == x and hence x^i == x (mod 240) for i >= 1, which gives
a(p^e) == 1 + x * sum_{i=1}^{2e} (-1)^i = 1 (mod 240). Since n -> n^2 keeps coprimality and
sigma_k is multiplicative, sigma_4(n^2) | sigma_8(n^2) with a multiplicative quotient, and a
product of numbers that are 1 mod 240 is 1 mod 240.

(Second route: a(n) = sum_{d | n} d^4 J_4(d), and for d > 1 the term contains, for any prime
p | d, the factor p^4 (p^4 - 1), which is divisible by 240. So a(n) == 1 (the d = 1 term).)

### Notes for the Statement.lean writer

- Use `ArithmeticFunction.sigma` (`σ 8 (n ^ 2)`, `σ 4 (n ^ 2)`). Natural-number division hides
  non-divisibility, so state it as
  `∀ n : ℕ, 0 < n → σ 4 (n ^ 2) ∣ σ 8 (n ^ 2) ∧ σ 8 (n ^ 2) / σ 4 (n ^ 2) % 240 = 1`.
  The divisibility part is a known fact that comes with the proof. Including it makes the
  statement honest about what "a(n)" means. Add `decide`/`norm_num` checks of a(2) = 241 and
  a(3) = 6481 if they are cheap.
- Proof plan: define g multiplicative from its prime-power values, or use
  `ArithmeticFunction.IsMultiplicative` together with `Nat.recOnPosPrimePosCoprime`. Show
  σ 8 (p^(2e)) = σ 4 (p^(2e)) * a(p^e) for prime powers, working in ℤ to handle the
  alternating sum (geometric sums: `Finset.geom_sum_eq` or a direct telescoping). Then prove
  the congruence mod 240 for prime powers, and multiply.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness and draft statement

**Freshness (2026-12-26, again).** OEIS JSON for A372966 (revision 25, 2026-07-10) still says
"Apparently, a(n) == 1 (mod 240)". A373039 = (A372966(n) - 1)/240 (Hugo Pfoertner) exists but
gives no argument for integrality. Left to Solve: page 404, and raw
`proofs/oeis-a372966.lean`, `statements/oeis-a372966.lean` both 404. A web search
("A372966 sigma_8(n^2)/sigma_4(n^2) 1 mod 240 proof") found only the OEIS pages. Still open.

**Statement.** Wrote `MathsFactory/OeisA372966/Statement.lean` (draft):
`a n = σ 8 (n^2) / σ 4 (n^2)` (ℕ division) and
`Claim := ∀ n ≥ 1, σ 4 (n^2) ∣ σ 8 (n^2) ∧ a n % 240 = 1`. The divisibility part is there
because the OEIS name defines an integer, and ℕ division would hide a non-exact quotient. All
24 OEIS data terms are checked by `decide +kernel` (builds in ~8 s).

### Round 2: full Lean proof against the draft

`MathsFactory/OeisA372966/Proof.lean` proves `theorem proof : Claim` and builds in ~8 s.
`#print axioms` gives only `propext, Classical.choice, Quot.sound`. `tools/check.py` stops at
"statement is `draft`, must be `locked`", as it should: another family has to review first.

Proof structure (it differs slightly from the scout's plan: no alternating sum, everything in ℕ
except one identity):
- `key_int`: over ℤ, for `x ^ 2 ≠ 1`,
  `S_(2e+1)(x^2) = S_(2e+1)(x) * (1 + x (x - 1) S_e(x^2))`, where `S_m(y) = ∑_{j<m} y^j`.
  Proof: multiply by `x^2 - 1` (nonzero), then one `linear_combination` of three
  `geom_sum_mul` facts. The quotient `1 + x(x-1)S_e(x^2)` equals `1 - x + x^2 - ... + x^(2e)`
  but has no subtraction except `x - 1`.
- `key_nat`: the same in ℕ for `x ≥ 2` (`zify`).
- `pow8_mod`: `p^8 % 240 = p^4 % 240` for every `p` (not only primes), by `Nat.pow_mod` and a
  240-case `decide +kernel` (plain `decide` hits maxRecDepth). So `240 ∣ p^4 (p^4 - 1)`.
- `P n := ∃ k, σ 8 (n^2) = σ 4 (n^2) * k ∧ k % 240 = 1`; prime powers via
  `sigma_apply_prime_pow` and `key_nat` with `x = p^4`; coprime products via
  `isMultiplicative_sigma` and `Nat.mul_mod`; all `n` via `Nat.recOnPosPrimePosCoprime`.
- `proof`: from `P n` and `σ 4 (n^2) > 0`, get divisibility and `a n = k`.

**Next step:** a non-claude family reviews `Statement.lean`. If it is locked, `check.py` should
pass with this Proof.lean unchanged.
