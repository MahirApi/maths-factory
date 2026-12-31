"""Probe for mo-519623: positive integer solutions of a^(a+b) + b^(b+c) = c^(c+a).

For each (a, c) with 1 <= a, c <= N, the value R = (c+a) log c must satisfy
log max(A, B) <= R <= log max(A, B) + log 2, where A = (a+b) log a and
B = (b+c) log b.  max(A, B) is nondecreasing in b, so the admissible b form an
interval found by binary search.  Each candidate is then checked exactly with
Python integers (after a cheap modular test).  Standard library only.

Usage: python experiments/mo-519623/claude/probe.py [N]
"""
import math
import sys
import time

P = (1 << 61) - 1


def exact(a, b, c):
    if pow(a, a + b, P) + pow(b, b + c, P) - pow(c, c + a, P) not in (0, P, -P):
        return False
    return a ** (a + b) + b ** (b + c) == c ** (c + a)


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    t0 = time.time()
    la = [0.0] + [math.log(x) for x in range(1, N + 1)]
    eps = 1e-7
    ln2 = math.log(2)
    sols = []
    cands = 0
    for a in range(1, N + 1):
        for c in range(1, N + 1):
            R = (c + a) * la[c]

            def m(b):
                return max((a + b) * la[a], (b + c) * la[b])

            # smallest b with m(b) >= R - ln2 - eps
            lo, hi = 1, N + 1
            while lo < hi:
                mid = (lo + hi) // 2
                if m(mid) >= R - ln2 - eps:
                    hi = mid
                else:
                    lo = mid + 1
            b = lo
            while b <= N and m(b) <= R + eps:
                cands += 1
                if exact(a, b, c):
                    sols.append((a, b, c))
                b += 1
    print("N =", N, "candidates tested exactly:", cands)
    print("solutions:", sols)
    print("time %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
