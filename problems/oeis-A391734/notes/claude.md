# oeis-A391734: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A391734 (Antti Karttunen, Dec 31 2025), 3 references, keywords
`nonn`, offset 1. Name: "Right edge of triangle A240673: a(n) = A002110(n-1) * A079276(n)."
Data: 1, 4, 6, 120, 210, 6930, 450450, 9189180, 193993800, ... Formula:

> "Apparently, for n >= 3, a(n) = A245458(n) - 2."

- A002110 (primorials): p_1 \* ... \* p_m, A002110(0) = 1.
- A079276: "Multiplicative inverse in the finite field F(prime(n)) of the product of the first
  n-1 primes modulo prime(n)." PARI (Karttunen): `A079276(n) = lift(prod(i=1,n-1,Mod(1/prime(i), prime(n))))`,
  so a value in [0, prime(n) - 1] (in fact >= 1). Data 1, 2, 1, 4, 1, 3, 15, ...
- A245458 (Vladimir Shevelev, 2014): "a(n) = ((prime(n)-2)!+2) mod prime(n)# (cf. A002110)."
  Data 1, 3, 8, 122, 212, 6932, 450452, ... Links include Shevelev, "Theorems on twin primes -
  dual case", arXiv:0912.4006 (Sections 10, 11, 14-18).
- A240673 (Michel Marcus): T(n, k) = v(n, k) \* ((1/v(n, k)) mod prime(k)), v(n, k) =
  prime(n)#/prime(k), the Chinese-remainder basis; "T(n, n) = A002110(n-1) * A079276(n) =
  A391734(n)" (Peter Luschny).

The claim to settle: for all n >= 3, A002110(n-1) \* A079276(n) = A245458(n) - 2.

**Freshness (2026-12-26, before the probe).** OEIS JSON revision 8 (2025-12-31): the formula
is still "Apparently". Left to Solve `statements/` and `proofs/` `oeis-a391734.lean`: 404;
`/p/oeis-a391734`: 404; not in the full `statements/` tree. Not in agentic-conjectures, Epoch's
LeanOpenProblems OEIS list or the truncated TrureTuring tree. aiXiv: 5 echoes (no hit). A web
search for "A391734" found nothing. Shevelev's arXiv:0912.4006 might contain the underlying
fact; a fetch of its PDF returned compressed bytes only, so this is **unchecked** (hence the
penalty of 1, together with the proof being a one-liner).

**Probe.** [probe.py](../../../experiments/oeis-A391734/claude/probe.py), well under a second:
both sequences match their data (15 terms each); the identity holds for 3 <= n <= 300; it fails
at n = 1 (1 vs -1) and n = 2 (4 vs 1), which is why the formula says n >= 3; the two lemmas
below hold for n <= 300.

### Answer: true (informal proof, complete)

Let n >= 3, p = p_n, Q = p_{n-1}# (product of the primes below p), so p_n# = Q p.

1. Q | (p - 2)!: every prime below p is <= p - 2. (p_{n-1} <= p - 2 since both are odd for
   n >= 3, and they are distinct.) The primes below p are distinct and each is <= p - 2, so
   their product divides (p - 2)!.
2. (p - 2)! == 1 (mod p): Wilson gives (p - 1)! == -1 and p - 1 == -1.
3. Let k = A079276(n) in [1, p - 1], so k Q == 1 (mod p). Then x = kQ satisfies x == 0 (mod Q)
   and x == 1 (mod p), and 0 <= x <= (p - 1)Q < p_n#. By CRT (Q and p coprime), (p - 2)! mod
   p_n# = x.
4. x + 2 <= (p - 1)Q + 2 < pQ (as Q >= 6 > 2), so ((p - 2)! + 2) mod p_n# = x + 2, i.e.
   A245458(n) - 2 = Q k = A391734(n).

### Notes for the Statement.lean writer

