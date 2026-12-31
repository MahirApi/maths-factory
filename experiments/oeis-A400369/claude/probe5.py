"""Round 2 probe: two simple families that should cover the window (C(n-2,3), C(n-1,3)].

Window: t in (C(n-2,3), C(n-1,3)], n = number of vertices, j = n - 2.

Family B ("bottom", sub-family of the two-vertex family): K_j plus vertices v, w with
  v ~ A (|A| = a), w ~ B (|B| = b), edge vw, |A ∩ B| = c, a + b <= j + c.
  We only use a + b <= j (so c can be anything in [0, min(a,b)]):
  t = C(j,3) + C(a,2) + C(b,2) + c.
  For each a <= j/2, b = a, c in [0,a] gives ... we use the clean interval statement:
  every r in [0, M^2], M = floor(j/2), is C(a,2) + C(b,2) + c with b <= a, a + b <= j, c <= b.

Family S ("top", complement of a spider plus a matching):
  G = K_n minus H, H = spider with centre degree k, beta (<= k) legs of length 2,
  plus mu disjoint edges.  H is a forest; e = k + beta + mu edges, P = C(k,2) + beta cherries,
  vertices used 1 + k + beta + 2 mu (or 2 mu when k = 0) must be <= n.
  t = C(n,3) - (n-2) e + P.

The script checks, for each n in [4, N]:
  1. family B (exact value set) covers r in [0, R_int], R_int from the interval argument;
  2. family S (exact value set) covers every t with C(n-2,3) + R_int < t <= C(n-1,3);
and reports any failure, plus how far each family reaches.
Usage: python probe5.py N  (default 200).  N = 120 takes about 1 minute.
"""
import sys
from math import comb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200


def family_b_values(j):
    vals = set()
    for a in range(j + 1):
        for b in range(a + 1):
            if a + b > j:
                break
            base = comb(a, 2) + comb(b, 2)
            for c in range(b + 1):
                vals.add(base + c)
    return vals


def family_s_values(n, tmin):
    vals = set()
    top = comb(n, 3)
    for k in range(0, n):
        for beta in range(0, k + 1):
            used0 = (1 + k + beta) if k > 0 else 0
            if used0 > n:
                break
            mu_max = (n - used0) // 2
            for mu in range(mu_max + 1):
                e = k + beta + mu
                t = top - (n - 2) * e + comb(k, 2) + beta
                if t < tmin:
                    break
                if t > comb(n - 1, 3):
                    continue
                vals.add(t)
    return vals


bad = []
for n in range(4, N + 1):
    j = n - 2
    M = j // 2
    lo = comb(j, 3)
    hi = comb(n - 1, 3)
    fb = family_b_values(j)
    # interval-argument bound for family B: a <= a1, where C(j-a+1,2) >= a-1 for M < a <= a1
    a1 = M
    while a1 + 1 <= j and comb(j - a1, 2) >= a1:
        a1 += 1
    R_int = comb(a1, 2) + comb(min(a1, j - a1) + 1, 2)
    miss_b = [r for r in range(R_int + 1) if r not in fb]
    fs = family_s_values(n, lo + 1)
    # contiguous coverage of S downward from the top of the window
    T = hi
    while T - 1 in fs and T - 1 > lo:
        T -= 1
    miss_s = [t for t in range(lo + R_int + 1, hi + 1) if t not in fs]
    if miss_b or miss_s:
        bad.append(n)
        print(n, "B misses", miss_b[:5], "S misses", len(miss_s), miss_s[:8])
    if n % 10 == 0 or n < 25:
        print(n, "B covers r <=", R_int, "of", comb(j, 2), "; S covers r >=", T - lo,
              "; overlap", R_int - (T - lo) + 1)
print("checked n = 4 ..", N, "; failing n:", bad)
