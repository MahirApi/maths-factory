"""Search for a section of T_m (MO 510810) whose first-return map looks simple.

Sections: {(a,b,c) : al*a + be*b + ga*c = 0 mod m} for al,be,ga in {-1,0,1} (not all 0),
and the section {(a,b,c) : x = 0} for x one of a, b, c.  For each, report the number of
distinct displacement vectors R(p) - p (in the two free coordinates) and of return times.
Usage: python experiments/mo-510810/claude/sections.py m
"""
import sys
import itertools
sys.path.insert(0, __file__.rsplit("sections.py", 1)[0])
from cycle import marked_set  # noqa: E402


def main():
    m = int(sys.argv[1])
    mk = marked_set(m)
    nxt = {}
    for a in range(m):
        for b in range(m):
            for c in range(m):
                nxt[(a, b, c)] = (b, c, a if (b, c) in mk else (a + 1) % m)
    res = []
    for al, be, ga in itertools.product((-1, 0, 1), repeat=3):
        if (al, be, ga) == (0, 0, 0):
            continue
        f = lambda s: (al * s[0] + be * s[1] + ga * s[2]) % m == 0
        pts = [s for s in nxt if f(s)]
        # free coordinates: drop one coordinate with nonzero coefficient
        drop = [i for i, v in enumerate((al, be, ga)) if v != 0][-1]
        free = [i for i in range(3) if i != drop]
        disp = set()
        times = set()
        for p in pts:
            q = nxt[p]
            n = 1
            while not f(q):
                q = nxt[q]
                n += 1
            disp.add(tuple((q[i] - p[i]) % m for i in free))
            times.add(n)
        res.append((len(disp), len(times), (al, be, ga), len(pts)))
    res.sort()
    for r in res:
        print("coeffs=%s |section|=%d distinct displacements=%d distinct times=%d"
              % (r[2], r[3], r[0], r[1]))


if __name__ == "__main__":
    main()
