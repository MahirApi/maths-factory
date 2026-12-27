"""Probe for OEIS A236532 (scout, claude-opus-5-5, 2026-12-26).

A236532: triangle T(n,k) = floor(n*k/(n+k)), 1 <= k <= n.
Claim (Michel Marcus, Feb 2020, "It appears"): the least m such that T(m, n) = n-1 is
A103505(n) for n >= 1, where A103505 = denominators in the expansion of (1-x)*log(1-x).

Checks for 1 <= n <= N (N = 10^5, about 5 s):
  1. A103505(n) computed from the series: (1-x)log(1-x) = sum c_n x^n with
     c_n = [x^n](-sum_{j>=1} x^j/j) - [x^(n-1)](-sum_{j>=1} x^j/j), as exact fractions;
     its denominators match the OEIS data;
  2. the least m >= n with floor(m*n/(m+n)) = n - 1 equals A103505(n); for n >= 2 this is
     n(n-1). The least m is found by binary search for n <= N (the values are nondecreasing in m),
     and by plain linear search for n <= 300.
Standard library only.
"""
import time
from fractions import Fraction

A103505_DATA = [1, 1, 2, 6, 12, 20, 30, 42, 56, 72, 90, 110, 132, 156, 182, 210, 240, 272, 306,
                342, 380, 420, 462, 506, 552, 600, 650, 702, 756, 812, 870, 930, 992, 1056, 1122,
                1190, 1260, 1332, 1406, 1482, 1560]


def log_coeff(j):  # [x^j] log(1-x)
    return Fraction(-1, j) if j >= 1 else Fraction(0)


def a103505(n):
    c = log_coeff(n) - (log_coeff(n - 1) if n >= 1 else 0)
    return c.denominator


def least_m_linear(n):
    m = n
    while m * n // (m + n) != n - 1:
        m += 1
    return m


def least_m(n):
    # floor(m*n/(m+n)) is nondecreasing in m and always < n, so binary search for the
    # first m >= n with value >= n - 1 (an upper bound is m = n*n).
    lo, hi = n, n * n
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * n // (mid + n) >= n - 1:
            hi = mid
        else:
            lo = mid + 1
    return lo


def main(N=10**5):
    t0 = time.time()
    assert [a103505(n) for n in range(len(A103505_DATA))] == A103505_DATA, "A103505 mismatch"
    for n in range(1, N + 1):
        assert least_m(n) == a103505(n), n
        if n <= 300:
            assert least_m_linear(n) == a103505(n), n
        if n >= 2:
            assert a103505(n) == n * (n - 1)
    print(f"A236532: least m with T(m,n) = n-1 equals A103505(n) for 1 <= n <= {N} "
          f"({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
