"""Search for a row-shift map phi from ideals of R = [3]x[b] to ideals of T (a = 3) that commutes
with rowmotion and preserves antichain size outside a few orbits (as phi(l1,l2)=(l1+1,l2) does for
a = 2).  Ideals are row-length vectors: R: b >= l1 >= l2 >= l3 >= 0;
T (row i = (i,i..n-i)): m_i <= n-2i+1, and m_{i+1} > 0 implies m_{i+1} <= m_i - 1.
Candidate maps: m_i = l_i + s_i if l_i > 0 else 0 (variant 'z') or m_i = l_i + s_i always (variant 'a').
For each candidate print the number of R ideals where phi is defined, lands in T, commutes with
rowmotion and preserves size ('good'), and whether the good set is a union of R-orbits whose
complement has size equal to the number of ideals in the a=3 differing orbits (2+... ).
Usage: python experiments/mo-521121/claude/a3_shift.py B
"""
import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from convex_order import build  # noqa: E402

b = int(sys.argv[1]) if len(sys.argv) > 1 else 6
a = 3
n = a + b
Rp = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
Tp = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]


def setup(P, rowstart):
    idx, down, sdown, sup = build(P)
    m = len(P)
    full = (1 << m) - 1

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

Rid = [l for l in product(range(b + 1), repeat=3) if l[0] >= l[1] >= l[2]]


def inT(m):
    for i in range(3):
        if not (0 <= m[i] <= n - 2 * (i + 1) + 1):
            return False
    for i in range(2):
        if m[i + 1] > 0 and m[i + 1] > m[i] - 1:
            return False
    return True


# R orbits
orbit_of = {}
orbits = []
for l in Rid:
    if l in orbit_of:
        continue
    orb = []
    x = tR(l)
    while True:
        y = fR(x)
        if y in orbit_of:
            break
        orbit_of[y] = len(orbits)
        orb.append(y)
        x = rhoR(x)
    orbits.append(orb)

results = []
for s in product(range(0, 4), repeat=3):
    for var in "za":
        def phi(l):
            return tuple((l[i] + s[i]) if (var == "a" or l[i] > 0) else 0 for i in range(3))
        good = set()
        for l in Rid:
            m = phi(l)
            if not inT(m):
                continue
            rl = fR(rhoR(tR(l)))
            if not inT(phi(rl)):
                continue
            if fT(rhoT(tT(m))) != phi(rl):
                continue
            if szR(tR(l)) != szT(tT(m)):
                continue
            good.add(l)
        full_orbits = [o for o in orbits if all(x in good for x in o)]
        cover = sum(len(o) for o in full_orbits)
        results.append((cover, len(good), s, var, len(full_orbits)))
results.sort(reverse=True)
print("b=%d #ideals=%d #orbits=%d" % (b, len(Rid), len(orbits)))
for r in results[:8]:
    print("  shift=%s var=%s good=%d ideals in fully-good orbits=%d (%d orbits)" % (r[2], r[3], r[1], r[0], r[4]))
