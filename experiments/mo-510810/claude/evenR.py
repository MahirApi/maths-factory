"""Even m = 2h (MO 510810). Y = fibres of the antidiagonal cells (b, m-1-b),
h < b < m, written (a, i) with i = b - h in [1, h-1].
Checks the conjectured closed form of the first-return map R_block of the
BLOCK-ONLY rule to Y (cases 1-6 below), for m in a range, and that the total
return time is m^3. The full rule's return map is R(a,i) = R_block(a-1, i).
Then computes the first-return map of R to the slice Z = {(a,i): a = 0}.

Conjectured R_block(a, i):
 1. a = 0:              i = 1 -> (m-2, 1);  i >= 2 -> (m-1, i-1)
 2. 1 <= a < i:         (m-1-i, a)
 3. i <= a <= h-2:      (m-2-i, a+1)
 4. h-1 <= a <= m-2-i:  (i-1, m-2-a)
 5. m-1-i <= a <= m-2:  (i, m-1-a)
 6. a = m-1:            i < h-1 -> (m-2, i+1);  i = h-1 -> (m-1, h-1)
Usage: python experiments/mo-510810/claude/evenR.py MMIN MMAX
"""
import sys


def step(m, mk, x):
    a, b, c = x
    return (b, c, a) if mk(b, c) else (b, c, (a + 1) % m)


def block_return(m):
    h = m // 2

    def mk(b, c):
        return b < h <= c

    def iny(b, c):
        return h < b < m and c == m - 1 - b

    res, times = {}, {}
    for i in range(1, h):
        b = h + i
        for a in range(m):
            x = step(m, mk, (a, b, m - 1 - b))  # bump (block-only rule)
            t = 1
            while not iny(x[1], x[2]):
                x = step(m, mk, x)
                t += 1
            res[(a, i)] = (x[0], x[1] - h)
            times[(a, i)] = t
    return res, times


def conj(m, a, i):
    h = m // 2
    if a == 0:
        return (m - 2, 1) if i == 1 else (m - 1, i - 1)
    if 1 <= a < i:
        return (m - 1 - i, a)
    if i <= a <= h - 2:
        return (m - 2 - i, a + 1)
    if h - 1 <= a <= m - 2 - i:
        return (i - 1, m - 2 - a)
    if m - 1 - i <= a <= m - 2:
        return (i, m - 1 - a)
    return (m - 2, i + 1) if i < h - 1 else (m - 1, h - 1)


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for m in range(lo, hi + 1, 2):
        h = m // 2
        res, times = block_return(m)
        ok = all(res[k] == conj(m, *k) for k in res)
        tot = sum(times.values())
        # single-cycle check of R(a,i) = R_block(a-1,i)
        x, n = (0, 1), 0
        while True:
            x = conj(m, (x[0] - 1) % m, x[1])
            n += 1
            if x == (0, 1):
                break
        print("m=%d formula %s total=%d m^3=%d R-cycle %d of %d" %
              (m, "OK" if ok else "FAIL", tot, m ** 3, n, m * (h - 1)))


if __name__ == "__main__":
    main()
