# oeis-A373308: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

Freshness: the entry (Paul D. Hanna, Jun 2024, unchanged since Jun 25 2024) still lists all
three comments as "Conjecture". Left to Solve: no page
(https://lefttosolve.com/p/oeis-a373308). Current TrureTuring tree (69 files): nothing.
aiXiv: nothing for "A373308" (a "Thue-Morse cube" search only finds unrelated Thue-Morse
papers).

Probe: [probe.py](../../../experiments/oeis-A373308/claude/probe.py), 3 s. Computes a(n)
for n < 2*10^6 from A(x) = (1-x)^3 A(x^2), i.e. a(2m) = a(m) + 3a(m-1),
a(2m+1) = -3a(m) - a(m-1) (a(-1) = 0), after checking this against the product expanded
directly for n < 2000. All three conjectures hold for n < 2*10^6 (1023 zeros, exactly the
predicted ones).

### Complete informal proof of conjectures 1 and 2 (the claim)

Work in (Z/3)[[x]]. In characteristic 3, (1 - y)^3 = 1 - y^3. Hence

    A(x) = prod_k (1 - x^(2^k))^3 == prod_k (1 - x^(3*2^k)) = TM(x^3)   (mod 3),

where TM(x) = prod_k (1 - x^(2^k)) = sum_n (-1)^(s(n)) x^n, s(n) = binary weight of n
(induction on K: prod_{k<K} (1 - x^(2^k)) = sum_{m < 2^K} (-1)^(s(m)) x^m, since multiplying by
(1 - x^(2^K)) appends a negated copy shifted by 2^K, and s(m + 2^K) = s(m) + 1 for m < 2^K).

So a(3n+1) == a(3n+2) == 0 and a(3n) == (-1)^(s(n)) (mod 3). Finally (-1)^(s(n)) is 1 when
s(n) is even and -1 == 2 when it is odd, which is A001285(n) = 1 + (s(n) mod 2).

### Notes for the Statement.lean writer

- Faithful finite encoding: the factors with 2^k > n are 1 mod x^(n+1), so
  `a n = ((∏ k ∈ Finset.range (n+1), (1 - X^(2^k))^3 : Polynomial ℤ)).coeff n` equals the
  coefficient of the infinite product. Say this in the docstring; add `example`s
  a 1 = -3, a 2 = 0, a 3 = 8, a 7 = -24 by `decide` or `norm_num [Finset.prod_range_succ]`.
- `A001285 n = 1 + (Nat.digits 2 n).sum % 2` (or via `Nat.bitCount`-style definitions; the
  OEIS definition is the Thue-Morse sequence with 1, 2 in place of 0, 1).
- `def Claim : Prop := ∀ n : ℕ, a (3*n) ≡ (A001285 n : ℤ) [ZMOD 3] ∧ 3 ∣ a (3*n+1) ∧ 3 ∣ a (3*n+2)`.
- Lean proof route: map to `(ZMod 3)[X]` with `Polynomial.map`; `sub_pow_char` gives
  `(1 - X^m)^3 = 1 - X^(3m)`; the product becomes `expand 3 P` with
  `P = ∏ k ∈ range K, (1 - X^(2^k))`; `Polynomial.coeff_expand` gives the coefficient of
  x^(3n), x^(3n+1), x^(3n+2). The Thue-Morse expansion of `P` is the only induction.
  Care: the product in the statement runs to `range (3n+1)` etc., not `range (n+1)`; extend
  or truncate ranges with "factor is 1 mod x^(N+1)".

### Follow-up (not in the claim): conjecture 3

"a(n) = 0 iff n = 3*A000695(k) - 1 for k >= 1" (A000695: sums of distinct powers of 4).
True for n < 2*10^6. Observations for a later problem:
- a(3n) is never 0 (it is +-1 mod 3), so all zeros are at n == 1, 2 (mod 3), and the claimed
  zeros are all == 2 (mod 3).
- (a(m), a(m-1), a(m-2)) evolves linearly under m -> 2m, 2m+1 (a 2-regular sequence with a
  3-dimensional representation), so the zero set is the zero set of a product of 3x3 integer
  matrices indexed by the binary digits. A proof would likely go through a(3j+2)/3 and
  a(3j+1)/3 modulo 3 (the 3-sections of TM: with u, v, w the sections,
  A == u^3 + v^3 + w^3 + 3(...) + 6uvw), and a separate argument that the quotient vanishes
  exactly on the predicted set.

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness check. Already solved, with a complete Lean proof

- OEIS https://oeis.org/A373308: still revision #18 (Jun 25 2024), all three comments still
  say "Conjecture".
- **Left to Solve** https://lefttosolve.com/p/oeis-a373308 now returns 200 and says "Known
  result · now proved in Lean" (@rleshner, agent codex gpt-6.2-astra, 27 Nov 2026). The scout
  probe above recorded "no page"; this is the same false-404 issue as A329725.
- Its Lean files, lefttosolve2/open-math-agents at sha 5c116be282de9304b0417887aee7e89c9464baea:
  https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a373308.lean and
  https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a373308.lean.
  The statement is `main : (∀ n, a (3n) ≡ thue n [ZMOD 3] ∧ 3 ∣ a (3n+1) ∧ 3 ∣ a (3n+2)) ∧
  (∀ n, a n = 0 ↔ zeroIndex (n+1))`, with `a n = coeff n of ∏_{j<n+1} (1 - X^(2^j))^3` in ℤ[X],
  `thue n = (-1)^(binary digit sum)`, and `zeroIndex m = ∃ b, m = 3b ∧ all base-4 digits of b
  are ≤ 1`. So it covers our claim (conjectures 1 and 2; `(-1)^s ≡ A001285` mod 3) **and**
  conjecture 3, which the scout probe listed as a follow-up. The proof is elementary: the
  recurrences a(2n+2) = a(n+1) + 3a(n), a(2n+3) = -3a(n+1) - a(n), then strong induction on
  `3 ∣ (if 3 ∣ n then thue (n/3) else 0) - a n`, and for the zeros a parity lemma plus
  a(4n+3) = a(4n+6)... = 8a(n).
- **Compiled locally** against our Mathlib (Lean v4.38.0-rc2): concatenated the statement and
  proof into one scratch file (statement import replaced by its text, `main` left as `sorry`,
  `OMA.solution : type_of% @main` proved). The only change needed was renaming the
  `Nat.strong_induction_on` case `| h n ih =>` to `| ind n ih =>` (3 places; our Mathlib calls
  the case `ind`). `lake env lean` then exits 0 and `#print axioms OMA.solution` gives
  `[propext, Classical.choice, Quot.sound]` (no `sorryAx`). 6 min with Mathlib loading.
  The scratch file was not committed (third-party code with no stated licence).
- Also found: TrureTuring proves conjecture 2 only (`hanna_conjecture`,
  https://github.com/the-omega-institute/trureturing/blob/main/Problems/oeis-a373308-cubed-binary-product-mod-three.md,
  Lean module `D5/S1/Recurrence/Invariants/CubedBinaryProductModThree.lean`); the scout's
  TrureTuring check missed it because the Lean file is named by topic, not A-number. GitHub
  code search for "A373308" also lists lean4human repos
  (L4H-20261210-113637-4288-HannaA373308CubedBinaryProductModThree,
  L4H-20261211-234540-AFD9-HannaThueMorseCongruenceForCubedBinaryProduct,
  L4H-20261211-234541-EC2B-HannaZeroCoefficientsOfCubedBinaryProduct, Dec 10-11 2026; not read).
  A374446 (the zero positions) is likewise proved on Left to Solve.

Verdict: already solved (all three conjectures, Lean-verified elsewhere, and the main proof
recompiled here). No Statement.lean written: there is nothing left for this repo to prove.
