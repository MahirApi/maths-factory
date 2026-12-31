"""Odd m = 2h+1 (MO 510810): check the conjectured closed form of the base
return map Rbase to the antidiagonal fibres Y (see oddR.py), the total time m^3,
and that R(a,i) = Rbase(a-1,i) is one cycle on Z_m x [1,h].

Conjectured Rbase(a, i), 1 <= i <= h:
 1. a = 0:  i = 1 -> (0,1);  i = 2 -> (m-3,1);  i >= 3 -> (m-1, i-1)
 2. 1 <= a <= h-1:  a <= i-3 or a = i-1 -> (m-i, a);  otherwise -> (m-1-i, a+1)
 3. h <= a <= m-1:  (h,h) -> (h,h);  (m-1,1) -> (m-1,1);  (m-1,h) -> (m-1,h);
    i = h, h+2 <= a <= m-2 -> (h, m-1-a);
    otherwise a <= m-2-i or a = m-i -> (i-1, m-1-a);  otherwise -> (i, m-a)
Usage: python experiments/mo-510810/claude/oddRcheck.py MMIN MMAX
"""
import sys
sys.path.insert(0, __file__.rsplit("oddRcheck.py", 1)[0])
from oddR import base_return  # noqa: E402


def conj(m, a, i):
    h = m // 2
    if a == 0:
        return (0, 1) if i == 1 else ((m - 3, 1) if i == 2 else (m - 1, i - 1))
    if a <= h - 1:
        return (m - i, a) if (a <= i - 3 or a == i - 1) else (m - 1 - i, a + 1)
    if (a, i) in ((h, h), (m - 1, 1), (m - 1, h)):
        return (a, i)
    if i == h and a >= h + 2:
        return (h, m - 1 - a)
    return (i - 1, m - 1 - a) if (a <= m - 2 - i or a == m - i) else (i, m - a)


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for m in range(lo | 1, hi + 1, 2):
        h = m // 2
        res, times = base_return(m)
        bad = [k for k in res if res[k] != conj(m, *k)]
        x, n = (0, 1), 0
        while True:
            x = conj(m, (x[0] - 1) % m, x[1])
            n += 1
            if x == (0, 1):
                break
        print("m=%d formula %s total=%d/%d R-cycle %d of %d" %
              (m, "OK" if not bad else "FAIL %s" % bad[:6], sum(times.values()),
               m ** 3, n, m * h))


if __name__ == "__main__":
    main()
