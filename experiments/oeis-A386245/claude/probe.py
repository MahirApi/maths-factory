"""A386245 / A386246: composite k with k - sopfr(k) a square (A386245), resp. k + sopfr(k) a
square (A386246); sopfr = sum of prime factors with multiplicity. Question in both entries
(Will Gosnell and Robert Israel, Jul 2025): "Is this sequence disjoint from A386246?"

1. Brute force: no composite k <= N0 is in both (sieve; default N0 = 10^6, the claude scout also
   ran 10^7 with no hit, 29 s).
2. Structure: if k is in both, k - s = a^2 and k + s = b^2 (s = sopfr(k)), so s >= a + b >= sqrt(2k):
   k has a large prime factor. For k = p*m with p prime not dividing m and t = sopfr(m):
       p(m-1) - t = a^2,   p(m+1) + t = b^2,
   i.e. X^2 - (m^2-1) Y^2 = 2 m t (m-1) with X = (m-1) b, Y = a. The fundamental unit of
   x^2 - (m^2-1) y^2 = 1 is (m, 1), so all solutions come from a few small ones (|Y| <=
   sqrt(N/(2(m+1)))) times powers of m + sqrt(m^2-1). The search keeps solutions with
   p = (a^2 + t)/(m-1) an integer and prime (Miller-Rabin), p up to 10^60, m <= M.
3. Verifies the witness found: k = 231868617012300315928939920850 = 2 * 5^2 * 173 * p,
   p = 26805620463849747506235829 (prime; p - 1 = 2^2*3*29*73*79*197*8167*17299*479895733,
   Lucas witnesses checked), sopfr(k) = p + 185, k - sopfr(k) = 481499544539594^2,
   k + sopfr(k) = 481555212444808^2.
(Also: k = p*q with p, q prime is impossible: a^2 + 1 = (p-1)(q-1) and b^2 + 1 = (p+1)(q+1)
force p - 1 and p + 1 to have no factor 4, impossible for odd p; p = 2 fails mod 3.)

Usage: python experiments/oeis-A386245/claude/probe.py [N0] [M]  (defaults 10^6 and 9000,
about 10 s). Standard library only.
"""
import math
import sys

N0 = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 6
M = int(sys.argv[2]) if len(sys.argv) > 2 else 9000

SMALL = [q for q in range(2, 400) if all(q % r for r in range(2, int(q ** 0.5) + 1))]


def mr(n, bases=SMALL):
    if n < 2:
        return False
    for q in SMALL[:15]:
        if n % q == 0:
            return n == q
    d, r = n - 1, 0
    while d % 2 == 0:
        d, r = d // 2, r + 1
    for x0 in bases:
        if x0 % n == 0:
            continue
        x = pow(x0, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def sopfr_small(n):
    s, d = 0, 2
    while d * d <= n:
        while n % d == 0:
            s, n = s + d, n // d
        d += 1
    return s + (n if n > 1 else 0)


# 1. brute force
spf = list(range(N0 + 1))
for i in range(2, math.isqrt(N0) + 1):
    if spf[i] == i:
        for j in range(i * i, N0 + 1, i):
            if spf[j] == j:
                spf[j] = i
sop = [0] * (N0 + 1)
both = []
for k in range(2, N0 + 1):
    sop[k] = sop[k // spf[k]] + spf[k]
    if spf[k] != k:
        s = sop[k]
        if math.isqrt(k - s) ** 2 == k - s and math.isqrt(k + s) ** 2 == k + s:
            both.append(k)
print("composite k <=", N0, "in both sequences:", both)

# 2. Pell search for k = p*m
hits = []
for m in range(2, M + 1):
    t = sopfr_small(m)
    D, N = m * m - 1, 2 * m * t * (m - 1)
    base = []
    for Y in range(math.isqrt(N // (2 * (m + 1))) + 2):
        X = math.isqrt(N + D * Y * Y)
        if X * X == N + D * Y * Y:
            base += [(X, Y), (X, -Y)]
    for X, Y in base:
        for _ in range(200):
            if Y > 0 and X % (m - 1) == 0 and (Y * Y + t) % (m - 1) == 0:
                p = (Y * Y + t) // (m - 1)
                if p > 10 ** 60:
                    break
                if m % p and mr(p):
                    k = p * m
                    b = X // (m - 1)
                    assert k - (p + t) == Y * Y and k + (p + t) == b * b
                    hits.append((k, m, p, Y, b))
            X, Y = X * m + D * Y, X + Y * m
            if Y > 10 ** 40:
                break
print("Pell search, m <=", M, ":", hits)

# 3. the witness
p = 26805620463849747506235829
k = 2 * 5 * 5 * 173 * p
assert k == 231868617012300315928939920850 and mr(p)
fac = [2, 2, 3, 29, 73, 79, 197, 8167, 17299, 479895733]
assert math.prod(fac) == p - 1 and all(mr(q) for q in fac)
assert all(any(pow(g, p - 1, p) == 1 and pow(g, (p - 1) // q, p) != 1 for g in range(2, 100))
           for q in set(fac))
s = 2 + 5 + 5 + 173 + p
assert math.isqrt(k - s) == 481499544539594 and 481499544539594 ** 2 == k - s
assert math.isqrt(k + s) == 481555212444808 and 481555212444808 ** 2 == k + s
print("witness verified: k =", k, "is composite, k - sopfr(k) and k + sopfr(k) are squares")
