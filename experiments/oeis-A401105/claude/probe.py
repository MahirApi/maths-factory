"""Probe for A401105, question 1: does every odd prime p have an odd prime q != p with p + q a power of 2?

1. Checks that 509203 is prime and that the covering set {3, 5, 7, 13, 17, 241} catches 2^m - 509203
   for every residue m mod 24 (all six primes divide 2^24 - 1, so 2^m mod q depends only on m mod 24).
2. Confirms directly that 2^m - 509203 is composite for 19 <= m <= 2000 (Miller-Rabin).
3. Lists the odd primes p <= 10^5 for which no prime 2^m - p (!= p) was found with m < 600
   (these are only candidates: no covering proof is known for them).
Runtime: about 4 s.
"""
import time

t0 = time.time()
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def isprime(n):
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


P = 509203
COVER = [3, 5, 7, 13, 17, 241]
print("509203 prime:", isprime(P))
assert (2 ** 24 - 1) == 9 * 5 * 7 * 13 * 17 * 241
for r in range(24):
    qs = [q for q in COVER if (pow(2, r, q) - P) % q == 0]
    assert qs, r
    print(f"m = {r:2d} mod 24: divisible by {qs}")
m0 = P.bit_length()
print(f"least m with 2^m > p: {m0}, 2^m - p = {2 ** m0 - P} (> 241)")
bad = [m for m in range(m0, 2001) if isprime(2 ** m - P)]
print("prime values 2^m - 509203 for m <= 2000:", bad)

N = 10 ** 5
sieve = bytearray([1]) * (N + 1)
sieve[0] = sieve[1] = 0
for i in range(2, int(N ** .5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
fails = []
for q in range(3, N + 1, 2):
    if sieve[q] and not any((2 ** m - q) != q and isprime(2 ** m - q) for m in range(q.bit_length(), 600)):
        fails.append(q)
print(f"{len(fails)} odd primes <= 10^5 with no prime 2^m - p for m < 600; first ones:", fails[:12])
print("time", round(time.time() - t0, 1), "s")
