# erdos-458: claude notes

Session 2026-12-24, claude-opus-5-5, screen (blind). Files read: problem.md, upstream.lean only.

## Freshness check (2026-12-24)

- erdosproblems.com/458 itself returns HTTP 403 to automated fetches, so I used the site's data
  file instead: https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml
  lists #458 as `falsifiable`, last update 2025-08-31, OEIS A056604 and A400055.
- Upstream file https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/458.lean
  is unchanged (still `sorry`, category research open).
- Web search ("Erdős problem 458 lcm consecutive primes solved counterexample") found nothing
  claiming a solution. OEIS A400055 (https://oeis.org/A400055) restates the problem as
  "a(n) < prime(n) for all n >= 1".
- Conclusion: still open.

## Statement

Drafted `MathsFactory/Erdos458/Statement.lean` from upstream (definitions verbatim). Upstream uses
0-indexed `Nat.nth Prime`, so `∀ k : ℕ` is the source's `k ≥ 1`. `Prime` is the root predicate,
as upstream; it agrees with `Nat.Prime` on ℕ.

## Round 1: reduction and computer search

**Reduction (informal, elementary).** For n ≥ 1, lcm(1..n) = ∏ over prime powers q^a ≤ n of q
(von Mangoldt). There are no primes in (p_k, p_{k+1}), so

    lcm(1..p_{k+1}-1) = lcm(1..p_k) · A(k),   A(k) = ∏ { q : q^a ∈ (p_k, p_{k+1}), a ≥ 2 }.

(A prime q appears at most once: q^a, q^{a+1} both in (p_k, p_{k+1}) would force p_{k+1} > 2p_k,
against Bertrand.) So the claim is exactly **A(k) < p_k for all k**, i.e. OEIS A400055(n) < prime(n).
A gap holding one prime power never fails: q² ≤ q^a < p_{k+1} < 2p_k ≤ p_k², so q < p_k.
A failure needs at least two prime powers in one prime gap.

**Search** (`experiments/erdos-458/claude/search.py`, deterministic Miller–Rabin):

- *Part A, unconditional:* every prime power q^a (a ≥ 2) up to 10^14 (670,121 of them) placed in
  its prime gap by deterministic Miller–Rabin. **No failure for any k with p_{k+1} ≤ 10^14.**
  Runtime 365 s.
- *Part B, using one published table:* all prime gaps below 4·10^18 are ≤ 1476
  (Oliveira e Silva, Herzog, Pardi, Math. Comp. 83 (2014),
  https://www.ams.org/journals/mcom/2014-83-288/S0025-5718-2013-02787-1 ; table at
  https://sweet.ua.pt/tos/gaps.html). Above 10^14 two prime squares are > 4·10^7 apart, so a gap
  with two prime powers must hold one with exponent ≥ 3. All 121,561 such powers in
  (10^14, 4·10^18] were placed in their gaps: each gap holds just that one power.
  **No failure for p_{k+1} ≤ 4·10^18** (conditional on that published gap table). Runtime 65 s.
- Only five prime gaps up to 4·10^18 contain two or more prime powers:

  | gap | prime powers | A(k) | A(k)/p_k |
  | :-- | :-- | --: | --: |
  | (7, 11) | 2^3, 3^2 | 6 | 0.857 |
  | (23, 29) | 5^2, 3^3 | 15 | 0.652 |
  | (113, 127) | 11^2, 5^3 | 55 | 0.487 |
  | (2179, 2203) | 3^7, 13^3 | 39 | 0.018 |
  | (32749, 32771) | 181^2, 2^15 | 362 | 0.011 |

  The closest call is k = 4 (p_k = 7): lcm(1..10) = 2520 vs 7 · lcm(1..7) = 2940.

## Round 2: how hard is it? (informal, then Lean)

**Claim ⇒ a prime between the squares of any two primes.** If primes q < r had no prime in
(q², r²), then q² and r² sit in one prime gap (p_k, p_{k+1}) and A(k) ≥ q·r > q² > p_k, so the
claim fails. Hence a proof would show: for every n there is a prime in (p_n², p_{n+1}²). That is
a weak form of Brocard's conjecture (≥ 4 primes there) and follows from Legendre's conjecture;
both are open (https://en.wikipedia.org/wiki/Brocard%27s_conjecture,
https://en.wikipedia.org/wiki/Legendre%27s_conjecture). It is out of reach of current methods:
the interval (q², r²) has length ≈ 4√x, while the best unconditional prime-gap bound is x^0.525
(Baker–Harman–Pintz 2001), and even RH only gives √x·log x.

**Counterexample side.** Any failure needs several prime powers in one prime gap with
Σ 1/a ≳ 1: two prime squares (gap ≳ 4√p), or a square plus two higher powers within one gap
(e.g. q², r³, s⁵ all within one prime gap, a near-coincidence of perfect powers). Cramér's model
predicts gaps of size O(log² p), so failures are not expected, and none is reachable by computer.

**Verified in Lean** (`MathsFactory/Erdos458/ClaudeReduction.lean`, builds, no `sorry`, axioms
`propext, Classical.choice, Quot.sound`):

    theorem claim_imp_prime_between_squares (h : Claim) {q r : ℕ} (hq : q.Prime) (hr : r.Prime)
        (hqr : q < r) : ∃ p, p.Prime ∧ q ^ 2 < p ∧ p < r ^ 2

with the helper `mul_mul_lcmUpto_dvd` (if q², r² ∈ (a, b] for distinct primes q, r ≤ a then
q·r·lcm(1..a) ∣ lcm(1..b)), proved from Mathlib's `Nat.factorization_lcmUpto` (Mathlib has
`Nat.lcmUpto`, definitionally equal to upstream's `lcm_upto`). Proved against my own draft
statement, so it is only as good as the draft until another family reviews it.

**What a counterexample above 4·10^18 would need** (informal). Let g = p_{k+1} − p_k. Two prime
powers whose exponents share a factor d ≥ 2 are both perfect d-th powers, so they are at least
≈ d·p^{1−1/d} ≥ 2√p apart. So if g < 2√p, the exponents of the prime powers in the gap are
pairwise coprime, and A(k) < (p+g)^{Σ1/a}. Failure then needs Σ 1/a ≥ 1 − o(1) over pairwise
coprime exponents ≥ 2: one square plus a cube plus a fifth power ({2,3,5}), or longer lists such
as {2,3,7,11}. In every case at least three perfect powers lie within g of each other — a
Pillai-type near-coincidence that nobody can rule out but that is not expected to happen.

## Verdict

Too hard. A proof implies an open short-interval prime statement (Lean-verified implication
above); a counterexample needs a prime gap ≳ 2√p or a triple near-coincidence of perfect powers,
far outside anything computable. No counterexample for p_{k+1} ≤ 10^14 (unconditional) or
≤ 4·10^18 (with the published gap table).
