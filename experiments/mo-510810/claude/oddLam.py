"""Odd m = 2h+1 (MO 510810).  The first-return map Lam of R to the L-points
{(a,i) : 1 <= a <= h, 1 <= i <= h}, in closed form (derived by hand from the
u-form in oddL.py):
  a = 1:   (1,1)->(1,2); (1,2)->(3,1); (1,3)->(1,1); (1,i)->(i-1,2) for i >= 4
  a = 2:   (2,1)->(2,3); (2,2)->(2,1); (2,3)->(1,4); (2,i)->(i,1)   for i >= 4
  3 <= a <= h-1:  i <= a-3 or i = a-1 -> (a, i+2);   i = a-2 -> (a-1, a-1);
                  i = a or i >= a+2   -> (a-2, i);   i = a+1 -> (a-1, a+2),
                  except (h-1, h) -> (h, h-1)
  a = h:   i = h-2 -> (h-1,h-1);  i = h -> (h-2,h);  other i -> (h, i+1)
(1) checks this against the true first return of R (oddRcheck.conj) for MMIN..MMAX;
(2) checks Lam is one cycle of length h^2 and prints the return map of Lam to the
    slice {a <= 2}, with the excursion lengths.
Usage: python experiments/mo-510810/claude/oddLam.py MMIN MMAX [show_m]
"""
import sys
sys.path.insert(0, __file__.rsplit("oddLam.py", 1)[0])
from oddRcheck import conj  # noqa: E402


def lam(h, a, i):
    if a == 1:
        if i <= 3:
            return {1: (1, 2), 2: (3, 1), 3: (1, 1)}[i]
        return (i - 1, 2)
    if a == 2:
        if i <= 3:
            return {1: (2, 3), 2: (2, 1), 3: (1, 4)}[i]
        return (i, 1)
    if a < h:
        if (a, i) == (h - 1, h):
            return (h, h - 1)
        if i <= a - 3 or i == a - 1:
            return (a, i + 2)
        if i == a - 2:
            return (a - 1, a - 1)
        if i == a + 1:
            return (a - 1, a + 2)
        return (a - 2, i)
    if i == h - 2:
        return (h - 1, h - 1)
    if i == h:
        return (h - 2, h)
    return (h, i + 1)


def p_closed(h, a, i):
    """Conjectured first return of Lam to S = {a <= 2} (h >= 4)."""
    if (a, i) in ((1, 1), (1, 2), (2, 2), (2, 1), (2, 3)):
        return {(1, 1): (1, 2), (1, 2): (2, 2), (2, 2): (2, 1), (2, 1): (2, 3),
                (2, 3): (1, 4)}[(a, i)]
    if a == 1 and i % 2 == 1:
        return (1, i - 2)
    if a == 1:                       # i even >= 4
        return (2, i + 1) if i + 1 <= h else (2, h)
    if i % 2 == 1:                   # a = 2, i odd >= 5
        return (2, i - 1)
    return (1, i + 2) if i + 2 <= h else (1, h - 1 if h % 2 == 0 else h)


def check_p(h):
    S = [(a, i) for a in (1, 2) for i in range(1, h + 1)]
    for s in S:
        x = lam(h, *s)
        while x[0] > 2:
            x = lam(h, *x)
        if x != p_closed(h, *s):
            return False
    return True


def true_lam(m, a, i):
    h = m // 2
    y = conj(m, (a - 1) % m, i)
    while not (1 <= y[0] <= h):
        y = conj(m, (y[0] - 1) % m, y[1])
    return y


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    show = int(sys.argv[3]) if len(sys.argv) > 3 else None
    for m in range(lo | 1, hi + 1, 2):
        h = m // 2
        bad = [(a, i) for a in range(1, h + 1) for i in range(1, h + 1)
               if lam(h, a, i) != true_lam(m, a, i)]
        x, n = (1, 1), 0
        while True:
            x = lam(h, *x)
            n += 1
            if x == (1, 1):
                break
        print("m=%d h=%d formula %s, Lam-cycle of (1,1): %d of %d, slice map %s" %
              (m, h, "OK" if not bad else "FAIL %s" % bad[:6], n, h * h,
               "OK" if h < 4 or check_p(h) else "FAIL"))
    if show:
        h = show // 2
        for s in [(a, i) for a in (1, 2) for i in range(1, h + 1)]:
            x, path = lam(h, *s), []
            while x[0] > 2:
                path.append(x)
                x = lam(h, *x)
            print("(%d,%d) -> (%d,%d)  [%d steps] via %s" %
                  (s[0], s[1], x[0], x[1], len(path) + 1,
                   " ".join("%d,%d" % p for p in path)))


if __name__ == "__main__":
    main()
