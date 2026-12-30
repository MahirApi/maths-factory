"""Probe for OEIS A331206 (claude scout, 2026-12-30).

f(k) = A053985(k): replace 2^i by (-2)^i in the binary expansion of k.
A331206 = numbers k >= 1 with f(k) | k.
Comment (Alon Ran): the quotient (written A053985(a(n))/a(n), but the example
15 / (-5) = -3 shows it means k / f(k)) is always 1, -1, 3 or -3.

This script
  1. checks the listed OEIS data,
  2. computes every quotient k / f(k) for 1 <= k < 2^LIMIT_BITS,
  3. checks the bound used in the informal proof: -5 < k/f(k) < 5 (as rationals),
     and the inductive invariants behind it, for every k in the range.
Standard library only, deterministic.
"""
from fractions import Fraction
from collections import Counter
import time

LIMIT_BITS = 22

DATA = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 21, 24, 30, 32, 34, 40,
        42, 48, 51, 60, 63, 64, 65, 68, 69, 80, 81, 84, 85, 96, 102, 120, 126,
        128, 130, 136, 138, 160, 162, 168, 170, 192, 195, 204, 207, 240, 243,
        252, 255, 256, 257, 260, 261, 272, 273, 276, 277]


def f(k):
    s, p = 0, 1
    while k:
        if k & 1:
            s += p
        k >>= 1
        p *= -2
    return s


def main():
    t0 = time.time()
    terms = [k for k in range(1, 278) if k % f(k) == 0]
    assert terms == DATA, terms
    print("OEIS data (k <= 277) reproduced")

    quot = Counter()
    lo, hi = Fraction(10**9), Fraction(-10**9)
    N = 1 << LIMIT_BITS
    for k in range(1, N):
        v = f(k)
        assert v != 0
        # inductive invariants used in the informal proof (see notes)
        if v > 0:
            assert k + 4 <= 5 * v, k
        else:
            assert k + 2 <= -5 * v, k
        r = Fraction(k, v)
        lo = min(lo, r)
        hi = max(hi, r)
        if k % v == 0:
            quot[k // v] += 1
    print("range 1 <= k < 2^%d" % LIMIT_BITS)
    print("quotients k/f(k) found:", dict(sorted(quot.items())))
    print("min k/f(k) = %s (%.6f), max = %s (%.6f)" % (lo, float(lo), hi, float(hi)))
    assert set(quot) <= {1, -1, 3, -3}
    assert -5 < lo and hi < 5
    print("invariants f>0 => k+4 <= 5f and f<0 => k+2 <= 5|f| hold")
    print("time %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
