"""Probe for OEIS A266620: a(n) = least non-divisor of n!.

Claim (Robert Israel comment, Jan 13 2016): a(n) = A151800(n) (least prime > n)
for every n >= 1 except n = 3.

Method: a(n) = min over primes p of p^(1 + v_p(n!)) (Israel's formula; it holds because
the least non-divisor of any m is a prime power).  We also check it directly against
the definition for small n by trial division of n!.
Standard library only, deterministic.
"""
import math
import sys


def primes_upto(m):
    s = bytearray([1]) * (m + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(m ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(s[i * i :: i]))
    return [i for i in range(m + 1) if s[i]]


def vp_fact(n, p):
    e, q = 0, p
    while q <= n:
        e += n // q
        q *= p
    return e


def main(N):
    ps = primes_upto(2 * N + 10)
    bad = []
    # direct definition for small n
    for n in range(1, 60):
        f = math.factorial(n)
        k = 1
        while f % k == 0:
            k += 1
        nxt = next(p for p in ps if p > n)
        if (k != nxt) != (n == 3):
            bad.append(("direct", n, k, nxt))
    # prime-power formula for larger n
    for n in range(1, N + 1):
        nxt = next(p for p in ps if p > n)
        best = nxt
        for p in ps:
            if p > n:
                break
            # p^(1+v) only matters if it can be below nxt
            v = vp_fact(n, p)
            if (1 + v) * math.log(p) < math.log(nxt) + 1e-9:
                best = min(best, p ** (1 + v))
        if (best != nxt) != (n == 3):
            bad.append(("formula", n, best, nxt))
    print("checked n <= %d; violations: %s" % (N, bad if bad else "none"))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 20000)
