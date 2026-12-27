"""Probe for OEIS A241807: numerators of c(n) = (n^2+n+2)/((n+1)(n+2)(n+3)), n >= 0.

Conjecture (formula section): a(n) = A014206(n) / P(n mod 16), where A014206(n) = n^2+n+2 and
P = (2, 4, 4, 2, 2, 16, 4, 2, 2, 4, 4, 2, 2, 8, 4, 2) is 16-periodic.  Equivalently
gcd(n^2+n+2, (n+1)(n+2)(n+3)) = P(n mod 16).

Checks:
  * the 51 OEIS data terms;
  * the conjecture for 0 <= n <= N (exact fractions);
  * the polynomial identity (n^2+7n+14)(n^2+n+2) - (n+2)(n+1)(n+2)(n+3) = 16, which shows the gcd
    divides 16, so it depends only on n mod 16;
  * the six closed forms listed in the entry (a(4k), a(4k+2), ...).
Run: python experiments/oeis-A241807/claude/probe.py [N]   (default 10**6, about 5 s)
"""
import sys, time
from fractions import Fraction
from math import gcd
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
P = [2, 4, 4, 2, 2, 16, 4, 2, 2, 4, 4, 2, 2, 8, 4, 2]
DATA = [1, 1, 2, 7, 11, 2, 11, 29, 37, 23, 28, 67, 79, 23, 53, 121, 137, 77, 86, 191, 211, 29,
        127, 277, 301, 163, 176, 379, 407, 109, 233, 497, 529, 281, 298, 631, 667, 88, 371, 781,
        821, 431, 452, 947, 991, 259, 541, 1129, 1177, 613, 638]
t0 = time.time()
num = lambda n: Fraction(n * n + n + 2, (n + 1) * (n + 2) * (n + 3)).numerator
assert [num(n) for n in range(len(DATA))] == DATA, "data mismatch"
bad = []
for n in range(N + 1):
    A, B = n * n + n + 2, (n + 1) * (n + 2) * (n + 3)
    assert (n * n + 7 * n + 14) * A - (n + 2) * B == 16
    if gcd(A, B) != P[n % 16] or num(n) * P[n % 16] != A:
        bad.append(n)
closed = {(4, 0): lambda k: 8*k*k + 2*k + 1, (4, 2): lambda k: 4*k*k + 5*k + 2, (4, 3): lambda k: 8*k*k + 14*k + 7,
          (8, 1): lambda k: 16*k*k + 6*k + 1, (16, 5): lambda k: 16*k*k + 11*k + 2, (16, 13): lambda k: 32*k*k + 54*k + 23}
cbad = [(m, r, k) for (m, r), f in closed.items() for k in range(2000) if num(m * k + r) != f(k)]
print(f"0 <= n <= {N}: data match; exceptions to the period-16 formula: {bad[:10]}; "
      f"closed-form mismatches (k < 2000): {cbad[:5]}  ({time.time() - t0:.1f} s)")
