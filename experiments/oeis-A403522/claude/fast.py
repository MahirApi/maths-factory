"""Faster Pyranim Grundy values using splitting into independent components.

If [k,k+1] is absent, no remaining interval contains both k and k+1, so the position is a
sum of games on maximal runs of points; Grundy values XOR.  Components are normalised
(shifted to start at 1, and the smaller of the component and its mirror image is used).
Encoding as in grundy.py: r[i-1] = largest j with [i,j] in X (i-1 if none).

Usage: python fast.py n            -> a(0..n) and a test of the symmetric-position rule for odd n
"""
import sys, time

memo = {}


def mirror(r):
    m = len(r)
    # mirror of [i,j] is [m+1-j, m+1-i]; rm[i'] = m+1 - min{i : r[i] >= m+1-i'}
    rm = []
    for ip in range(1, m + 1):
        jt = m + 1 - ip
        best = None
        for i in range(1, jt + 1):
            if r[i - 1] >= jt:
                best = i
                break
        rm.append(m + 1 - best if best is not None else ip - 1)
    return tuple(rm)


def components(r):
    """Yield normalised r-tuples of the connected components of position r."""
    n = len(r)
    i = 1
    while i <= n:
        if r[i - 1] < i:          # [i,i] absent: dead point
            i += 1
            continue
        a = i
        while i < n and r[i - 1] >= i + 1:   # [i,i+1] present
            i += 1
        b = i
        yield tuple(x - a + 1 for x in r[a - 1:b])
        i += 1


def gval(r):
    v = 0
    for c in components(r):
        v ^= gconn(c)
    return v


def gconn(r):
    v = memo.get(r)
    if v is not None:
        return v
    rm = mirror(r)
    key = min(r, rm)
    v = memo.get(key)
    if v is None:
        n = len(r)
        opts = set()
        rr = key
        for i in range(1, n + 1):
            ri = rr[i - 1]
            for j in range(i, ri + 1):
                if i == 1 or j == ri or rr[i - 2] < j:
                    jm = j - 1
                    nr = tuple(x if x <= jm else jm for x in rr[:i]) + rr[i:]
                    opts.add(gval(nr))
        v = 0
        while v in opts:
            v += 1
        memo[key] = v
    memo[r] = v
    return v


def central(lam, n):
    d = sum(1 for i, x in enumerate(lam) if x >= i + 1)
    if 2 * (d + 1) > n + 1:
        return 0
    lam_d1 = lam[d] if d < len(lam) else 0
    lam_d = lam[d - 1] if d >= 1 else n + 1
    return 1 if (lam_d1 == d and lam_d >= d + 1) else 0


def self_conjugate_in_staircase(n):
    def rec(i, prev, lam):
        if i > n:
            yield tuple(lam)
            return
        for v in range(min(prev, n + 1 - i), -1, -1):
            lam.append(v)
            yield from rec(i + 1, v, lam)
            lam.pop()
    for lam in rec(1, n, []):
        conj = tuple(sum(1 for x in lam if x > c) for c in range(n))
        if conj == lam:
            yield lam


if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    nmax = int(sys.argv[1])
    t = time.time()
    for n in range(nmax + 1):
        val = gval(tuple([n] * n)) if n else 0
        print(f"a({n}) = {val}   [{time.time()-t:.0f}s, memo {len(memo)}]", flush=True)
    if nmax % 2 == 1:
        n = nmax
        tot = bad = 0
        for lam in self_conjugate_in_staircase(n):
            tot += 1
            v = gval(tuple(n - x for x in lam))
            if v != central(lam, n):
                bad += 1
                if bad <= 20:
                    print("RULE FAILS", [x for x in lam if x], "value", v, "rule", central(lam, n))
        print(f"n={n}: {tot} symmetric positions, {bad} rule failures [{time.time()-t:.0f}s]")
