"""Least generating prime bound for the moduli that matter in MathOverflow 516491 (round 2).

Round-2 reduction (notes/claude.md): if w is odd, squarefree, 3 | w and 2w is 2-dense, and the
primes l <= 2*sqrt(w) with l not dividing w generate a PROPER subgroup G of (Z/w)^*, then
M = w * prod{primes l <= 4w : l coprime to w, l mod w not in G} gives a counterexample to UPD1
(q = 2w works but the largest 2-dense squarefree divisor of 2M is > 2w).

For every such w <= W this script computes l*(w) = the least X such that the primes <= X not
dividing w generate (Z/w)^*, and prints the largest ratios l*(w) / sqrt(w). UPD1 needs
l*(w) <= 2*sqrt(w) for all such w.

Usage: python experiments/mo-516491/claude/threshold.py [W]   (default 200000)
"""
import sys
import time
from math import isqrt, sqrt

W = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
t0 = time.time()

LIM = W + 10
sieve = bytearray([1]) * (LIM + 1)
sieve[0] = sieve[1] = 0
for i in range(2, isqrt(LIM) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
primes = [i for i in range(2, LIM + 1) if sieve[i]]

# smallest prime factor table
spf = list(range(W + 1))
for p in primes:
    if p * p > W:
        break
    for k in range(p * p, W + 1, p):
        if spf[k] == k:
            spf[k] = p


def factor(n):
    fs = []
    while n > 1:
        p = spf[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        fs.append((p, e))
    return fs


def special(w):
    """w odd squarefree, 3 | w, and 2w 2-dense (prime chain r_{i+1} <= 2 * prod of earlier)."""
    fs = factor(w)
    if any(e > 1 for _, e in fs):
        return False
    ps = [p for p, _ in fs]
    if not ps or ps[0] != 3:
        return False
    prod = 2
    for p in ps:
        if p > 2 * prod:
            return False
        prod *= p
    return True


def lstar(w, phi):
    inH = bytearray(w)
    inH[1] = 1
    H = [1]
    for l in primes:
        if w % l == 0:
            continue
        g = l % w
        if inH[g]:
            continue
        new = []
        cur = g
        while not inH[cur]:
            new.extend(h * cur % w for h in H)
            cur = cur * g % w
        for x in new:
            inH[x] = 1
        H.extend(new)
        if len(H) == phi:
            return l
    return None


results = []
count = 0
for w in range(3, W + 1, 2):
    if not special(w):
        continue
    count += 1
    phi = 1
    for p, _ in factor(w):
        phi *= p - 1
    if phi == 1:
        continue
    l = lstar(w, phi)
    results.append((l / sqrt(w), w, l))
    if l is None or l > 2 * sqrt(w):
        print("VIOLATION: w =", w, "l* =", l)

results.sort(reverse=True)
print("special w <= %d: %d" % (W, count))
print("largest ratios l*(w)/sqrt(w):")
for r, w, l in results[:12]:
    print("  w = %d  l* = %d  ratio %.4f  factors %s" % (w, l, r, factor(w)))
print("time %.1f s" % (time.time() - t0))
