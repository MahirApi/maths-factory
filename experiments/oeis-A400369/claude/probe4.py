"""Probe 4 for OEIS A400369: union of the clique-based two-vertex family
(probe.py / probe2.py) and the complement-of-forest family S (probe3.py).

For each n, report the t in (C(n-2,3), C(n-1,3)] missed by both, and for the
two-vertex family alone also its misses in that window.

Run: python experiments/oeis-A400369/claude/probe4.py [NMAX]
"""
from math import comb
import sys

from probe2 import two_vertex_values
from probe3 import family_s


def sanity(nsmall=6):
    """Every value the formulas claim must be a real triangle count: compare
    with brute force over all labelled graphs on <= nsmall vertices."""
    from probe import exact_T
    T = exact_T(nsmall)
    for n in range(4, nsmall + 1):
        fam = family_s(n) | {comb(n - 2, 3) + r for r in two_vertex_values(n - 2)}
        assert fam <= T[n], (n, sorted(fam - T[n]))
    print("sanity: family values are genuine triangle counts for n = 4..%d" % nsmall)


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    sanity()
    bad = []
    for n in range(4, nmax + 1):
        j = n - 2
        v = family_s(n) | {comb(j, 3) + r for r in two_vertex_values(j)}
        miss = [t for t in range(comb(n - 2, 3) + 1, comb(n - 1, 3) + 1)
                if t not in v]
        if miss:
            bad.append((n, miss))
    print("union failures (n, missing t):", bad)
    print("checked n = 4..%d" % nmax)


if __name__ == "__main__":
    main()
