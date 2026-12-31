"""Probe for MathOverflow 510810: is T_m a single m^3-cycle on (Z/mZ)^3?

Marking rule (quoted from the question): h = floor(m/2); mark every cell (b,c)
with 0 <= b < h and h <= c < m; mark the cells (b, m-1-b) with h < b < m; if m
is odd, unmark (0,h) and mark (m-1,h) instead.
T(a,b,c) = (b,c,a) if (b,c) marked, else (b,c,a+1).
Usage: python experiments/mo-510810/claude/cycle.py [M_MAX]
"""
import sys


def marked_set(m):
    h = m // 2
    s = set()
    for b in range(h):
        for c in range(h, m):
            s.add((b, c))
    for b in range(h + 1, m):
        s.add((b, m - 1 - b))
    if m % 2 == 1:
        s.discard((0, h))
        s.add((m - 1, h))
    return s


def cycle_len(m):
    mk = marked_set(m)
    mark = [[(b, c) in mk for c in range(m)] for b in range(m)]
    a = b = c = 0
    n = 0
    while True:
        if mark[b][c]:
            a, b, c = b, c, a
        else:
            a, b, c = b, c, (a + 1) % m
        n += 1
        if a == 0 and b == 0 and c == 0:
            return n


def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    bad = []
    for m in range(1, M + 1):
        L = cycle_len(m)
        if L != m ** 3:
            bad.append((m, L))
            print("m=%d: cycle length %d != %d" % (m, L, m ** 3))
    print("checked m=1..%d; failures: %s" % (M, bad if bad else "none"))


if __name__ == "__main__":
    main()
