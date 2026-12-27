# oeis-A394710: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A394710 (created 2026-05-09), 0 references. The sequence lists
"Numbers k such that the sum of the number of divisors of its proper divisors including 1,
each number of divisors to some power greater than zero, is equal to k itself." The open
remark is its comment:

> "12 seems to be the only number, for which the sum of d(divisors of n), number of divisors,
> is equal to the number itself."

The example fixes the meaning: for 12, "Divisors of 12 are 1,2,3,4,6, d(1) = 1, d(2) = 2,
d(3) = 2, d(4) = 3, d(6) = 4, and summed up, they give 1+2+2+3+4 = 12". The sum runs over
the *proper* divisors (all exponents 1). The claim:

> The only n >= 1 with sum_{d | n, d < n} tau(d) = n is n = 12.

**Freshness (2026-12-26).** The OEIS JSON fetched today still says "seems". Not in Left to
Solve's `statements/` tree (full listing), and `proofs/oeis-a394710.lean` gives 404. Absent
from TrureTuring, agentic-conjectures and Epoch's LeanOpenProblems list. aiXiv shows only the
echoed query, and web searches found nothing.

**Probe.** [probe.py](../../../experiments/oeis-A394710/claude/probe.py), about 12 s (sieve
to 2*10^6). The only solution is 12. F(n) = sum_{d | n} tau(d) exceeds n only for
n = 2, 4, 6, 8, 12, 24.

### Proof (informal, complete)

Let F(n) = sum_{d | n} tau(d) = (tau * 1)(n). It is multiplicative, and
F(p^e) = 1 + 2 + ... + (e+1) = (e+1)(e+2)/2. The condition is F(n) - tau(n) = n, so it
needs F(n) > n. Look at the factors r(p^e) = F(p^e)/p^e:

- p = 2: 3/2 (e = 1), 3/2 (e = 2), 5/4 (e = 3), then 15/16, 21/32, ... < 1 (decreasing).
- p = 3: 1 (e = 1), then 2/3, ... < 1.
- p >= 5: at most 3/5.

So F(n)/n > 1 forces n = 2^a 3^b with 1 <= a <= 3 and b <= 1: a prime p >= 5 gives at most
(3/2)(3/5) < 1, a = 0 gives at most 1, a >= 4 gives less than 1, and b >= 2 gives at most
(3/2)(2/3) = 1. That leaves n in {2, 4, 8, 6, 12, 24}, with F(n) - tau(n) = 1, 3, 6, 5, 12,
22 respectively. Only n = 12 works.

### Notes for the Statement.lean writer

- Claim: `∀ n : ℕ, 0 < n → ((∑ d ∈ n.properDivisors, d.divisors.card) = n ↔ n = 12)`.
  Check the example with `decide`: the sum for 12 is 12.
- The source's sequence (with exponents) is not the claim. Only the comment's special case
  (all exponents 1) is.
- Proof idea in Lean: it may be easier to prove `∑ d ∈ n.divisors, d.divisors.card ≤ n` for
  n outside a finite set, by strong induction over a prime-power split
  (`Nat.Coprime.divisors_mul`, or `ArithmeticFunction.IsMultiplicative` for `σ 0 * ζ`), and
  then `decide` on n ≤ 24. Another route: bound F(n) <= (3/2)·n·(3/5)^(number of prime
  factors >= 5) directly.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness + draft statement

- Freshness (2026-12-26): OEIS JSON (revision 30) still has the "seems to be" comment, no
  proof. Left to Solve: page 404, and `proofs/oeis-a394710.lean` and
  `statements/oeis-a394710.lean` both 404 via the GitHub API. Two web searches ("A394710 ...
  only 12 proof", "sum of tau proper divisors equal to n ... 12 only") found nothing relevant.
- Wrote `MathsFactory/OeisA394710/Statement.lean` (draft):
  `def properTauSum n := ∑ m ∈ n.properDivisors, m.divisors.card` and
  `def Claim := ∀ n : ℕ, 1 ≤ n → (properTauSum n = n ↔ n = 12)`.
  Checks by `decide`/`decide +kernel`: `properDivisors 12 = {1,2,3,4,6}`, the example sum
  `1+2+2+3+4`, and the first 24 values `0,1,1,3,1,5,1,6,3,5,1,12,1,5,5,10,1,12,1,12,5,5,1,22`.
  Builds in 9 s.
- Why "proper divisors": with all divisors, the sum F(n) is never n (F(n) > n only for
  n in {2,4,6,8,12,24}, where F = 3,6,9,10,18,30), so the comment only makes sense for proper
  divisors, which the example confirms.

### Round 2: full Lean proof against the draft

`MathsFactory/OeisA394710/Proof.lean` proves `theorem proof : Claim` and builds in about 25 s.
`#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound`. `tools/check.py`
stops only because the statement is `draft`, which is expected. It needs a review by another
family, then `check.py` should pass with no change to the proof.

Structure (the informal proof from the scout notes, in a slightly different form):
- `G := σ 0 * ζ` (an `ArithmeticFunction ℕ`), with `G n = ∑ d ∈ n.divisors, d.divisors.card`
  (`mul_zeta_apply`, `sigma_zero_apply`). It is multiplicative
  (`isMultiplicative_sigma.mul isMultiplicative_zeta`), and
  `2 * G (p ^ k) = (k + 1) * (k + 2)` (`Nat.sum_divisors_prime_pow`,
  `sigma_zero_apply_prime_pow`, induction on k).
- `odd_bound`: for odd m, `G m ≤ m ∧ (m = 1 ∨ m = 3 ∨ 3 * G m ≤ 2 * m)`, by
  `Nat.recOnPosPrimePosCoprime`. Prime powers: `3(k+1)(k+2) ≤ 4·3^k` (k ≥ 2) and
  `≤ 4·5^k ≤ 4·p^k` (p ≥ 5, k ≥ 1). Coprime products: two coprime factors > 1 can't both be 3.
- Powers of 2: `(k+1)(k+2) ≤ 3·2^k` (all k) and `≤ 2·2^k` (k ≥ 4).
- `G_le`: `n = 2^k·m` with m odd (`Nat.exists_eq_two_pow_mul_odd`). If m ∈ {1,3} and k ≤ 3,
  then n ≤ 24. Otherwise `G n ≤ n`.
- `proof`: `G n = properTauSum n + d(n)` (`Nat.cons_self_properDivisors`, `sum_cons`) and
  `d(n) ≥ 1`, so for n > 24, `properTauSum n < n`. For n ≤ 24:
  `interval_cases n <;> decide +kernel`.
