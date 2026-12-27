"""OEIS A401709: a(n) = sigma(n)/d, d the largest divisor of sigma(n) coprime to n.
Claim (Formula section): A306682(n) | a(n), where A306682(n) = gcd(sigma(n), pod(n)) and
pod(n) is the product of the divisors of n.

Also checks the sibling claim in A401375 (= d itself): A401375(n) | A244669(n), where
A244669(n) is the denominator of pod(n)/sigma(n).

Run: python experiments/oeis-A401709/claude/probe.py   (about 95 s for n <= 20000)
"""
from math import gcd, prod


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def check(N):
    bad709, bad375 = [], []
    for n in range(1, N + 1):
        ds = divisors(n)
        s = sum(ds)
        pod = prod(ds)
        d = max(x for x in divisors(s) if gcd(x, n) == 1)
        a = s // d
        g = gcd(s, pod)
        if a % g:
            bad709.append(n)
        den = s // gcd(s, pod)  # denominator of pod/sigma
        if den % d:
            bad375.append(n)
    return bad709, bad375


if __name__ == "__main__":
    first = [1, 1, 1, 1, 1, 12, 1, 1, 1, 2, 1, 4, 1, 8, 3, 1, 1, 3, 1, 2, 1, 4, 1, 12, 1, 2, 1, 56]
    got = []
    for n in range(1, len(first) + 1):
        s = sum(divisors(n))
        got.append(s // max(x for x in divisors(s) if gcd(x, n) == 1))
    assert got == first
    b1, b2 = check(20000)
    print("A401709 data matches; n <= 20000 failing A306682(n) | a(n):", b1,
          "; failing A401375(n) | A244669(n):", b2)
