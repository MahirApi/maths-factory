"""Probe for OEIS A383776 (claude, blind screen).

Checks the OEIS comment: for n >= 2, a(n-2) = number of lattice points x in Z^n with
x_i >= 0, sum x_i <= n, x_1 + x_2 <= 2, where a(m) = (11m + 3 + 6/(m+2)) * Catalan(m).

1. Brute-force enumeration for n = 2..9.
2. Closed form C(2n-2, n-2) + 2 C(2n-3, n-2) + 3 C(2n-4, n-2) (split by s = x_1 + x_2)
   checked against a(m) for m = 0..2000 with exact arithmetic.
Runtime: about a few seconds (standard library only).
"""
from fractions import Fraction
from math import comb
from itertools import product


def a(m):
    cat = Fraction(comb(2 * m, m), m + 1)
    return (11 * m + 3 + Fraction(6, m + 2)) * cat


def compositions_le(k, s):
    """All tuples of k non-negative integers with sum <= s."""
    if k == 0:
        yield ()
        return
    for first in range(s + 1):
        for rest in compositions_le(k - 1, s - first):
            yield (first,) + rest


def brute(n):
    count = 0
    for x1, x2 in product(range(3), repeat=2):
        if x1 + x2 > 2:
            continue
        for _ in compositions_le(n - 2, n - x1 - x2):
            count += 1
    return count


def brute_full(n):
    """Fully naive check over the box [0, n]^n (small n only)."""
    return sum(1 for x in product(range(n + 1), repeat=n)
               if sum(x) <= n and x[0] + x[1] <= 2)


def closed(n):
    return comb(2 * n - 2, n - 2) + 2 * comb(2 * n - 3, n - 2) + 3 * comb(2 * n - 4, n - 2)


if __name__ == "__main__":
    for n in range(2, 7):
        assert brute_full(n) == brute(n), n
    for n in range(2, 10):
        b = brute(n)
        print(n, b, closed(n), a(n - 2))
        assert b == closed(n) == a(n - 2)
    for m in range(0, 2001):
        assert closed(m + 2) == a(m), m
    print("all checks passed: brute force n=2..9 (naive box n=2..6), closed form m=0..2000")