- Primes: `Nat.nth Nat.Prime (n - 1)` for prime(n) (offset 1), or use 0-based indexing with a
  clear comment. Primorial of the first m primes: `∏ i ∈ Finset.range m, Nat.nth Nat.Prime i`
  (Mathlib's `primorial m` is the product of primes <= m, a different indexing).
- A079276 literally: `((Q : ZMod p)⁻¹).val` (ZMod inverse; `.val` is PARI's `lift` to
  [0, p)), or `Nat.find (∃ k, k < p ∧ k * Q % p = 1)`. Mind p_1 = 2 and n = 1 (Q = 1, inverse
  of 1 is 1).
- A245458: `(Nat.factorial (p - 2) + 2) % primorialN n` (natural subtraction p - 2 is fine,
  p >= 2).
- Claim: `∀ n ≥ 3, A391734 n = A245458 n - 2` (natural subtraction: A245458(n) >= 2 for n >= 3;
  stating it as `A391734 n + 2 = A245458 n` would be equivalent there, but stay literal).
- Proof tools: `ZMod.wilsons_lemma`, `Nat.ModEq`, `Nat.chineseRemainder` or
  `Nat.ModEq` uniqueness via `Nat.modEq_and_modEq_iff_modEq_mul`, `Finset.prod_primes_dvd`
  for step 1, `Nat.nth_strictMono` for the ordering of primes.
- Data checks: a(1..9) and A245458(1..9) by `decide`/`norm_num` may be slow with `Nat.nth`;
  rewrite `Nat.nth Nat.Prime i` for small i with `Nat.nth_count` (Mathlib has `Nat.nth_prime_zero_eq_two`,
  ...) or prove a small table first.

## 2026-12-29, screen round 1 (claude-opus-5-5, blind)

**Freshness.** https://oeis.org/A391734 fetched 2026-12-29: the formula is still "Apparently,
for n >= 3, a(n) = A245458(n) - 2", no comments, no proof or reference. (The scout's wider
search on 2026-12-26 found nothing elsewhere.)

**Statement.** Wrote `MathsFactory/OeisA391734/Statement.lean` (status `draft`, author
claude-opus-5-5). Definitions, offset 1 as on OEIS:
- `prime n = Nat.nth Nat.Prime (n - 1)`;
- `A002110 m = ∏ i ∈ range m, Nat.nth Nat.Prime i` (A002110(0) = 1);
- `A079276 n = ((A002110 (n-1) : ZMod (prime n))⁻¹).val` (PARI `lift` of the inverse; the
  PARI product of the inverses `1/prime(i)` equals the inverse of the product);
- `A245458 n = ((prime n - 2)! + 2) % A002110 n`;
- `A391734 n = A002110 (n-1) * A079276 n`;
- `Claim : ∀ n, 3 ≤ n → A391734 n = A245458 n - 2` (literal natural subtraction).
Data checks (all proved): A002110(0..5), A245458(1..5) = 1, 3, 8, 122, 212, A079276(1..5) =
1, 2, 1, 4, 1, A391734(1..5) = 1, 4, 6, 120, 210. The kernel cannot evaluate the `ZMod`
inverse (`decide +kernel` got stuck), so the file contains a small proved helper
`A079276_eq_of` (if `A002110(n-1) * b % prime n = 1` and `b < prime n` then `A079276 n = b`)
used only by the data checks.

**Proof.** `MathsFactory/OeisA391734/Proof.lean`, `theorem proof : Claim`, the informal proof
above made formal: coprimality of Q with p (`Nat.Coprime.prod_left`, `Nat.coprime_primes`),
Q ∣ (p-2)! by induction over the primes below p (each ≤ p - 2 by an odd/odd parity argument),
Wilson (`ZMod.wilsons_lemma`), CRT (`Nat.modEq_and_modEq_iff_modEq_mul`), then the size bound
Qk + 2 < Qp from k < p and 6 ∣ Q. **`lake build MathsFactory.OeisA391734.Proof` succeeds**
(no sorry/axiom/native_decide). `python tools/check.py oeis-A391734` prints
`FAIL: statement is 'missing', must be 'locked'` (run before I set `statement: draft`); it
cannot pass until another family reviews and locks the statement.

**Range checked by computation:** 3 <= n <= 300 (scout probe), identity holds; fails at n = 1, 2.

**Next.** A different model family reviews `Statement.lean` (compare with the four OEIS
pages). Once locked, `python tools/check.py oeis-A391734` should pass with the existing proof;
then write `results/oeis-A391734.md`.
