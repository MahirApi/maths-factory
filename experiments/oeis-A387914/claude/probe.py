"""Probe for A387914: a(n) = 3*binomial(2n+4, n+3)/(n+4) - (n+2)(n+3)/2 - 1.
Conjecture (F. Chapoton, Sep 2025): when n+1 >= 5 is prime, n+1 divides a(n).
Checks: the formula's divisions are exact, the first 27 terms match the data section, the
conjecture for all primes n+1 <= 4000, and the Lucas-theorem reasoning (binomial(2p+2, p+2) == 2 mod p).
Also lists composite n+1 that happen to divide a(n). Runtime: a few seconds.
"""
import math, time
t0 = time.time()
DATA = [2, 17, 74, 275, 972, 3395, 11888, 41934, 149159, 534809, 1931448, 7020299, 25662704, 94286983,
        347993756, 1289624318, 4796857039, 17902146389, 67016296388, 251577049756, 946844533397,
        3572042253827, 13505406670374, 51166197843500, 194214400833977, 738494264900601, 2812744285440500]

def a(n):
    c = 3 * math.comb(2 * n + 4, n + 3)
    assert c % (n + 4) == 0 and ((n + 2) * (n + 3)) % 2 == 0
    return c // (n + 4) - (n + 2) * (n + 3) // 2 - 1

def isprime(m):
    return m > 1 and all(m % d for d in range(2, math.isqrt(m) + 1))

assert [a(n) for n in range(1, 28)] == DATA
N = 4000
bad, comp = [], []
for n in range(1, N):
    p = n + 1
    v = a(n)
    if isprime(p):
        if p >= 5:
            assert math.comb(2 * p + 2, p + 2) % p == 2
            if v % p: bad.append(p)
    elif v % p == 0:
        comp.append(p)
print("data matches; primes 5 <= n+1 <=", N, "failing:", bad)
print("primes 2, 3: a(1) mod 2 =", a(1) % 2, ", a(2) mod 3 =", a(2) % 3)
print("composite n+1 <= %d dividing a(n):" % N, comp[:30], "count", len(comp))
print("time", round(time.time() - t0, 1), "s")
