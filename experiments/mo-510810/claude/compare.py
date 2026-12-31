"""Is the MO 510810 marked set equivalent, under the symmetries of SB(m,3),
to the proved borkchop/sciencejournal.ai save set?

Symmetries of the save/bump map that keep Hamiltonicity: translation of all
symbols by t, (u,v) -> (u+t, v+t), and reversal+negation, (u,v) -> (-v,-u)
(conjugates T to the inverse of another save/bump map).
Also reports whether the borkchop rule itself is a single cycle (sanity).
Usage: python experiments/mo-510810/claude/compare.py [M_MAX]
"""
import sys
sys.path.insert(0, __file__.rsplit("compare.py", 1)[0])
from cycle import marked_set  # noqa: E402


def bork_save(m):
    k = m // 2 + 1
    s = set()
    for y in range(m):
        for z in range(m):
            if (y >= k and z < k) or (y == 0 and z != 0) or (z == 1 and y >= 2):
                s.add((y, z))
    if m % 2 == 1 and m >= 7:
        for y in range(k + 1, m):
            s.discard((y, 1))
    return s


def cyc(m, mk):
    a = b = c = 0
    n = 0
    while True:
        a, b, c = b, c, (a if (b, c) in mk else (a + 1) % m)
        n += 1
        if (a, b, c) == (0, 0, 0):
            return n


def images(m, s):
    out = []
    for t in range(m):
        tr = frozenset(((u + t) % m, (v + t) % m) for (u, v) in s)
        out.append(("t=%d" % t, tr))
        out.append(("rev,t=%d" % t, frozenset(((-v) % m, (-u) % m) for (u, v) in tr)))
    return out


def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    for m in range(2, M + 1):
        mo = frozenset(marked_set(m))
        bk = bork_save(m)
        same = [name for name, img in images(m, bk) if img == mo]
        print("m=%2d |MO|=%d |bork|=%d bork-cycle-ok=%s equivalent-via=%s"
              % (m, len(mo), len(bk), cyc(m, bk) == m ** 3, same))


if __name__ == "__main__":
    main()
