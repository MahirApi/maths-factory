"""Probe for A373016 fixed-point claim (scout, claude-opus-5-5, 2026-12-30).

a(n) = least k >= 1 with 3n^2 + 2n + k a perfect square.
Claim (OEIS comment): the fixed points a(n) = n are exactly the positive
terms of A007654 (k such that the sample standard deviation of 1..k is an
integer, i.e. k(k+1)/12 is a perfect square, k >= 2).

Checks, for n <= N:
  * a(n) computed literally (isqrt) matches the OEIS data for n = 1..72;
  * fixed points of a  ==  {k in [2, N] : k(k+1)/12 is a square integer}
    where the sample variance of 1..k is computed literally with Fractions
    for k <= 2000 and via the closed form k(k+1)/12 beyond.
Deterministic, standard library only.
"""
from fractions import Fraction
from math import isqrt
import sys
import time

OEIS = [4, 9, 3, 8, 15, 1, 8, 17, 28, 4, 15, 28, 43, 9, 24, 41, 60, 16, 35, 56,
        4, 25, 48, 73, 11, 36, 63, 92, 20, 49, 80, 113, 31, 64, 99, 9, 44, 81,
        120, 20, 59, 100, 143, 33, 76, 121, 3, 48, 95, 144, 16, 65, 116, 169,
        31, 84, 139, 196, 48, 105, 164, 8, 67, 128, 191, 25, 88, 153, 220, 44,
        111, 180]


def a(n):
    b = 3 * n * n + 2 * n
    r = isqrt(b) + 1  # least r with r^2 > b
    return r * r - b


def a_brute(n):
    b = 3 * n * n + 2 * n
    k = 1
    while isqrt(b + k) ** 2 != b + k:
        k += 1
    return k


def sample_var_literal(k):
    mean = Fraction(k + 1, 2)
    return sum((Fraction(i) - mean) ** 2 for i in range(1, k + 1)) / (k - 1)


def in_A007654(k):
    if k < 2:
        return False
    v = Fraction(k * (k + 1), 12)
    if k <= 2000:
        assert v == sample_var_literal(k)
    if v.denominator != 1:
        return False
    s = isqrt(v.numerator)
    return s * s == v.numerator


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 6
    t = time.time()
    assert [a(n) for n in range(1, 73)] == OEIS
    for n in range(1, 3001):
        assert a(n) == a_brute(n)
    fixed = [n for n in range(1, N + 1) if a(n) == n]
    sd = [k for k in range(1, N + 1) if in_A007654(k)]
    print("fixed points:", fixed)
    print("A007654 terms:", sd)
    print("equal:", fixed == sd, "N =", N, "time %.1fs" % (time.time() - t))


if __name__ == "__main__":
    main()
