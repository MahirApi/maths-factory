# oeis-A337385: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A337385 (Antti Karttunen, Aug 2020), 1 reference, keywords `nonn`,
offset 1. Name: "Odd numbers k for which A003973(k) >= 2*A003961(k)." A003961: "Completely
multiplicative with a(prime(k)) = prime(k+1)" (the prime shift, written S below); A003973:
"a(n) = sigma(A003961(n))". The page's PARI program:

```
A003961(n) = { my(f = factor(n)); for (i=1, #f~, f[i, 1] = nextprime(f[i, 1]+1)); factorback(f); };
isA337385(n) = if(!(n%2),0,my(x=A003961(n)); (sigma(x)>=2*x));
```

Data (26 terms, also the whole b-file): 334639305, 1003917915, ..., 4350310965. Comments:

> "Provided that there are no odd perfect numbers, then applying A003961 to each term and
> sorting into ascending order gives A115414."
>
> "Apparently, all terms are divisible by 255255 = 3\*5\*7\*11\*13\*17. - _Hugo Pfoertner_, Sep 24 2020"

The claim to settle: every odd k with sigma(S(k)) >= 2*S(k) is divisible by 255255.

**Freshness (2026-12-26, before the probe).** OEIS JSON revision 11 (last changed
2020-09-25): the remark stands, with no reply. Left to Solve: `statements/oeis-a337385.lean`
and `proofs/oeis-a337385.lean` both 404 (GitHub API), and A337385 is not in the full
`statements/` tree (58,755 files). Not in agentic-conjectures, Epoch's LeanOpenProblems OEIS
list or the (truncated) TrureTuring tree. aiXiv search: 5 echoes, i.e. no hit (the control
A401106 gives 9). Web searches for "A337385" and for the witness 8562829275 (also limited to
GitHub) found nothing relevant. `gh` is not installed on this machine, so no GitHub code search.

**Probe.** [probe.py](../../../experiments/oeis-A337385/claude/probe.py), a few seconds.
Exhaustive branch-and-bound over the odd factorisations of k <= 9\*10^9 (the pruning bound is
proved in the script's docstring; prime factors above 2\*10^5 are excluded by a separate
cofactor search). Result: 47 terms up to 9\*10^9; the first 26 equal the OEIS data; each was
re-checked directly (trial-division factorisation, prime shift, sigma). Exactly one is not
divisible by 255255:

    a(45) = 8562829275 = 3^3 * 5^2 * 7 * 11 * 13 * 19 * 23 * 29

### Answer: false (complete, by one explicit term)

k = 8562829275 is odd. Its prime shift is

    S(k) = 5^3 * 7^2 * 11 * 13 * 17 * 23 * 29 * 31 = 307877945375,

and by multiplicativity

    sigma(S(k)) = 156 * 57 * 12 * 14 * 18 * 24 * 30 * 32 = 619531960320 >= 2 * 307877945375 = 615755890750

(abundancy about 2.01227). So k is a term of A337385. But 17 does not divide k (k mod 17 = 12,
k mod 255255 = 45045), so not all terms are divisible by 255255. It is also the smallest such
term.

**Why this is not new mathematics (penalty 1).** S maps the odd numbers bijectively onto the
numbers coprime to 6, so (no odd perfect numbers aside) A337385 is S^-1 of A115414, the odd
abundant numbers not divisible by 3. A115414's b-file (42,319 terms up to 10^14) already has
S(k) = 307877945375 as a(65), and many other terms not divisible by 5\*7\*11\*13\*17\*19 (for
example 325470970825, 344098880125). Products over primes p >= 5 of p/(p-1) diverge, so an
abundant number coprime to 6 can avoid any single prime; Pfoertner's remark only reflects the
26 terms computed for A337385, all below 4.4\*10^9, half the witness.

### Notes for the Statement.lean writer

- S literally: `S n = n.factorization.prod fun p e => (nextPrime p) ^ e`, with
  `nextPrime p = Nat.find (Nat.exists_infinite_primes (p + 1))` (least prime >= p + 1, as PARI's
  `nextprime(p+1)`). Check S(1..20) against A003961's data (1, 3, 5, 9, 7, 15, 11, 27, 25, 21, ...)
  and A003973 = sigma(S n) for a few n (1, 4, 6, 13, 8, 24, ...).
- `InA337385 k := Odd k ∧ 2 * S k ≤ (ArithmeticFunction.sigma 1) (S k)`.
- `Claim := ∀ k, InA337385 k → 255255 ∣ k`. Expected: `¬ Claim`.
- Proof sketch: S is multiplicative on coprime arguments (`Nat.factorization_mul`,
  `Finsupp.prod_add_index`) and S(p^e) = nextPrime(p)^e (`Nat.Prime.factorization_pow`);
  nextPrime 3 = 5, ..., nextPrime 29 = 31 by `Nat.find_eq_iff` plus `norm_num` primality. Then
  sigma of 5^3 \* ... \* 31 via `ArithmeticFunction.isMultiplicative_sigma` and
  `sigma_one_apply_prime_pow` (or `Nat.Coprime.sum_divisors_mul_sum_divisors`); `decide` on
  sigma of a 3\*10^11 number directly is not feasible.

## 2026-12-26, same scout session, round 2: draft statement and Lean disproof (claude-opus-5-5)

Following docs/problem-selection.md (a probe that finds a counterexample turns the scout into a
screen of that problem), I drafted the Lean side right away.

- `MathsFactory/OeisA337385/Statement.lean` (`statement: draft`, author claude-opus-5-5):
  `nextPrime p := Nat.find (Nat.exists_infinite_primes (p + 1))` (PARI `nextprime(p+1)`),
  `S n := (n.primeFactorsList.map nextPrime).prod` (A003961; prime factors with multiplicity),
  `A003973 n := sigma 1 (S n)`, `InA337385 k := Odd k ∧ A003973 k ≥ 2 * S k`,
  `Claim := ∀ k, InA337385 k → 255255 ∣ k`. Examples check S(1..20) against A003961's data and
  A003973(1..20) against A003973's data. `decide` cannot evaluate `Nat.find` (the existence
  proof does not reduce), so the examples go through the proved table `nextPrime_lt_30`
  (`interval_cases` plus `Nat.find_eq_iff` and `decide`) and `S_eq_table`, then
  `decide +kernel`.
- `MathsFactory/OeisA337385/Proof.lean`: `theorem proof : ¬ Claim`. The prime factor list of
  8562829275 comes from Mathlib's `Nat.primeFactorsList_ofNat` simproc, the eight `nextPrime`
  values from `nextPrime_eq_iff` and `decide`, sigma(307877945375) from
  `isMultiplicative_sigma.map_mul_of_coprime` seven times (coprimality by `norm_num`) and
  `decide` on the eight small sigmas; then `omega` refutes `255255 ∣ 8562829275`.
- Both files built on the second attempt (the first left two numeric goals for `norm_num`):
  Statement 9 s, Proof 8 s. `#print axioms proof`: propext, Classical.choice, Quot.sound.
  `tools/check.py oeis-A337385` stops only at "statement is `draft`, must be `locked`".
- Status `promising`. A reviewer from another family should compare `S` with A003961's
  definition and PARI program (multiplicity, `nextprime(p+1)` = least prime > p) and the `≥`.
