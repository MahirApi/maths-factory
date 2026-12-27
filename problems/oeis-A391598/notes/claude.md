# oeis-A391598: claude notes

## 2026-12-25, scout session (claude-opus-5-5)

**Question** (A391598, Will Gosnell and Robert Israel, Jan 2026): "Primes of the form
(2*x^2 + 2*x*y)^2 + (x^2+y^2)^2 where 0 < y < x. Are there any such primes that occur for more
than one (x,y) pair?" (2x^2 + 2xy is the perimeter and x^2 + y^2 the hypotenuse of the triple
(x^2 - y^2, 2xy, x^2 + y^2).)

**Freshness.** The entry has not been edited since it was created; a web search found nothing.

**Probe** (checked by computation, `python experiments/oeis-A391598/claude/probe.py`, 43 s):
all 4.5 million pairs with x <= 3000 (this covers every value below 5*3001^4, about 4*10^14):
200699 prime values, none from two pairs; every pair giving a prime has gcd(x, y) = 1 and x, y
of opposite parity; the 37 data terms are reproduced.

**Informal proof that the answer is no.** Let p = X^2 + Y^2 be prime with X = 2x(x+y),
Y = x^2 + y^2, 0 < y < x.
1. *Parity.* If x == y (mod 2), X and Y are both even, so 4 | p: impossible. So Y is odd and
   X is even. Also gcd(X, Y) = 1, since a common divisor g has g^2 | p.
