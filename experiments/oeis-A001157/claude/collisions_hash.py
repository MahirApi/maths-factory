"""Exact search for collisions sigma_k(m)/m^k = sigma_k(n)/n^k, 1 <= m < n <= N.

Since 1 <= sigma_k(n)/n^k < zeta(k) < 2 for k >= 2, equal fractional parts is the
same as equal values.  Equal rationals have equal residues h(n) = sigma_k(n) * n^(-k)
mod P for any prime P not dividing m n, so we bucket by h modulo the 61-bit prime
P = 2^61 - 1 (n <= N < P, so n is invertible) and confirm every bucket collision
exactly with Fractions.  No collision is missed: this is a complete search.

sigma_k mod P is computed with a smallest-prime-factor sieve and multiplicativity.

Usage: python experiments/oeis-A001157/claude/collisions_hash.py N k [k ...]
"""
import sys
import time
from fractions import Fraction

P = (1 << 61) - 1


def spf_sieve(N):
    spf = list(range(N + 1))
    i = 2
    while i * i <= N:
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


def sigma_exact(n, k, spf):
    s = 1
    while n > 1:
        p = spf[n]
        t = 1
        while n % p == 0:
            n //= p
            t = t * p ** k + 1
        s *= t
    return s


def run(N, k, spf):
    t0 = time.time()
    # sig[n] = sigma_k(n) mod P via: n = p^a * m, gcd(p, m) = 1
    sig = [0] * (N + 1)
    sig[1] = 1
    # store for each n: the p-part power q = p^a and the value of sigma_k(p^a) mod P
    ppow = [0] * (N + 1)  # p^a, the full power of spf in n
    ppsig = [0] * (N + 1)  # sigma_k(p^a) mod P
    for n in range(2, N + 1):
        p = spf[n]
        m = n // p
        if m % p == 0:
            ppow[n] = ppow[m] * p
            ppsig[n] = (ppsig[m] * pow(p, k, P) + 1) % P
        else:
            ppow[n] = p
            ppsig[n] = (pow(p, k, P) + 1) % P
        rest = n // ppow[n]
        sig[n] = ppsig[n] * sig[rest] % P
    seen = {}
    hits = []
    buckets = 0
    for n in range(1, N + 1):
        h = sig[n] * pow(pow(n, k, P), P - 2, P) % P
        if h in seen:
            buckets += 1
            m = seen[h]
            if Fraction(sigma_exact(m, k, spf), m ** k) == Fraction(sigma_exact(n, k, spf), n ** k):
                hits.append((m, n))
        else:
            seen[h] = n
    print(f"k={k} N={N}: hash coincidences {buckets}, exact collisions {hits}, "
          f"time {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    N = int(sys.argv[1])
    spf = spf_sieve(N)
    for k in map(int, sys.argv[2:]):
        run(N, k, spf)
