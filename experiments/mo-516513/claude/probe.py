"""Probe for MathOverflow 516513 (G. Melfi).

Question: if n is an odd primitive abundant number (abundant, and every proper divisor is
deficient), is (n+1)/2 always a sum of distinct divisors of n?

Method: enumerate all odd primitive abundant n <= X by a depth-first search over prime
factorisations in increasing prime order (a prefix that is already abundant cannot extend to a
primitive one; prefixes that cannot reach abundance within the size budget are pruned).
Each n is checked for primitivity directly (n/p deficient for every prime p | n).
For each n, test (n+1)/2 by greedy (largest divisor first), with an exact bitset subset-sum
as a fallback when greedy fails.

Usage: python experiments/mo-516513/claude/probe.py [X]   (default X = 10**8)
"""
import sys
import time

X = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 8
t0 = time.time()

PL = 3 * 10 ** 6
sieve = bytearray([1]) * (PL + 1)
sieve[0] = sieve[1] = 0
for i in range(2, int(PL ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(range(i * i, PL + 1, i)))
primes = [p for p in range(3, PL + 1) if sieve[p]]


def sigma_from(fac):
    s = 1
    for p, e in fac:
        s *= (p ** (e + 1) - 1) // (p - 1)
    return s


found = []
max_prime_used = [0]


def dfs(m, s, idx, fac):
    # m odd deficient (2m > s), primes used so far < primes[idx]
    budget = X // m
    for j in range(idx, len(primes)):
        q = primes[j]
        if q > budget:
            return
        # upper bound on the abundancy reachable using primes >= q within the budget
        bound = s / m
        prod = 1
        k = j
        while k < len(primes) and prod * primes[k] <= budget:
            prod *= primes[k]
            bound *= primes[k] / (primes[k] - 1)
            k += 1
        if bound * (1 + 1e-12) < 2:
            return
        if j == len(primes) - 1:
            raise RuntimeError("prime table too small")
        qe = 1
        sq = 1  # sigma(q^e)
        while m * qe * q <= X:
            qe *= q
            sq += qe
            m2 = m * qe
            s2 = s * sq
            fac2 = fac + [(q, qe)]
            if s2 >= 2 * m2:
                found.append((m2, fac2))
                if q > max_prime_used[0]:
                    max_prime_used[0] = q
                break
            dfs(m2, s2, j + 1, fac2)


dfs(1, 1, 0, [])


def factor_pairs(fac):
    # fac entries are (p, p^e); return (p, e)
    out = []
    for p, pe in fac:
        e = 0
        while pe > 1:
            pe //= p
            e += 1
        out.append((p, e))
    return out


def is_primitive(n, fp):
    for p, _ in fp:
        d = n // p
        # sigma(d)
        s = 1
        for q, e in fp:
            ee = e - 1 if q == p else e
            s *= (q ** (ee + 1) - 1) // (q - 1)
        if s >= 2 * d:
            return False
    return True


def divisors(fp):
    ds = [1]
    for p, e in fp:
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


def representable(target, ds):
    rem = target
    for d in reversed(ds):
        if d <= rem:
            rem -= d
    if rem == 0:
        return True, "greedy"
    mask = (1 << (target + 1)) - 1
    bits = 1
    for d in ds:
        bits = (bits | (bits << d)) & mask
        if (bits >> target) & 1:
            return True, "exact"
    return False, "exact"


nums = []
for n, fac in found:
    fp = factor_pairs(fac)
    if is_primitive(n, fp):
        nums.append((n, fp))
nums.sort()
print("X = %d: %d odd primitive abundant numbers (first %s), largest prime used %d"
      % (X, len(nums), [n for n, _ in nums[:6]], max_prime_used[0]))
if X <= 10 ** 6:
    # cross-check the enumeration against a divisor-sum sieve
    sg = [0] * (X + 1)
    for d in range(1, X + 1):
        for k in range(d, X + 1, d):
            sg[k] += d
    abund = [sg[k] >= 2 * k for k in range(X + 1)]
    brute = []
    for k in range(1, X + 1, 2):
        if abund[k] and all(not abund[k // p] for p, _ in factor_pairs(
                [(p, p) for p in primes if p <= k and k % p == 0])):
            brute.append(k)
    print("sieve cross-check:", brute == [n for n, _ in nums], len(brute))
bad = []
exact_used = 0
for n, fp in nums:
    ok, how = representable((n + 1) // 2, divisors(fp))
    if how == "exact":
        exact_used += 1
    if not ok:
        bad.append((n, fp))
print("greedy failed (exact search needed) for %d numbers" % exact_used)
print("counterexamples:", bad[:20], "count", len(bad))
print("time %.1f s" % (time.time() - t0))
