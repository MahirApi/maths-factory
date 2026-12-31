"""Pattern of the return map of T_m (MO 510810) to the slice S = {(0,0,c)}.
For each m in a range: the permutation c -> c' of S, the return times, and a
check of the conjectured closed form for even m:
  0->1, 1->2, c->c+2 (2<=c<=m-3), m-2->3, m-1->0.
Also checks that every T-orbit meets S (i.e. the sum of return times is m^3),
which is what makes "slice permutation is one m-cycle" equivalent to the claim.
Usage: python experiments/mo-510810/claude/slicepat.py MMIN MMAX [verbose]
"""
import sys
sys.path.insert(0, __file__.rsplit("slicepat.py", 1)[0])
from cycle import marked_set  # noqa: E402


def slice_map(m):
    mk = marked_set(m)
    mark = [[(b, c) in mk for c in range(m)] for b in range(m)]
    perm, times = [], []
    for c0 in range(m):
        a, b, c = 0, 0, c0
        n = 0
        while True:
            a, b, c = (b, c, a) if mark[b][c] else (b, c, (a + 1) % m)
            n += 1
            if a == 0 and b == 0:
                break
        perm.append(c)
        times.append(n)
    return perm, times


def even_conj(m):
    p = [0] * m
    p[0], p[1] = 1, 2
    for c in range(2, m - 2):
        p[c] = c + 2
    p[m - 2], p[m - 1] = 3, 0
    return p


def odd1_conj(m):
    """m = 1 mod 4, m >= 9, h = (m-1)/2."""
    h = m // 2
    p = [0] * m
    for c in range(h):
        p[c] = c + 1
    p[h] = h + 3
    p[h + 1] = h + 2
    for c in range(h + 2, m - 2):
        p[c] = c + 2
    p[m - 2], p[m - 1] = h + 1, 0
    return p


def odd3_conj(m):
    """m = 3 mod 4, m >= 7, h = (m-1)/2."""
    h = m // 2
    p = [0] * m
    for c in range(h + 2):
        p[c] = c + 1
    for c in range(h + 2, m - 2):
        p[c] = c + 2
    p[m - 2], p[m - 1] = h + 3, 0
    return p


def is_one_cycle(p):
    x, n = 0, 0
    while True:
        x = p[x]
        n += 1
        if x == 0:
            return n == len(p)


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    verbose = len(sys.argv) > 3
    for m in range(lo, hi + 1):
        perm, times = slice_map(m)
        total = sum(times)
        tag = ""
        if m % 2 == 0 and m >= 6:
            tag = "even-conj %s" % ("OK" if perm == even_conj(m) else "FAIL")
        elif m % 4 == 1 and m >= 9:
            tag = "odd1-conj %s" % ("OK" if perm == odd1_conj(m) else "FAIL")
        elif m % 4 == 3 and m >= 7:
            tag = "odd3-conj %s" % ("OK" if perm == odd3_conj(m) else "FAIL")
        tag += " one-cycle=%s" % is_one_cycle(perm)
        print("m=%d sum_times=%d m^3=%d %s" % (m, total, m ** 3, tag))
        if verbose:
            print("   perm ", perm)
            print("   times", times)


if __name__ == "__main__":
    main()
