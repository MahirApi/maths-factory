"""Check the conjectured closed forms of the base-rule return times t(a,i) to Y
(MO 510810), for even m (block-only rule, see evenR.py) and odd m (see
oddRcheck.py), and that they sum to m^3 (so the excursions tile the cube).
Usage: python experiments/mo-510810/claude/timecheck.py MMIN MMAX
"""
import sys
sys.path.insert(0, __file__.rsplit("timecheck.py", 1)[0])
from evenR import block_return, conj as conj_even  # noqa: E402
from oddR import base_return  # noqa: E402
from oddRcheck import conj as conj_odd  # noqa: E402


def t_even(m, a, i):
    h = m // 2
    if a == 0:
        return 18 * h - 6 if i == 1 else 9 * h - 3 * i
    if a < i:
        return 6 * h - 1 - 3 * i
    if a <= h - 2:
        return 6 * h - 4 - 3 * a
    if a <= m - 2 - i:
        return 3 * h + 1 + 3 * i
    if a <= m - 2:
        return 9 * h - 2 - 3 * a
    return 9 * h - 3 - 3 * i if i < h - 1 else 6 * h + 2


def t_odd(m, a, i):
    h = m // 2
    if a == 0:
        return 6 * h + 5 if i == 1 else (6 * h - 4 if i == 2 else 9 * h + 6 - 3 * i)
    if a <= h - 1:
        if (a, i) == (h - 1, h):
            return 6 * h + 4
        if a <= i - 3 or a == i - 1:
            return 6 * h + 5 - 3 * i
        if a == i - 2:
            return 6 * h - 4 - 3 * a
        return 6 * h - 1 - 3 * a
    if (a, i) == (h, h):
        return 3 * h + 2
    if (a, i) == (m - 1, 1):
        return 9 * h
    if (a, i) == (m - 1, h):
        return 6 * h + 5
    if i == h and a >= h + 2:
        return 9 * h + 4 - 3 * a
    if a <= m - 2 - i:
        return 3 * h + 1 + 3 * i
    if a == m - i:
        return 9 * h + 1 - 3 * a
    return 9 * h + 4 - 3 * a


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    allok = True
    for m in range(lo, hi + 1):
        if m % 2 == 0:
            res, times = block_return(m)
            tf, cf = t_even, conj_even
        else:
            res, times = base_return(m)
            tf, cf = t_odd, conj_odd
        bad_t = [k for k in times if times[k] != tf(m, *k)]
        bad_r = [k for k in res if res[k] != cf(m, *k)]
        s = sum(tf(m, *k) for k in times)
        ok = not bad_t and not bad_r and s == m ** 3
        allok &= ok
        if not ok:
            print("m=%d bad_t=%s bad_r=%s sum=%d m^3=%d" % (m, bad_t[:5], bad_r[:5], s, m ** 3))
    print("m=%d..%d: %s" % (lo, hi, "all formulas OK, sums = m^3" if allok else "FAILURES above"))


if __name__ == "__main__":
    main()