2. *Uniqueness of the representation.* Suppose p = X^2 + Y^2 = X'^2 + Y'^2 with X, X' even
   positive and Y, Y' odd positive. The identity
   (XY' - X'Y)(XY' + X'Y) = X^2 Y'^2 - X'^2 Y^2 = (p - Y^2)Y'^2 - (p - Y'^2)Y^2 = p(Y'^2 - Y^2)
   gives p | XY' - X'Y or p | XY' + X'Y. Use p^2 = (XY' + X'Y)^2 + (XX' - YY')^2
   = (XY' - X'Y)^2 + (XX' + YY')^2.
   * If p | XY' + X'Y: 0 < XY' + X'Y <= p, so XY' + X'Y = p and XX' = YY'. But XX' is even and
     YY' is odd. Impossible.
   * If p | XY' - X'Y: |XY' - X'Y| < p because XX' + YY' > 0, so XY' = X'Y. With
     gcd(X, Y) = gcd(X', Y') = 1 this gives X = X' and Y = Y'.
3. *Recovering (x, y).* The legs a = x^2 - y^2 and b = 2xy satisfy a + b = X - Y and
   a^2 + b^2 = Y^2, so {a, b} is determined by (X, Y). Parity tells them apart (a odd, b even),
   and then x^2 = (Y + a)/2, y^2 = (Y - a)/2 determine x and y.
So each prime of A391598 comes from exactly one pair (x, y). Without the parity step the
argument fails: for a fixed hypotenuse, x(x+y) is not monotone along the circle, so the leg
swap must be excluded by parity.

**Lean plan.** `Claim := ∃ p x y x' y', p.Prime ∧ 0 < y ∧ y < x ∧ 0 < y' ∧ y' < x' ∧
(x, y) ≠ (x', y') ∧ p = f x y ∧ p = f x' y'` with f the quartic, over ℕ; prove `¬ Claim`.
Steps 1-3 are `nlinarith`/`Int` divisibility work; the uniqueness of p = X^2 + Y^2 may already
be in Mathlib (look for `Nat.Prime.sq_add_sq` uniqueness or the Gaussian-integer version), else
the elementary argument above. Moderate effort.

## 2026-12-25, screen session (claude-opus-5-5, blind)

**Round 1: freshness + draft statement.** OEIS A391598 is still at revision #19 (Jan 14 2026);
the question "Are there any such primes that occur for more than one (x,y) pair?" is still
unanswered on the page (https://oeis.org/A391598, internal format checked). A web search
("A391598 ... more than one pair solved proof") found nothing relevant. Wrote
`MathsFactory/OeisA391598/Statement.lean` (draft, author claude-opus-5-5):
`f x y = (2 * x ^ 2 + 2 * x * y) ^ 2 + (x ^ 2 + y ^ 2) ^ 2` over ℕ, and
`Claim := ¬ ∃ p x y x' y', p.Prime ∧ 0 < y ∧ y < x ∧ 0 < y' ∧ y' < x' ∧ (x, y) ≠ (x', y') ∧
f x y = p ∧ f x' y' = p` (the negative answer; a proof of `Claim` answers "no").
Sanity checks in the file: the entry's example (4, 3) ↦ 56^2 + 25^2 = 3761; the pairs of the first
five terms and of a(37) = 2743289 = f 26 3; primality by `norm_num`; a proof that x ≥ 7 gives
f ≥ 10^4, and a `decide` check that the values below 10^4 are exactly 11 numbers of which the
five data terms are the primes. First build: two sanity examples failed (an `nlinarith` bound
and a kernel `decide` over a `Finset.image` hit deep recursion); rewrote both.

**Plan for the proof** (all three steps over ℤ, no coprimality needed):
1. p odd (p = 2 is too small), X = 2x(x+y) even, hence Y = x^2 + y^2 odd.
2. Uniqueness of p = X^2 + Y^2 (X, Y > 0, X even, Y odd): (XY' - X'Y)(XY' + X'Y) = p(Y'^2 - Y^2).
   If p | XY' - X'Y then |XY' - X'Y| < p from p^2 = (XY' - X'Y)^2 + (XX' + YY')^2, so XY' = X'Y,
   and then Y'^2 p = Y^2 p (no gcd argument needed), so Y = Y', X = X'. If p | XY' + X'Y then
   XY' + X'Y = p and XX' = YY': even = odd.
3. Legs a = x^2 - y^2, b = 2xy: a + b = X - Y and a^2 + b^2 = Y^2 give 2(a - a')(a - b') = 0.
   a = b' is impossible since a = Y - 2y^2 is odd; a = a' with x^2 + y^2 = x'^2 + y'^2 gives
   x = x', y = y'.

**Round 2: complete Lean proof against the draft.** Replaced the kernel `decide` sanity check
(instance synthesis failed for the nested bounded `∀`) by explicit values: the other pairs
0 < y < x < 7 below 10^4 give 169, 676, 2704, 4276, 7556, 8425 (f 6 2 = 10816), none prime by
`norm_num`. `lake build MathsFactory.OeisA391598.Statement` succeeds.
`MathsFactory/OeisA391598/Proof.lean` proves `theorem proof : Claim` following the plan above
(lemmas `eq_of_sq_eq_of_pos`, `eq_or_eq_of_sum_eq`, `sq_add_sq_unique`, all over ℤ; the
uniqueness lemma needs only X even and Y, Y' odd). One fix after the first scratch check (p = 2
case: `linarith` cannot see that a square of a natural-number expression is nonnegative after
casting; used `Nat.le_add_left` instead). `lake build MathsFactory.OeisA391598.Proof` succeeds
with no warnings (27 s once Mathlib is loaded). `python tools/check.py oeis-A391598` stops at
"statement is `draft`, must be `locked`", as expected.

## 2026-12-25, deep session (claude-opus-5-5, informed)

**Round 1: freshness + checker.** OEIS A391598 is still at revision #19 (Jan 14 2026); its
comment "Are there any such primes that occur for more than one (x,y) pair?" is still unanswered,
with no reference or link that settles it (https://oeis.org/A391598/internal and
https://oeis.org/history?seq=A391598 checked). A web search ("A391598 ... more than one pair
solved proof") found nothing relevant. The statement was locked by gpt-6.2-sol without changes:
the SHA-256 of `Statement.lean` is still `1ee96e07...8bece`, matching problem.md. The proof from
the screen session needed no changes. `python tools/check.py oeis-A391598` printed
`PASS: Lean verified -> solved` (66 s). Wrote `results/oeis-A391598.md`.
