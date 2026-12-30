"""General a: test the staircase row-shift phi(l)_i = l_i + (a - i) for l_i > 0 (zero rows stay zero)
from ideals of R = [a]x[b] (row lengths l_1 >= ... >= l_a) to ideals of T (row i = (i,i..n-i)).
An R-ideal is 'good' if phi(l) and phi(rho l) are T-ideals, phi commutes with rowmotion there and
preserves antichain size. Report: number of good ideals, R-orbits entirely good, and for the bad
orbits the minimum over the orbit of the number of nonzero rows (is every bad orbit one that passes
through an ideal with at most r nonzero rows?). Also report how many good R-orbits have a necklace
equal to that of their image T-orbit (automatic if all good).
Usage: python experiments/mo-521121/claude/shift_general.py A B
"""
import os
import sys
from collections import Counter
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from convex_order import build  # noqa: E402

a = int(sys.argv[1])
b = int(sys.argv[2])
n = a + b
Rp = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
Tp = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]


def setup(P, rowstart):
    idx, down, sdown, sup = build(P)
    full = (1 << len(P)) - 1

    def tomask(ls):
        x = 0
        for i, L in enumerate(ls, start=1):
            for j in range(L):
                x |= 1 << idx[(i, rowstart(i) + j)]
        return x

    def fromask(x):
        return tuple(sum(1 for (i2, j2) in P if i2 == i and (x >> idx[(i2, j2)]) & 1) for i in range(1, a + 1))

    def rho(I):
        C = full & ~I
        newI = 0
        y = C
        while y:
            low = y & -y
            t = low.bit_length() - 1
            if not (sdown[t] & C):
                newI |= down[t]
            y ^= low
        return newI

    def size(I):
        cnt = 0
        y = I
        while y:
            low = y & -y
            t = low.bit_length() - 1
            if not (sup[t] & I):
                cnt += 1
            y ^= low
        return cnt

    return tomask, fromask, rho, size


tR, fR, rhoR, szR = setup(Rp, lambda i: 1)
tT, fT, rhoT, szT = setup(Tp, lambda i: i)


def inT(m):
    for i in range(a):
        if not (0 <= m[i] <= n - 2 * (i + 1) + 1):
            return False
    for i in range(a - 1):
        if m[i + 1] > 0 and m[i + 1] > m[i] - 1:
            return False
    return True


def phi(l):
    return tuple(l[i] + (a - 1 - i) if l[i] > 0 else 0 for i in range(a))


Rid = [l for l in product(range(b + 1), repeat=a) if all(l[i] >= l[i + 1] for i in range(a - 1))]


def good(l):
    m = phi(l)
    if not inT(m):
        return False
    rl = fR(rhoR(tR(l)))
    if not inT(phi(rl)):
        return False
    if fT(rhoT(tT(m))) != phi(rl):
        return False
    return szR(tR(l)) == szT(tT(m))


seen = set()
orbits = []
for l in Rid:
    if l in seen:
        continue
    orb = []
    x = tR(l)
    while True:
        y = fR(x)
        if y in seen:
            break
        seen.add(y)
        orb.append(y)
        x = rhoR(x)
    orbits.append(orb)

G = {l for l in Rid if good(l)}
goodorb = [o for o in orbits if all(x in G for x in o)]
badorb = [o for o in orbits if not all(x in G for x in o)]
minrows = Counter(min(sum(1 for v in x if v > 0) for x in o) for o in badorb)
minrows_all = Counter(min(sum(1 for v in x if v > 0) for x in o) for o in orbits)
print("a=%d b=%d ideals=%d good=%d orbits=%d good-orbits=%d (%d ideals) bad-orbits=%d"
      % (a, b, len(Rid), len(G), len(orbits), len(goodorb), sum(len(o) for o in goodorb), len(badorb)))
print("  min #nonzero rows over orbit: bad %s ; all %s" % (dict(sorted(minrows.items())), dict(sorted(minrows_all.items()))))
