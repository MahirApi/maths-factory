"""Probe 3 for OEIS A400369: complements of sparse graphs.

For a graph H on n vertices with e edges, P = sum_v C(deg_H v, 2) cherries
(paths of length 2) and T_H triangles, the complement G = K_n - H has
    t(G) = C(n,3) - (n-2) e + P - T_H
triangles (inclusion-exclusion over the triples hit by an H-edge).

Family S (H a forest): a "spider" with centre degree k, beta of whose legs
have length 2 (beta <= k), plus mu disjoint single edges, plus pi disjoint
paths with 2 edges.  Then
    e = k + beta + mu + 2 pi,  P = C(k,2) + beta + pi,
    vertices used = (k>0)*(1 + k) + beta + 2 mu + 3 pi <= n.

Target: for each n, every t in (C(n-2,3), C(n-1,3)] (the part not given by
induction plus an isolated vertex).  We report the t that family S misses,
and the t missed by S together with the two families of probe.py/probe2.py.

Example: n = 11, t = 116 (missed by both earlier families) is K_11 minus
{ux, uy, uz, xw, yw', ab}: e = 6, P = 3 + 1 + 1 = 5, t = 165 - 54 + 5 = 116.

Run: python experiments/oeis-A400369/claude/probe3.py [NMAX]
"""
from math import comb
import sys


def family_s(n):
    vals = set()
    for k in range(0, n):
        base_v = (1 + k) if k > 0 else 0
        if base_v > n:
            break
        for beta in range(0, k + 1):
            if base_v + beta > n:
                break
            for mu in range(0, (n - base_v - beta) // 2 + 1):
                rest = n - base_v - beta - 2 * mu
                for pi in range(0, rest // 3 + 1):
                    e = k + beta + mu + 2 * pi
                    P = comb(k, 2) + beta + pi
                    vals.add(comb(n, 3) - (n - 2) * e + P)
    return vals


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    bad = []
    for n in range(4, nmax + 1):
        v = family_s(n)
        miss = [t for t in range(comb(n - 2, 3) + 1, comb(n - 1, 3) + 1)
                if t not in v]
        if miss:
            bad.append((n, miss[:10], len(miss)))
    print("family S failures (n, first missing t, count):")
    for b in bad:
        print("   ", b)
    print("checked n = 4..%d" % nmax)


if __name__ == "__main__":
    main()
