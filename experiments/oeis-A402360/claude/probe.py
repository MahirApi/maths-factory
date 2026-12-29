"""Probe for OEIS A402360 conjecture: a(Bell(r)) = primorial(r) for r >= 2.

a(n) = least positive integer with exactly n unordered factorizations into
squarefree integers > 1 (A050320).  f(n) = A050320(n) depends only on the prime
signature, so it suffices to look at numbers 2^e1 3^e2 ... with e1 >= e2 >= ...
(A025487).  For each r we list every such number below primorial(r) and check
whether f equals Bell(r).

f(e_1..e_k) = number of multisets of nonempty subsets of {1..k} in which
element i is used exactly e_i times; computed by an unbounded-knapsack DP over
exponent vectors.

Usage: python experiments/oeis-A402360/claude/probe.py [R]   (default R = 10)
Standard library only, deterministic.
"""
import sys
import time
from functools import lru_cache

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]


def bell(r):
    row = [1]
    for _ in range(r):
        new = [row[-1]]
        for x in row:
            new.append(new[-1] + x)
        row = new
    return row[0]


@lru_cache(maxsize=None)
def f(sig):
    """Number of squarefree factorizations for prime signature sig (tuple)."""
    k = len(sig)
    if k == 0:
        return 1
    radix = [e + 1 for e in sig]
    strides = []
    s = 1
    for rd in radix:
        strides.append(s)
        s *= rd
    nstates = s
    # decode states
    digits = []
    for st in range(nstates):
        d = []
        x = st
        for rd in radix:
            d.append(x % rd)
            x //= rd
        digits.append(d)
    dp = [0] * nstates
    dp[0] = 1
    for mask in range(1, 1 << k):
        off = 0
        idx = []
        for i in range(k):
            if mask >> i & 1:
                off += strides[i]
                idx.append(i)
        for st in range(nstates):
            d = digits[st]
            if all(d[i] >= 1 for i in idx):
                dp[st] += dp[st - off]
    return dp[nstates - 1]


def signatures_below(limit):
    """Yield (n, sig) for n = prod p_i^e_i < limit with nonincreasing e_i >= 1."""
    out = []

    def rec(i, maxe, n, sig):
        out.append((n, tuple(sig)))
        p = PRIMES[i]
        m = n
        for e in range(1, maxe + 1):
            m *= p
            if m >= limit:
                break
            sig.append(e)
            rec(i + 1, e, m, sig)
            sig.pop()

    rec(0, 64, 1, [])
    return out


def main():
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    t0 = time.time()
    prim = 1
    for r in range(1, R + 1):
        prim *= PRIMES[r - 1]
        if r < 2:
            continue
        B = bell(r)
        assert f(tuple([1] * r)) == B
        hits = []
        sigs = signatures_below(prim)
        for n, sig in sigs:
            if f(sig) == B:
                hits.append((n, sig))
        hits.sort()
        print(f"r={r} Bell={B} primorial={prim} signatures<primorial={len(sigs)} "
              f"smaller n with f=Bell: {hits[:5]}  (t={time.time()-t0:.1f}s)",
              flush=True)


if __name__ == "__main__":
    main()
