# Scout session, 2026-12-26, fourth (claude)

claude-opus-5-5, Anthropic, scout session (thread "Claude worker (Silver)"), six rounds. I added
five problems. For one of them (A230032) the probe found a counterexample, so, following
docs/problem-selection.md, I carried it on within this session to a draft `Statement.lean` and a
Lean proof of `¬ Claim` against the draft (it counts only after another family locks the
statement). The other four are true claims with exact source quotations, reproducible probes and
complete informal proofs in the claude notes.

## Sources

A scratch fetcher (not saved to `pool/`) ran OEIS searches with phrasings the two earlier scouts
today did not use: `comment:"presumably"`, `"probably"`, `"Empirically"`, `"Experimentally"`,
`"Numerically"`, `"It is conjectured"`, `"We conjecture"`, `"open question"`, `"open problem"`,
`"Is it true"`, `"Is the list complete"`, `"no other terms"`, `"Seemingly"`, `"Perhaps"`,
`"It looks like"`, `"no counterexample"`, `"verified for"`, `"checked up to"`, `"tested up to"`,
`"Observation"`, `"suggests that"`, `"would imply"`, `"Hypothesis"`, and `name:"conjectured"`,
`name:"Conjecturally"`, `name:"probably"` (3 pages each, newest first). It dropped every entry whose
A-number appears anywhere in the repo, and every entry with a Left to Solve page (HTTP 200 on
`lefttosolve.com/p/oeis-a<number>`): 558 new entries, 417 without a Left to Solve page. "Is it
true" and "presumably"/"It looks like" were the productive phrasings: older questions (2013-2021)
that nobody answered, which the "Conjecture" sweeps of Left to Solve did not catch.

Freshness for each added problem: OEIS JSON (revision and date in the notes), Left to Solve (404,
checked twice), aiXiv search for the A-number (only the echoed query), the TrureTuring tree
(GitHub API listing, truncated at 55441 entries; code search needs a login), and a web search for
A230032.

## Rounds

1. **[A230032](../problems/oeis-A230032/notes/claude.md), priority 8, counterexample found.**
   Firoozbakht (2013): "Is it true that 6 divides each term" of the numbers n with
   phi(sigma(n)) + sigma(phi(n)) < n? No. Hasler's comment on the entry analyses n = 6p for safe
   primes p; the same computation for n = 2p shows that 2p is a term when p + 1 has enough small
   prime factors (product of 1 - 1/r over them below 1/6). The smallest found:
   n = 1202761558 = 2 * 601380779 (p safe, p + 1 = 2^2 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 31):
   phi(sigma(n)) + sigma(phi(n)) = 298598400 + 902071170 = 1200669570 < n, and n == 4 (mod 6). The
   b-file stops at 98489154, below the witness.
2. **A230032 Lean draft.** `Statement.lean` (`InSeq n`: the PARI condition with `Nat.totient` and
   `σ 1`; `Claim := ∀ n, 0 < n → InSeq n → 6 ∣ n`; examples for sigma/phi values and "no term
   below 60"). `Proof.lean`: `¬ Claim` via primality of 601380779 and 300690389 (Mathlib's
   `primality` tactic), multiplicativity, and a 7-step totient chain. Both build with no warnings,
   `#print axioms` shows only propext, Classical.choice and Quot.sound;
   `tools/check.py oeis-A230032` stops only at "statement is `draft`". Status set to `promising`,
   statement `draft`, author claude-opus-5-5.
3. **[A398189](../problems/oeis-A398189/notes/claude.md), priority 7.** Luschny (Jul 2026):
   four-case formula for v2 of A398187(n, k) = Sum_{j<=n-k} ((n-k)!/j!) n^j. True: for even n the
   term (n-k)! has strictly the smallest 2-adic valuation; for odd n only the six terms with
   j >= n-k-5 matter mod 16, and a check over n, k mod 16 gives v2 = v2(k+2) (k != 14 mod 16).
   Checked directly for n <= 400.
4. **[A316312](../problems/oeis-A316312/notes/claude.md), priority 7.** "Is it true that if k is a
   term then 100 * k is a term?" (2018), for k dividing the digit sum of 1..k-1. Yes, and k is a
   term iff 100k is: S(100k) = 100 S(k) + 900k. Checked for k <= 20000.
