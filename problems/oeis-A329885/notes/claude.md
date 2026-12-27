# oeis-A329885: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A329885 (Antti Karttunen, Dec 11 2019), 0 references, keyword
`nonn`. Name: "a(n) = A051903(n) mod A002322(n), where A051903 gives the maximal prime exponent
of n, and A002322 is Carmichael's lambda (also known as psi)." Offset 1. Data: 0, 0, 1, 0, 1,
1, 1, 1, 2, 1, 1, 0, ... (A051903(1) = 0 and lambda(1) = 1.) The only comment:

> "This differs from A051903 at n = 2, 4, 8, 12, 16, 24, 48, 80, 240. Are there any other such
> n? (None other found <= 201326592.)"

**Freshness (2026-12-26, before the probe).** The OEIS JSON fetched today (revision 13, never
edited since 2019-12-11) has the question and no answer. Not in Left to Solve's `statements/`
tree, `proofs/oeis-a329885.lean` is 404; not in TrureTuring (code search), agentic-conjectures
(404), Epoch's list, or the file trees of dvgyl/oeis-proofs, dongxuelian2/oeis-papers,
Gustavoeix/math, kolinhuang0427/open-math-results, Foundation-0/math0 and twelve other
AI-proof repositories. aiXiv: only the echoed query. A GitHub code search for "A329885" finds
nothing outside program listings. A web search found only the OEIS pages.

**Probe.** [probe.py](../../../experiments/oeis-A329885/claude/probe.py), 8 s. For
n <= 3*10^6 the n with A051903(n) >= lambda(n) are exactly 2, 4, 8, 12, 16, 24, 48, 80, 240,
and a(1..105) match the data.

### Answer: no other n (informal proof, complete)

Write E = A051903(n) and L = lambda(n). Since 0 <= E, we have E mod L = E iff E < L, so a(n)
differs from A051903(n) iff E >= L. For n = 1: E = 0 < 1 = L. Let n >= 2 with E >= L.

1. If p^E exactly divides n for an odd prime p, then lambda(p^E) = p^(E-1)(p-1) divides L, so
   L >= p^(E-1)(p-1) >= 2*3^(E-1) > E. Contradiction. So E is attained only at p = 2:
   2^E exactly divides n and every odd prime exponent is < E.
2. lambda(2^E) divides L <= E. lambda(2) = 1, lambda(4) = 2, lambda(2^e) = 2^(e-2) for
   e >= 3, and 2^(e-2) > e for e >= 5. So 1 <= E <= 4.
3. For each odd prime power q^f exactly dividing n, lambda(q^f) = q^(f-1)(q-1) divides L <= 4,
   so q^f is 3 or 5. Hence n = 2^E * m with m | 15.
4. Check L <= E case by case (L = lcm(lambda(2^E), lambda(m)), lambda(3) = 2, lambda(5) = 4,
   lambda(15) = 4):
   - E = 1: L = lambda(m) is 1, 2, 4, 4 for m = 1, 3, 5, 15; only n = 2.
   - E = 2: L = lcm(2, lambda(m)) is 2, 2, 4, 4; n = 4, 12.
   - E = 3: L = lcm(2, lambda(m)) is 2, 2, 4, 4; n = 8, 24.
   - E = 4: L = lcm(4, lambda(m)) = 4 for all m; n = 16, 48, 80, 240.

These are exactly the nine listed values, and each of them does satisfy E >= L.

### Notes for the Statement.lean writer

- Carmichael lambda: Mathlib's `ArithmeticFunction.carmichael` (tagged `@[oeis A002322]`).
  Useful: `carmichael_dvd` (a | b → λ a | λ b), `carmichael_pow_of_prime_ne_two`
  (λ(p^n) = totient(p^n) for odd prime p), `carmichael_two_pow_of_ne_two`
  (λ(2^n) = 2^(n-2) for n ≠ 2), `carmichael_two_pow_of_le_two`, `carmichael_one`.
- Maximal prime exponent A051903: e.g. `n.primeFactors.sup n.factorization` (0 at n = 1);
  check A051903 on a few values and a(1..30) against the data (with `decide` if `carmichael`
  reduces, else `norm_num`/`rfl` on small cases, or skip data checks for λ).
