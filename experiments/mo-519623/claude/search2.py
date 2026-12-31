"""Extended search for mo-519623: a^(a+b) + b^(b+c) = c^(c+a), positive integers.

Uses the orderings proved in Lean (ClaudeReductions.lean, ClaudeSlices.lean):
any solution has b < c, a != c, and either
  Case 1: 2 <= a <= b < c, or
  Case 2: 2 <= b < c < a.

Case 1: a^(a+b) <= b^(b+c) (smaller base, smaller exponent), so
  b^(b+c) < c^(c+a) <= 2 b^(b+c), i.e. (c+a) ln c in [(b+c) ln b, (b+c) ln b + ln 2].
  Since ln c > ln 2, a is pinned (at most one integer) by (b, c).  Loop over c <= N, b < c.
Case 2: b^(b+c) < c^(b+c) <= c^(c+a-2) < c^(c+a)/2 (as b+c <= 2c-1 <= c+a-2), so the
  dominant term is a^(a+b): (a+b) ln a in [(c+a) ln c - ln 2, (c+a) ln c], so b is pinned
  (ln a > ln 2) by (a, c).  Loop over a <= N, c < a.
Every candidate passing the float window (tolerance 1e-7) is tested mod 2^61-1, and any
hit mod P is verified with exact big integers.  Standard library only.

Usage: python experiments/mo-519623/claude/search2.py N
Searches case 1 with c <= N and case 2 with a <= N (other variables are then smaller).
"""
import math
import sys
import time

P = (1 << 61) - 1
EPS = 1e-7
LN2 = math.log(2)


def exact(a, b, c):
    if (pow(a, a + b, P) + pow(b, b + c, P) - pow(c, c + a, P)) % P != 0:
        return False
    return a ** (a + b) + b ** (b + c) == c ** (c + a)


def case1(N, L):
    cands = 0
    sols = []
    for c in range(3, N + 1):
        Lc = L[c]
        # smallest b with (b+c) ln b >= (c+2) ln c - ln2 - eps  (needed for a >= 2)
        target = (c + 2) * Lc - LN2 - EPS
        lo, hi = 2, c
        while lo < hi:
            mid = (lo + hi) // 2
            if (mid + c) * L[mid] >= target:
                hi = mid
            else:
                lo = mid + 1
        for b in range(lo, c):
            S = (b + c) * L[b]
            a = math.ceil((S - EPS) / Lc - c)
            if a < 2 or a > b:
                continue
            if (c + a) * Lc <= S + LN2 + EPS:
                cands += 1
                if exact(a, b, c):
                    sols.append((a, b, c))
    return cands, sols


def case2(N, L):
    cands = 0
    sols = []
    for a in range(4, N + 1):
        La = L[a]
        # smallest c with (c+a) ln c >= (a+2) ln a - eps  (needed for b >= 2)
        target = (a + 2) * La - EPS
        lo, hi = 3, a
        while lo < hi:
            mid = (lo + hi) // 2
            if (mid + a) * L[mid] >= target:
                hi = mid
            else:
                lo = mid + 1
        for c in range(lo, a):
            R = (c + a) * L[c]
            b = math.floor((R + EPS) / La - a)
            if b < 2 or b >= c:
                continue
            if (a + b) * La >= R - LN2 - EPS:
                cands += 1
                if exact(a, b, c):
                    sols.append((a, b, c))
    return cands, sols


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    L = [0.0] + [math.log(x) for x in range(1, N + 1)]
    t0 = time.time()
    c1, s1 = case1(N, L)
    t1 = time.time()
    print("case 1 (2<=a<=b<c<=%d): candidates %d, solutions %s, %.1f s" % (N, c1, s1, t1 - t0))
    c2, s2 = case2(N, L)
    t2 = time.time()
    print("case 2 (2<=b<c<a<=%d): candidates %d, solutions %s, %.1f s" % (N, c2, s2, t2 - t1))


if __name__ == "__main__":
    main()
