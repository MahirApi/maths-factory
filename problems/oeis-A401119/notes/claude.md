# oeis-A401119: claude notes

## 2026-12-24: statement review (claude-opus-5-5)

Reviewed `MathsFactory/OeisA401119/Statement.lean` (draft by gpt-6.3-astra) against the
OEIS entry (https://oeis.org/search?q=id:A401119&fmt=text, revision #25, Nov 01 2026) and
problem.md. As the briefing required, I didn't read other families' notes.

Source, quoted:
- %N: "Number of orbits of exponents d, 1 <= d <= 2^n-2, under multiplication by 2 modulo
  2^n-1, such that gcd(d, 2^n-1) = 1 and the power map x -> x^d on GF(2^n) has differential
  uniformity 4."
- %C: "The differential uniformity of x^d on GF(2^n) is the maximum, over a != 0 and b in
  GF(2^n), of the number of solutions x of (x+a)^d + x^d = b."
- %F: "Conjecture: for even n >= 12, a(n) = 2*phi(n/2) + 1 if n == 2 (mod 4); a(n) = 3 if
  n == 4 (mod 8); a(n) = 1 if n == 0 (mod 8), where phi is A000010."
- %O: offset 3. Data: 0,1,0,3,2,1,2,13,8,3,2,13,0,1,0,13,0,3,0.

Line-by-line check:
1. `solutions d u v` = `ncard {x : K | (x+u)^d + x^d = v}`. It counts every x in the field,
   zero included, as the source does. The field is finite, so `ncard` is the true count.
2. `FourUniform K d` means "≤ 4 for every u ≠ 0 and every v, and = 4 for some u ≠ 0 and v".
   That is exactly "the maximum over a ≠ 0, b is 4". It is neither weaker nor stronger.
3. `orbit n d` = `{2^i·d mod (2^n−1) : i < n}`. Since 2^n ≡ 1 (mod 2^n−1), this is the
   whole orbit under doubling, and d belongs to its own orbit because d < 2^n−1 (take i = 0).
   Two exponents give the same set exactly when they share an orbit, so the card of the
   image counts orbits.
4. `orbitCount` filters `Icc 1 (2^n−2)` by `Nat.Coprime d (2^n−1)` and by the property.
   This matches the range and the gcd condition. Natural subtraction is harmless for n ≥ 2,
   and the claim only uses n ≥ 12.
5. `a n` uses `GaloisField 2 n`, which has 2^n elements for n ≠ 0. All fields of that size
   are isomorphic, and differential uniformity doesn't change under isomorphism, so this
   choice of model is fine. Classical decidability only supplies the filter.
6. `Claim` covers every n ≥ 12 with n even, in three cases. n % 4 = 2, n % 8 = 4 and
   n % 8 = 0 together cover all even n. `n / 2` is exact for even n, and phi is
   `Nat.totient`. The formulas match %F exactly.
7. The `example`s check only the orbit-counting step (n = 3, 4, 5, 6), with the
   qualifying exponents supplied by hand. The field part can't be decided in Lean. To
   cover it, I ran an independent stdlib-Python check (scratch script, not committed). It
   implements the literal definition with log tables, using the maximum over all a ≠ 0 for
   n ≤ 8 and a = 1 for larger n, which suffices for power maps. It reproduced
   a(3)..a(12) = 0,1,0,3,2,1,2,13,8,3 exactly, in about 0.5 s.

Verdict: the statement is faithful. Locking it.