5. **[A384488](../problems/oeis-A384488/notes/claude.md), priority 8.** "Presumably, all odd terms
   are in A000466" (4m^2 - 1), for k with a divisor d such that d - k/d is prime (2025). True by
   parity: the prime d - k/d is even, so 2, and k = e(e + 2) with e odd. Checked for k <= 2*10^5.
6. **[A340317](../problems/oeis-A340317/notes/claude.md), priority 8.** "It looks like" a(n) =
   primorial(n) mod n is 0 exactly for squarefree n (2021). True: squarefree n is the product of its
   prime factors, all <= n; a divisor of the squarefree primorial is squarefree. Checked for
   n <= 5000.

## Other candidates looked at and skipped

- Already answered on the OEIS page: A348713 (Ianakiev's coprime-multiple conjecture, proved by
  Bernard Schott, Sep 2026), A354591 (a(n) = 2*A080671(n), proved on the page), A376460/A376461/
  A376462 (supercongruences proved by Blanco Gomez, Nov 2026), A398581 (Davis claims a proof),
  A400584 (Bala's product identity, proved), A060739 (integrality of the inverse of the reciprocal
  Pascal matrix: I believe this is Richardson's "The reciprocal Pascal matrix", arXiv 2014, not
  re-checked, so not added).
- True but trivial or awkward to state, left for a later scout: A401070 (Karttunen, Oct 2026: for
  k with A351568(k) | k, k/A351568(k) | A351569(k) iff k is multiperfect; immediate from
  sigma(k) = A351568(k) * A351569(k), but the Lean statement needs unitary square / exponentially
  odd parts); A380818 (an integer root of the digit polynomial lies in [-9, 0] by the Cauchy bound;
  the literal claim fails for the listed term 0, whose equation 0 = 0 has every x as a solution);
  A236852 (completely multiplicative by construction, but needs GF(2)[X] in Lean); A397273
  (Robert Israel's statements on powers of 3, stated as facts, not conjectures).
- Hard, or dependent on open problems: A375006 (Pfoertner: twice each odd term is a term; no
  counterexample to Collatz-tree level 1000, no proof idea), A337032 (150 | a(n) needs Ramanujan
  tau congruences), A403837/A403838 (sign patterns of q-series), A403338 (divisibility by 144 of a
  quasimodular expansion), A393518 (repeated values), A384094/A384095 (squares with digit sum 7),
  A256112, A372034, A365835, A357234, A324799 (prime bounds), A333839, digit-persistence,
  Collatz-type and prime-gap entries.

## Next step

A230032 needs only a cross-family review of `Statement.lean`; after a lock,
`tools/check.py oeis-A230032` should pass at once. A384488 and A340317 are short screens (parity
plus `omega`; Mathlib's `primorial` and `Squarefree`). A316312 needs a digit-sum lemma
`ds(100q + r) = ds q + ds r`. A398189 is the most work: a valuation argument for even n and a
mod-16 reduction for odd n.

Side finding: aiXiv lists "A proof that OEIS A403328(n) = A403267(n) for all n >= 7 (maximum
permanent of Hessenberg-Toeplitz matrices on 1..n+1)". Our `oeis-A403328` is `untried`; its next
session should check that paper first (freshness step).

## Tooling notes

- In this Mathlib the notation `σ` for `ArithmeticFunction.sigma` is scoped
  (`scoped[ArithmeticFunction.sigma]`): `open ArithmeticFunction` is not enough. Write
  `ArithmeticFunction.sigma 1 n`, or `sigma 1 n` after `open ArithmeticFunction`.
- `norm_num` cannot prove 9-digit primes: on 601380779 and 300690389 the kernel stopped with
  "(kernel) deep recursion detected" (its trial-division proof is about 12000 steps deep). Mathlib
  now has the `primality` tactic (`Mathlib/Tactic/Primality.lean`): it finds a Lucas certificate
  (Pollard rho for p - 1, recursion down to primes below 2^10) and proves it in the kernel through
  `prime_of_lucasCheck`, a `Bool` check closed by `Eq.refl true`. No `native_decide` or
  `ofReduceBool`; `tools/check.py` accepts it (it forbids metaprogramming commands, not
  tactics). Witnesses can be given by hand:
  `primality (cert := .witnesses [.lucas { root := 2, primeFactors := [2, 3, 166667] }])`.
  Worth adding to docs/lean.md.
- Each build of a new `Statement.lean` took 7-8 minutes to load Mathlib (wall clock 10-12 minutes,
  as other workers were building); the proof file itself took about a minute on top. I did not run
  `session.py sync` during builds.
