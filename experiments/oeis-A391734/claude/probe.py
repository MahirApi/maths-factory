"""Probe for OEIS A391734 (claude scout, 2026-12-26).

A391734(n) = A002110(n-1) * A079276(n): primorial(n-1) times the inverse of primorial(n-1)
modulo prime(n) (lifted to [0, prime(n))). Formula on the page (Antti Karttunen, Dec 2025):
"Apparently, for n >= 3, a(n) = A245458(n) - 2", where A245458(n) = ((prime(n)-2)! + 2) mod
prime(n)#.

Checks for 1 <= n <= N: both sequences against their OEIS data, the identity for 3 <= n <= N,
and the two facts used in the proof: (p_n - 2)! == 0 (mod p_{n-1}#) for n >= 3 and
(p_n - 2)! == 1 (mod p_n) (Wilson).
Runtime: a few seconds. Standard library only.
"""
from math import factorial, prod

N = 300

DATA_A391734 = [1, 4, 6, 120, 210, 6930, 450450, 9189180, 193993800, 2677114440, 116454478140,
                5415133233510, 51945166943670, 1521251317636050, 562558737261811290]
DATA_A245458 = [1, 3, 8, 122, 212, 6932, 450452, 9189182, 193993802, 2677114442, 116454478142,
                5415133233512, 51945166943672, 1521251317636052, 562558737261811292]


def primes(k):
    out, c = [], 2
    while len(out) < k:
        if all(c % q for q in out if q * q <= c):
            out.append(c)
        c += 1
    return out


P = primes(N)


def primorial(m):
    return prod(P[:m])


def a391734(n):
    p, v = P[n - 1], primorial(n - 1)
    return v * pow(v % p, -1, p)


def a245458(n):
    p = P[n - 1]
    return (factorial(p - 2) + 2) % primorial(n)


if __name__ == "__main__":
    print("A391734 data match:", [a391734(n) for n in range(1, 16)] == DATA_A391734)
    print("A245458 data match:", [a245458(n) for n in range(1, 16)] == DATA_A245458)
    print(f"identity a(n) = A245458(n) - 2 for 3 <= n <= {N}:",
          all(a391734(n) == a245458(n) - 2 for n in range(3, N + 1)))
    print("fails at n = 1, 2:", [(n, a391734(n), a245458(n) - 2) for n in (1, 2)])
    print("lemmas:", all(factorial(P[n - 1] - 2) % primorial(n - 1) == 0 for n in range(3, N + 1)),
          all(factorial(P[n - 1] - 2) % P[n - 1] == 1 for n in range(1, N + 1)))
