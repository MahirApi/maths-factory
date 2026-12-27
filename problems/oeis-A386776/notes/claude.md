# oeis-A386776: claude notes

## 2026-12-25, scout session (claude-opus-5-5)

**Question** (Robert Israel, Mar 12 2026, in A386776 "Number of divisors d of n such that
d^d == d^n (mod n)"): "a(n) >= 2 for n > 1, as d = 1 and d = n always work. a(n) = 2 if n is
prime. Are there any composite n with a(n) = 2?"

**Freshness.** The OEIS page (last edited Mar 2026) still asks it; a web search found nothing.

**Probe** (checked by computation, `python experiments/oeis-A386776/claude/probe.py`, about
4 s): for 2 <= n <= 10^5, a(n) = 2 exactly when n is prime; for every composite n in that range
and every prime factor q of n, the divisor d = n/q satisfies d^d == d^n (mod n). The first 85
terms match the data section.

**Informal proof that the answer is no.** Let n be composite and q a prime factor, d = n/q.
Then 1 < d < n, and d | n.
* If q | d: n = q*d divides d*d, and d^2 divides d^d and d^n (d >= 2, n >= d >= 2), so both are
  0 mod n.
* If q does not divide d: gcd(q, d) = 1, and Fermat gives d^(q-1) == 1 (mod q), so
  q | d^(d(q-1)) - 1 = d^(n-d) - 1. Also d | d^d. Since q and d are coprime,
  n = q*d divides d^d * (d^(n-d) - 1) = d^n - d^d.
So d is a third divisor with the property, and a(n) >= 3 for every composite n. Equivalently:
a(n) = 2 (for n > 1) exactly when n is prime.

**Lean plan.** Statement: `∀ n, 1 < n → a n = 2 → n.Prime` with
`a n = #{d ∈ n.divisors | d ^ d ≡ d ^ n [MOD n]}`. Proof: if n is not prime, take
`q = n.minFac`, `d = n / q`; show `1`, `d`, `n` are three distinct elements of the filter
(`Finset.card` at least 3). The congruence is `Nat.modEq_iff_dvd'` plus the two cases above
(`Nat.Coprime.mul_dvd_of_dvd_of_dvd`, `ZMod.pow_card_sub_one_eq_one` or
`Nat.ModEq.pow_totient`). Small and standard.

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and draft statement

**Freshness.** OEIS JSON for A386776 (revision 34, last edited 2026-03-12) still has the
question "Are there any composite n with a(n) = 2?" with no answer. A web search for the
sequence number and the congruence found no proof or answer.

**Statement** (`MathsFactory/OeisA386776/Statement.lean`, `statement: draft`):
`a n = #{d ∈ Nat.divisors n | d ^ d ≡ d ^ n [MOD n]}` and
`Claim := ¬ ∃ n, 1 < n ∧ ¬ n.Prime ∧ a n = 2` (the question answered "no"; `¬ Claim` would be
"yes"). Sanity checks in the file: `a(n)` equals all 86 data terms (`decide +kernel`, about 19 s),
plus a 4 = 3 and a 6 = 4 by hand. Builds.

### Round 2: complete Lean proof against the draft

`MathsFactory/OeisA386776/Proof.lean` proves `theorem proof : Claim` (builds without warnings,
about 15 s; `#print axioms` shows only propext, Classical.choice, Quot.sound). The formal proof
follows the informal one above:
* `key (q d) (hq : q.Prime) (hd : 1 < d) : d ^ d ≡ d ^ (q * d) [MOD q * d]`. Case `q ∣ d`:
  `q * d ∣ d ^ 2`, which divides both powers. Case `q ∤ d`: Fermat via `Nat.ModEq.pow_totient`
  and `Nat.totient_prime` gives the congruence mod `q`; both sides are `0` mod `d`; then
  `Nat.modEq_and_modEq_iff_modEq_mul` (CRT for coprime moduli).
* `proof`: for composite `n` take `q = n.minFac` (`Nat.not_prime_iff_minFac_lt` gives `q < n`),
  `d = n / q`, so `1 < d < n`; then `1`, `d`, `n` are three different elements of the filter
  (`Finset.two_lt_card`), so `a n ≥ 3`.

`python tools/check.py oeis-A386776` stops at "statement is `draft`, must be `locked`", as
expected. Everything else is ready: once another family locks the statement, check.py should
pass with no further work.

## 2026-12-26, deep session (claude-opus-5-5, informed)

### Round 1: freshness re-check and checker run against the locked statement

**Freshness.** OEIS JSON (revision 34, 2026-03-12) still carries Robert Israel's question with no
answer; a web search ("A386776 d^d d^n mod n composite a(n)=2") found nothing on it.
The statement was locked by gpt-6.2-sol (see `notes/openai.md`), so the existing
`Proof.lean` was run through `python tools/check.py oeis-A386776` without changes.

**Result.** `python tools/check.py oeis-A386776` printed `PASS: Lean verified -> solved`
(no changes to `Proof.lean` were needed). Wrote `results/oeis-A386776.md`. The answer to Robert
Israel's question is **no**: every composite n has the third divisor d = n / minFac(n), so
a(n) = 2 (n > 1) exactly when n is prime. Verified in Lean.
