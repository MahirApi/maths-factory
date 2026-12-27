"""OEIS A392001: is A045979 \\ {1, 13} a subsequence of A392001?

A045979: m such that the Bernoulli number B_{2m} has denominator 6.
A392001: k such that k + 1 is not a power of an odd prime and 2k + 1 is not a prime power.

By von Staudt-Clausen, denominator(B_{2m}) = product of the primes p with (p - 1) | 2m.
The script lists the A045979 terms m <= 20000 that are not in A392001, and checks the
von Staudt-Clausen denominators against exact Bernoulli numbers for 2m <= 60.

Run: python experiments/oeis-A392001/claude/probe.py   (about 25 s)
Output: [1, 13, 1093, 9841], i.e. m = (3^j - 1)/2 for j = 1, 3, 7, 9.
"""
from fractions import Fraction


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def is_prime_power(n):
    if n < 2:
        return False
    p = 2
    while n % p:
        p += 1
    while n % p == 0:
        n //= p
    return n == 1


def vsc_den(n2):
    """Denominator of B_{n2} (n2 even, >= 2) by von Staudt-Clausen."""
    d = 1
    for k in range(1, n2 + 1):
        if n2 % k == 0 and is_prime(k + 1):
            d *= k + 1
    return d


def in_A392001(k):
    return not ((k + 1) % 2 == 1 and is_prime_power(k + 1)) and not is_prime_power(2 * k + 1)


def bernoulli(N):
    """Exact B_0..B_N (B_1 = +1/2 here; only even indices are used) by Akiyama-Tanigawa."""
    A, B = [Fraction(0)] * (N + 1), []
    for m in range(N + 1):
        A[m] = Fraction(1, m + 1)
        for j in range(m, 0, -1):
            A[j - 1] = j * (A[j - 1] - A[j])
        B.append(A[0])
    return B


if __name__ == "__main__":
    B = bernoulli(60)
    assert all(B[2 * m].denominator == vsc_den(2 * m) for m in range(1, 31))
    terms = [m for m in range(1, 20001) if vsc_den(2 * m) == 6]
    print("A045979 starts", terms[:12], "(matches the OEIS data 1, 7, 13, 17, 19, 31, ...)")
    print("A045979 terms <= 20000 not in A392001:", [m for m in terms if not in_A392001(m)])
    print("2*1093 + 1 =", 2 * 1093 + 1, "= 3^7:", 3 ** 7 == 2187,
          "; divisors of 2186:", [d for d in range(1, 2187) if 2186 % d == 0])
