"""A384337: numbers k such that there exists m > k with k | m^3 + 1 and m | k^3 + 1.

Question in the entry (Robert Israel, Jun 2025): "Are there any terms divisible by 4?"

For every k <= K this script lists all m > k with m | k^3 + 1 (divisors of
(k + 1)(k^2 - k + 1)) and k | m^3 + 1, then tabulates the terms mod 8, and checks the pairs
(k, m) against the Jacobi-symbol identities used in the claude notes.

Usage: python experiments/oeis-A384337/claude/probe.py [K]   (default K = 30000, about 5 s)
Standard library only.
"""
import sys
from collections import Counter

K = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
L = K + 10
sieve = bytearray([1]) * (L + 1)
sieve[0] = sieve[1] = 0
for i in range(2, int(L ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
primes = [i for i in range(L + 1) if sieve[i]]


def factor(n):
    f = {}
    for p in primes:
        if p * p > n:
            break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


terms, pairs = [], []
for k in range(1, K + 1):
    f = factor(k + 1)
    for p, e in factor(k * k - k + 1).items():
        f[p] = f.get(p, 0) + e
    divs = [1]
    for p, e in f.items():
        divs = [d * p ** i for d in divs for i in range(e + 1)]
    ms = sorted(m for m in divs if m > k and (m ** 3 + 1) % k == 0)
    if ms:
        terms.append(k)
        pairs += [(k, m) for m in ms]

print("K =", K, "terms:", len(terms), "first:", terms[:20])
assert terms[:20] == [1, 2, 3, 5, 9, 14, 35, 45, 49, 54, 61, 65, 93, 99, 114, 117, 146, 147, 185, 234]
print("terms mod 8:", dict(sorted(Counter(t % 8 for t in terms).items())))
print("terms divisible by 4:", [t for t in terms if t % 4 == 0])
print("terms == 7 (mod 8):", [t for t in terms if t % 8 == 7])
# also the partners m (which are terms too, by the entry's comment), up to any size
ms = [m for _, m in pairs]
print("partners m mod 8:", dict(sorted(Counter(m % 8 for m in ms).items())))
# Jacobi identities: for odd m, (-k^3 / m) = 1, i.e. (-k / m) = 1; same with roles swapped.
for k, m in pairs:
    for a, b in ((k, m), (m, k)):
        odd_b = b
        while odd_b % 2 == 0:
            odd_b //= 2
        if odd_b > 1:
            assert jacobi(-a, odd_b) == 1, (a, b)
print("checked (-k/m') = (-m/k') = 1 (odd parts) on", len(pairs), "pairs")
