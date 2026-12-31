"""Round 3: a finer *interval* covering check, meant as the finite part of a Lean proof.

n vertices, j = n - 2. Window: t = C(j,3) + r, 1 <= r <= C(j,2); Delta = C(n,3) - t, so
C(n-1,2) <= Delta <= C(n-1,2) + C(j,2) - 1.

Family B (K_j + v~A + w~B + edge vw, |A| = a, |B| = b <= a, |A cap B| = c):
  r = C(a,2) + C(b,2) + c, with c in [max(0, a+b-j), b].  One interval per (a, b).
Family S (K_n minus H, H = spider with centre degree k and beta <= k legs of length 2, plus mu
  disjoint edges; e = k + beta + mu edges, vertices 1 + k + beta + 2 mu <= n, triangle-free):
  Delta = (n-2) e - C(k,2) - beta.  For fixed (e, k), beta runs over an interval
  [max(0, 2e+1-n-k), min(k, e-k)], so Delta runs over one interval.  One interval per (e, k).

For each n, all these intervals (as r-intervals) are sorted and merged; we check that [1, C(j,2)]
is covered.  Prints every failing n with its uncovered r values.
The optional mode "coarse" keeps only one interval per a (B) and per e (S), as in intervals.py.
Usage: python intervals2.py N [coarse]
"""
import sys
from math import comb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
COARSE = len(sys.argv) > 2 and sys.argv[2] == "coarse"


def intervals(n):
    j = n - 2
    out = []
    for a in range(0, j + 1):
        for b in range(0, a + 1):
            lo_c = max(0, a + b - j)
            if lo_c <= b:
                out.append((comb(a, 2) + comb(b, 2) + lo_c, comb(a, 2) + comb(b, 2) + b))
    top = comb(n, 3) - comb(j, 3)  # r = top - Delta
    for e in range(0, n):  # e <= k + beta + mu <= n - 1 by the vertex budget
        for k in range(0, e + 1):
            lo_b = max(0, 2 * e + 1 - n - k)
            hi_b = min(k, e - k)
            if lo_b > hi_b:
                continue
            d_hi = (n - 2) * e - comb(k, 2) - lo_b
            d_lo = (n - 2) * e - comb(k, 2) - hi_b
            out.append((top - d_hi, top - d_lo))
    return out


def merged_cover(ivs, lo, hi):
    """Return the list of uncovered integers in [lo, hi] (capped at 20)."""
    ivs = sorted(ivs)
    cur = lo  # first integer not yet covered
    missing = []
    for (x, y) in ivs:
        if y < cur:
            continue
        if x > cur:
            for m in range(cur, min(x, hi + 1)):
                missing.append(m)
                if len(missing) > 20:
                    return missing
        cur = max(cur, y + 1)
        if cur > hi:
            break
    for m in range(cur, hi + 1):
        missing.append(m)
        if len(missing) > 20:
            break
    return missing


def coarse_intervals(n):
    j = n - 2
    out = []
    for a in range(0, j + 1):
        m = min(a, j - a)
        out.append((comb(a, 2), comb(a, 2) + comb(m + 1, 2)))
    top = comb(n, 3) - comb(j, 3)
    for e in range(0, 2 * n):
        s = max(0, 2 * e + 1 - n)
        K = e // 2
        if s <= K:
            out.append((top - ((n - 2) * e - comb(s, 2)), top - ((n - 2) * e - comb(K + 1, 2))))
    return out


fails = []
for n in range(4, N + 1):
    j = n - 2
    ivs = coarse_intervals(n) if COARSE else intervals(n)
    miss = merged_cover(ivs, 1, comb(j, 2))
    if miss:
        fails.append(n)
        print("n =", n, "uncovered r:", miss)
print("mode", "coarse" if COARSE else "fine", "range n = 4 ..", N, "failing n:", fails)