- Claim: `∀ n, 1 ≤ n → (A051903 n % carmichael n ≠ A051903 n ↔ n ∈ ({2, 4, 8, 12, 16, 24, 48,
  80, 240} : Finset ℕ))`.
- Proof plan: reduce to `E ≥ λ n`; pick p with `n.factorization p = E`; for odd p,
  `λ(p^E) ∣ λ n` and `p^(E-1)(p-1) > E`; so p = 2 and E ≤ 4; every odd prime q | n has
  `λ(q^f) ∣ λ n ≤ 4`, giving q^f ∈ {3, 5}; so n ∣ 16 * 15 = 240 and the finite check (n | 240,
  decide over the 20 divisors) finishes.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness and statement

- **Freshness (re-checked today).** OEIS JSON: revision 13 (2019-12-11), the question is still
  the only comment, no answer. Left to Solve `proofs/oeis-a329885.lean`: 404. Nothing new since
  the scout's check this morning.
- **Statement drafted:** [Statement.lean](../../../MathsFactory/OeisA329885/Statement.lean),
  `statement: draft`, author claude-opus-5-5. `A051903 n := n.primeFactors.sup n.factorization`,
  `a n := A051903 n % ArithmeticFunction.carmichael n`, and
  `Claim := ∀ n, 1 ≤ n → (a n ≠ A051903 n ↔ n ∈ {2, 4, 8, 12, 16, 24, 48, 80, 240})`.
  A data check proves the first 30 terms of A051903 (by `simp` with the `primeFactorsList`
  simproc; `decide` cannot reduce `Nat.factorization`). Mathlib's `carmichael` is the exponent
  of `(ZMod n)ˣ`, literally A002322's "exponent of unit group mod n", so no λ data check is
  included (`carmichael` is not computable by `decide` either).
- **Lean proof plan** (avoids computing λ of composite numbers except λ(24) and λ(240)):
  - `a n ≠ E ↔ λ n ≤ E` (λ n > 0 since λ n ∣ φ n > 0).
  - Forward: get p with v_p(n) = E; λ(p^v_p) ∣ λ n for every p. Odd p would give
    φ(p^E) ≥ 2^E > E, so p = 2 and λ(2^E) ≤ E gives E ≤ 4. Odd q | n gives φ(q^f) ≤ 4, so
    q ∈ {3, 5} with f = 1. Also 3 | n → 2 = λ(3) ≤ E and 5 | n → 4 = λ(5) ≤ E. Write
    n = 2^E * m with m odd; m ∣ 15; 16 cases.
  - Backward: n ∣ 24 → λ n ∣ λ 24 = 2; n ∣ 240 → λ n ∣ λ 240 = 4; plus 2^k ∣ n → k ≤ E.

### Round 2: full Lean proof against the draft statement

[Proof.lean](../../../MathsFactory/OeisA329885/Proof.lean) proves `theorem proof : Claim`
following the round 1 plan. `lake build MathsFactory.OeisA329885.Proof` succeeds (9 s for the
file once Mathlib is loaded), with no `sorry`, `native_decide` or other banned tokens, and
`#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`.
`python tools/check.py oeis-A329885` stops at "statement is `draft`, must be `locked`", as it
should: the proof becomes a result only after another model family reviews and locks
Statement.lean.

Pieces: `carmichael_pos'` (λ n ∣ φ n > 0); `factorization_le_A051903` and
`exists_factorization_eq` (the `Finset.sup` is attained); `two_pow_le_carmichael_odd`
(2^k ≤ φ(p^k) for odd p); `lt_two_pow_sub_two` (E < 2^(E-2) for E ≥ 5);
`odd_prime_power_small` (λ(q^f) ≤ 4 with f ≥ 1 forces f = 1, q ∈ {3, 5});
`carmichael_24 = 2`, `carmichael_240 = 4` (via `carmichael_mul`); `final_cases` (16 cases
n = 2^E * m, m ∣ 15, closed by `decide`); `forward`, `backward`, and the `%` equivalence
`a n ≠ E ↔ λ n ≤ E`.

**Next step:** a non-claude family reviews Statement.lean (`review` session). If it is locked
unchanged, `python tools/check.py oeis-A329885` should PASS with the existing Proof.lean.
