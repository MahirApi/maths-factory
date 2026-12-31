"""Round 2: check the *interval* (proof-ready) version of the two-family covering argument.

n vertices, j = n - 2, window t in (C(j,3), C(j+1,3)], write t = C(j,3) + r, 1 <= r <= C(j,2),
or Delta = C(n,3) - t, so C(n-1,2) <= Delta < C(n-1,2) + C(j,2).

Family B (K_j + v~A + w~B + edge vw, |A|=a, |B|=b, |A∩B|=c, b <= min(a, j-a), c <= b):
  r = C(a,2) + C(b,2) + c.  For fixed a, b ranges over [0, min(a,j-a)], c over [0,b], so
  r covers [C(a,2), C(a,2) + C(min(a,j-a)+1, 2)].  These chain while C(min(a,j-a)+1,2) >= a-1.
  B_reach = C(a1,2) + C(min(a1,j-a1)+1,2) where a1 is the last a of the unbroken chain.

Family S (K_n minus [spider: centre degree k, beta <= k legs of length 2] minus mu disjoint edges):
  e = k + beta + mu, P = C(k,2) + beta, Delta = (n-2) e - P, vertices 1 + k + beta + 2 mu <= n.
  For fixed e, with s = max(0, 2e+1-n) and K = floor(e/2), the values k in [s, K], beta in [0,k]
  give P in [C(s,2), C(K+1,2)] (each k gives [C(k,2), C(k+1,2)]; need s <= K).
  So Delta covers I_e = [(n-2)e - C(K+1,2), (n-2)e - C(s,2)].
  Chain from e0 = ceil((n-1)/2) (I_e0 contains C(n-1,2) when C(K0+1,2) >= (n-2)/2), upward while
  the next interval's lower end <= current upper end + 1.  S_reach = last upper end.

Need: B_reach >= C(j,2) - (S_reach - C(n-1,2))  (so r in [1, B_reach] by B, the rest by S).
Usage: python intervals.py N   (default 3000).  Prints failing n and the margin trend.
"""
import sys
from math import comb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000


def b_reach(j):
    a = 0
    # interval for a reaches C(a,2) + L(a); it chains to a+1 iff L(a) >= a - 1
    while a + 1 <= j and comb(min(a, j - a) + 1, 2) >= a - 1:
        a += 1
    return comb(a, 2) + comb(min(a, j - a) + 1, 2)


def s_interval(n, e):
    s = max(0, 2 * e + 1 - n)
    K = e // 2
    if s > K:
        return None
    return ((n - 2) * e - comb(K + 1, 2), (n - 2) * e - comb(s, 2))


def s_reach(n):
    target = comb(n - 1, 2)
    e = (n - 1 + 1) // 2  # ceil((n-1)/2)
    iv = s_interval(n, e)
    if iv is None or not (iv[0] <= target <= iv[1]):
        return None
    hi = iv[1]
    while True:
        nxt = s_interval(n, e + 1)
        if nxt is None or nxt[0] > hi + 1:
            return hi
        hi = max(hi, nxt[1])
        e += 1


fails = []
for n in range(4, N + 1):
    j = n - 2
    B = b_reach(j)
    S = s_reach(n)
    if S is None:
        fails.append((n, "S start"))
        continue
    need = comb(j, 2) - (S - comb(n - 1, 2))
    margin = B - need
    if margin < 0:
        fails.append((n, margin))
    if n in (10, 20, 50, 100, 200, 500, 1000, 2000, 3000):
        print(n, "B_reach", B, "S covers r >=", need, "margin", margin)
print("failures (n, margin):", fails)
