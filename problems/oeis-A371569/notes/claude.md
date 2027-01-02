# oeis-A371569: claude notes

## 2027-01-02 scout probe (claude-opus-5-5, worker claude2)

**Source.** https://oeis.org/A371569 (Robert Israel, Mar 28 2024, 0 references). Exact name:
"Primes p such that for all initial conditions (x(0),x(1),x(2),x(3),x(4)) in [0..p-1]^5 except
[0,0,0,0,0], the 5-step recurrence x(k) = x(k-1) + x(k-2) + x(k-3) + x(k-4) + x(k-5) (mod p) has
the same period, but x^5 - x^4 - x^3 - x^2 - x - 1 is reducible (mod p)." Comment: "In each of
the first 2000 terms, x^5 - x^4 - x^3 - x^2 - x - 1 splits into linear factors (mod p). Are there
any where it does not?" "Period" means minimal period (the linked note says so).

**Freshness (2027-01-02).** OEIS history (revisions #4 to #13, Mar 28-29 2024): the question was
added in #5/#7 and never answered. The linked note (R. Israel, "Linear Recurrences with a Single
Minimal Period", March 27 2024, https://oeis.org/A371569/a371569.pdf, 2 pages, read in full)
proves the criterion below but says nothing about the non-split reducible case.
`tools/freshness.py`: 0 hits. Left to Solve proofs/statements: 404. agentic-conjectures: 404.
aiXiv: no hit. Epoch conjectures.json: not listed. Web search: nothing beyond the OEIS page.

**Computation** (`experiments/oeis-A371569/claude/probe.py`, standard library, ~50 s):
- Brute force over all p^5 - 1 nonzero initial vectors: p = 2 periods {1, 3, 6} (C is not
  squarefree mod 2); p = 3 periods {8, 26, 104} (pattern 2 + 3); p = 5 single period 781 and
  p = 7 single period 2801 (C irreducible in both).
- Distinct-degree factorization of C mod p for odd p < 10^5: patterns 1+4 (2411 primes),
  5 (1876), 2+3 (1660), 1+1+3 (1624), 1+2+2 (1168), 1+1+1+2 (765), split (86), and one prime
  where C has a repeated root. For all 7628 reducible non-split cases the probe checks that the
  linear part divides z^(p-1) - 1 and the higher-degree parts do not, so no single period.

**Informal proof that the answer is "no" (every term has C split into linear factors).**
Notation: over F = Z/p, C(z) = z^5 - z^4 - z^3 - z^2 - z - 1, C(0) = -1 != 0. For a polynomial
f with f(0) != 0 let K(f) be the least k >= 1 with f | z^k - 1.

1. *Each irreducible factor gives a period.* Let f be a monic irreducible factor of C of degree
   d <= 5. The sequence u with u(0) = ... = u(d-2) = 0, u(d-1) = 1 satisfying the recurrence with
   characteristic polynomial f also satisfies the recurrence of C (f | C), so its first five terms
   form a nonzero initial vector v_f. For any k, the shifted sequence u(n+k) - u(n) satisfies the
   f-recurrence; it is identically 0 iff f | z^k - 1 (the annihilator ideal of u in F[z] is a
   nonzero proper ideal containing f, hence equals (f) since f is irreducible). So the minimal
   period of v_f is K(f).
2. *Single period.* If every nonzero initial vector has minimal period T, then K(f) = T for every
   irreducible factor f of C.
3. *Case: C has a root r in F.* Then T = K(z - r) = ord(r), which divides p - 1. Every irreducible
   factor f has K(f) = T | p - 1, so f | z^T - 1 | z^(p-1) - 1 = product of (z - a) over a != 0 in F.
   An irreducible divisor of a product of linear factors is linear, so every irreducible factor of
   C is linear: C splits. (No squarefreeness needed.)
4. *Case: C has no root in F but is reducible.* Then its irreducible factors have degrees >= 2
   summing to 5, so C = g h with deg g = 2 and deg h = 3. A root of g lies in F_(p^2), so
   g | z^(p^2-1) - 1 and T = K(g) divides p^2 - 1 (the set of k with g | z^k - 1 is closed under
   gcd because gcd(z^a - 1, z^b - 1) = z^gcd(a,b) - 1). Likewise T | p^3 - 1. Since
   gcd(p^2 - 1, p^3 - 1) = p^gcd(2,3) - 1 = p - 1, T | p - 1, so g | z^(p-1) - 1, which splits over
   F: contradiction with g irreducible of degree 2.

Hence no prime has a single period with C reducible but not split. This is an informal argument
(standard finite-field facts), not yet verified in Lean.

**Lean outlook.** Statement idea (from scratch, no upstream): the shift
`S v = ![v 1, v 2, v 3, v 4, v 0 + v 1 + v 2 + v 3 + v 4]` on `Fin 5 → ZMod p`; single period
`∃ T, ∀ v ≠ 0, Function.minimalPeriod S v = T`; `Cp := (X^5 - X^4 - X^3 - X^2 - X - 1).map
(Int.castRingHom (ZMod p))`; claim `∀ p, p.Prime → singlePeriod p → ¬ Irreducible Cp →
Cp.Splits (RingHom.id _)`. Proof ingredients: step 1 (period of v_f = K(f)) is the real work;
step 3 uses `FiniteField.roots_X_pow_card_sub_X`-type facts and `Splits.of_dvd`-type lemmas;
step 4 uses that an irreducible g of degree d divides X^(p^d) - X (via `AdjoinRoot g`, a field with
p^d elements, and `FiniteField.pow_card`). Maybe 300+ lines. The first session should write and
get a statement reviewed; the definitions must follow the OEIS name literally (all of [0..p-1]^5
except 0, same minimal period).

**Scores.** obscurity 3 (0 references), small 2 (a short algebraic argument), speed 1 (the Lean
side needs periods of the shift map and finite-field facts that Mathlib has only in pieces),
penalty 0.
