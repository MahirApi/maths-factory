"""Cycle structure of T_m (MO 510810) with partial marked sets, to see whether
the full rule is a cycle-joining of a simpler permutation.
Prints, for each m: cycles of the block-only rule (b<h<=c), and for each
extra marked cell which cycles its fibre {(a,b,c)} meets.
Usage: python experiments/mo-510810/claude/blockcycles.py m
"""
import sys
sys.path.insert(0, __file__.rsplit("blockcycles.py", 1)[0])
from cycle import marked_set  # noqa: E402


def cycles(m, mk):
    seen = {}
    cyc = []
    for a in range(m):
        for b in range(m):
            for c in range(m):
                if (a, b, c) in seen:
                    continue
                x = (a, b, c)
                cur = []
                while x not in seen:
                    seen[x] = len(cyc)
                    cur.append(x)
                    a1, b1, c1 = x
                    x = (b1, c1, a1) if (b1, c1) in mk else (b1, c1, (a1 + 1) % m)
                cyc.append(cur)
    return cyc, seen


def main():
    m = int(sys.argv[1])
    h = m // 2
    full = marked_set(m)
    block = {(b, c) for b in range(h) for c in range(h, m)}
    for name, mk in [("block", block), ("full", full)]:
        cyc, seen = cycles(m, mk)
        print(name, "ncycles", len(cyc), "lengths", sorted(len(x) for x in cyc))
    cyc, seen = cycles(m, block)
    extra = sorted(full - block)
    removed = sorted(block - full)
    print("extra cells", extra, "removed", removed)
    for (b, c) in extra + removed:
        ids = [seen[(a, b, c)] for a in range(m)]
        print((b, c), ids)
    for i, cy in enumerate(cyc):
        print(i, len(cy), cy[:6])


if __name__ == "__main__":
    main()
