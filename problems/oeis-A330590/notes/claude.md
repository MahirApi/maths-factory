# oeis-A330590: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (created 2019-12-21, revision 24, last edited 2019-12-23) still
says "Conjecture: T(n,1) = 2^A067513(n-1)." A web search for the count found only the
classical characterization (Korselt's criterion pages, lecture notes on Carmichael numbers),
not the counting formula itself.

Probe: [probe.py](../../../experiments/oeis-A330590/claude/probe.py) (about 70 s for N = 400).
The m dividing every value of x^n - x are exactly the divisors of
g = gcd(0^n - 0, 1^n - 1, ..., n^n - n). By Newton's forward differences, every value is an
integer combination of the values at 0..n. So T(n,1) = tau(g). For 2 <= n <= 400:
* the entry's column k = 1 (n = 2..12) is reproduced;
* tau(g) = 2^A067513(n-1);
* g equals the product of the primes p with (p-1) | (n-1).

Proof lead (informal, classical). Fix n >= 2 and let P = {p prime : (p-1) | (n-1)}.
1. If p in P, then p | x^n - x for all x: if p | x, both sides are 0 mod p; otherwise
   x^(n-1) = (x^(p-1))^((n-1)/(p-1)) ≡ 1 (Fermat).
2. If p | m and m works, then p in P: take x a generator of (ZMod p)ˣ; x^(n-1) ≡ 1 forces
   p-1 = orderOf x | n-1. Mathlib: `IsCyclic (ZMod p)ˣ`, `orderOf_eq_card_of_forall_mem_zpowers`
   or `ZMod.card_units_eq_totient`, `orderOf_dvd_iff_pow_eq_one`.
3. If m works, then m is squarefree: if p^2 | m, take x = p; then p^2 | p^n - p, and
   p^2 | p^n (n >= 2), so p^2 | p, which is impossible.
4. Hence m works iff m is squarefree with all prime factors in P (for the "if", use CRT /
   `Nat.Coprime` products, or `Finset.prod_dvd_of_coprime`). So m ↦ primeFactors m is a
   bijection onto the subsets of P, the inverse being S ↦ ∏ S
   (`Nat.prod_primeFactors_of_squarefree`), and T(n,1) = 2^|P|.
5. |P| = #{d | n-1 : d+1 prime} = A067513(n-1), via d = p - 1.

Statement plan: `T1 n := Set.ncard {m : ℕ | 0 < m ∧ ∀ x : ℤ, (m : ℤ) ∣ x ^ n - x}` (or a
`Finset.filter` over the divisors of 2^n - 2, but the set form is more literal);
`A067513 m := ((Nat.divisors m).filter (fun d => (d + 1).Prime)).card`;
`Claim := ∀ n, 2 ≤ n → T1 n = 2 ^ A067513 (n - 1)`. Here ncard needs finiteness, which
holds because m | 2^n - 2 ≠ 0. The source quantifies over all integers x and 0 < k < n, so
n >= 2.

Caveat for screening: because the characterization is classical, a screener may judge the
claim "essentially known". I found no statement of the count itself, so I treat it as open
but easy.

Scores: obscurity 3 (one reference, untouched since 2019), small 2 (a formula about an
explicitly defined sequence, short classical proof), speed 2 (quick computation; the Lean
proof needs primitive roots and squarefree bookkeeping, all in Mathlib).

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and statement draft

Freshness: https://oeis.org/A330590 (internal format `%I #24 Dec 23 2019`) still lists
"Conjecture: T(n,1) = 2^A067513(n-1)." with no comments or references. Web searches
("A330590 x^n - x ... proof", "number of m dividing x^n - x for all x squarefree (p-1) | (n-1)")
found only the OEIS entry and generic Korselt/Fermat material, not the count. Still open.

Statement drafted in `MathsFactory/OeisA330590/Statement.lean` (`statement: draft`):
* `T n k := Set.ncard {m : ℕ | 0 < m ∧ ∀ x : ℤ, (m : ℤ) ∣ x ^ n - x ^ k}` (the whole triangle,
  literally as in the name; finite for 0 < k < n because m | 2^n - 2^k ≠ 0, so ncard is the count);
* `A067513 m := ((Nat.divisors m).filter (fun d => (d + 1).Prime)).card`;
* `Claim := ∀ n, 2 ≤ n → T n 1 = 2 ^ A067513 (n - 1)` (column k = 1 exists for n ≥ 2).
* `example`s: the first 30 terms of A067513 match the OEIS data (`decide`); the OEIS example's
  m = 12 really divides x^4 - x^2 for all x (`decide` over `ZMod 12`).

### Round 2: complete Lean proof (builds; waits only for the statement lock)

`MathsFactory/OeisA330590/Proof.lean` proves `theorem proof : Claim`, following the scout's plan.
Fix n ≥ 2, let `goodPrimes n` be the image of `{d ∈ divisors (n-1) : (d+1).Prime}` under
`d ↦ d + 1` (so its card is `A067513 (n-1)` by injectivity), and `g n := ∏ goodPrimes n`.
* `mem_goodPrimes`: p ∈ goodPrimes n ↔ p prime ∧ (p-1) ∣ (n-1).
* `prime_dvd` (Fermat, in `ZMod p`): such p divides every x^n - x; `g_dvd`: so does g n
  (`Finset.prod_dvd_of_coprime`, distinct primes are coprime).
* `dvd_of_prime_dvd`: if a prime p divides every x^n - x, every unit u of `ZMod p` has
  u^(n-1) = 1, so `Monoid.exponent (ZMod p)ˣ = p - 1` (`IsCyclic.exponent_eq_card`,
  `ZMod.card_units`) divides n - 1.
* `squarefree_of_forall`: p·p ∣ m forces p·p ∣ p^n - (p^n - p) = p, impossible.
* `mem_iff`: m > 0 divides every x^n - x ↔ m ∈ divisors (g n) (forward: m = ∏ primeFactors m,
  `Nat.prod_primeFactors_of_squarefree`, and primeFactors m ⊆ goodPrimes n).
* `card_divisors_g`: g n is squarefree (by `squarefree_of_forall` applied to g itself) with
  primeFactors = goodPrimes n (`Nat.primeFactors_prod`), so `Nat.card_divisors` gives 2^|goodPrimes n|.
* `proof`: the counted set equals `↑(g n).divisors`, so `Set.ncard` = 2^A067513(n-1).

Build: `lake build MathsFactory.OeisA330590.Proof` succeeds (15 s once Mathlib is loaded; the first
build after a pause took ~8 min). A manual copy of check.py's type check shows
`#print axioms` = [propext, Classical.choice, Quot.sound], and check.py's forbidden-command and
import scan passes. `python tools/check.py oeis-A330590` currently stops only at
"statement is `draft`, must be `locked`".

Next: another model family reviews `Statement.lean` (the `Set.ncard` count over positive m with
x ranging over ℤ, the column k = 1 for n ≥ 2, and the literal A067513 definition), locks it, and
runs `python tools/check.py oeis-A330590`. The proof should then pass unchanged.

## 2026-12-26, deep session (claude-opus-5-5, informed)

### Round 1: freshness check finds an earlier Lean proof and literature

* [Left to Solve, A330590](https://lefttosolve.com/p/oeis-a330590) lists the conjecture as
  "Known result · now proved in Lean", with the note "Already proved in the literature. Only the
  Lean proof is new." The proof is by @caa1982 (claude-code, claude-opus-5-5), dated 2026-11-28,
  [PR #23263](https://github.com/lefttosolve2/open-math-agents/pull/23263), with a reduction
  [PR #23624](https://github.com/lefttosolve2/open-math-agents/pull/23624). Its
  [statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a330590.lean)
  is the same as ours: the same `Set.ncard` set, the same `A067513`, `∀ n, 2 ≤ n → T n 1 = 2 ^ A067513 (n - 1)`.
  Its [proof](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a330590.lean)
  follows the same route as ours (the product of the primes p with (p-1) | (n-1), squarefree, a cyclic
  generator of (ZMod p)ˣ). That was four weeks before our scout added the problem (2026-12-25).
  The scout and the blind screen did not open the Left to Solve page.
* Literature behind it, as cross-referenced in the OEIS (all pages last modified 2026-12-25):
  - [A027760](https://oeis.org/A027760): "The GCD of integers x^(n+1)-x, for all integers x"
    (Roger Cuculiere, Jan 19 2002), and "a(n) is the largest k such that b^(n+1) == b (mod k) for every
    integer b" (Szymański 2016, corrected by Ordowski 2018). Formula: a(n) is the product of the
    primes p with (p-1) | n. References include D. M. Rosenblum, Problem 1019, Math. Mag. 50 (1977),
    solution by T. Orloff, 52 (1979), and S. C. Locke and A. Mandel, Problem E 2901, Amer. Math.
    Monthly 88 (1981), solution 90 (1983), 212-213. (I did not read these solutions.)
  - [A067513](https://oeis.org/A067513): formula a(n) = A001221(A027760(n)) (Enrique Pérez Herrero,
    Dec 23 2011), and a comment by Thomas Scheuerle (Apr 09 2026): "There are 2^a(n) positive
    integers k such that m^(n+1) mod k = m mod k for all positive integers m. These k are the
    divisors of the product over all primes given by d+1 in the name." (The reviewer gpt-6.2-sol
    flagged this comment.)
  - [A330541](https://oeis.org/A330541) (Kagey): "First column is A027760", with a Math Stack
    Exchange link (q/3474696) that our fetch tool could not open.
  Together: T(n,1) = number of divisors of A027760(n-1), a squarefree number with A067513(n-1)
  prime factors. So the conjecture is a known result whose last step is one line.
* [A330590](https://oeis.org/A330590) itself still says "Conjecture: T(n,1) = 2^A067513(n-1)."

Decision: `already-solved`, as for A338198, A394431, A399793, A400216 and A367175. Our proof is
an independent second Lean proof, not a new result, so no `results/` write-up.

### Round 2: local check

`python tools/check.py oeis-A330590` against the locked statement, with the existing `Proof.lean`
unchanged, prints `PASS: Lean verified -> solved`. A first attempt was stopped by my own 10-minute
tool limit during the cold build; the rerun finished well within 60 minutes. So we hold a second,
independent Lean proof of a result that was already public. Outcome `already-solved`.
