"""First-return map of T_m (MO 510810) to Y = {(a,b,c): (b,c) an extra marked
cell outside the block}, i.e. the fibres of the antidiagonal cells (and, for odd
m, the cell (m-1,h)). Points are written (a,b) with c determined by b.
Prints a table: rows b, columns a, entries "a'/b' t" (image and return time).
Usage: python experiments/mo-510810/claude/antiret.py m [block]
  with 'block' the return map of the block-only rule (excluding the save on Y)
  is printed instead.
"""
import sys
sys.path.insert(0, __file__.rsplit("antiret.py", 1)[0])
from cycle import marked_set  # noqa: E402


def step(m, mk, x):
    a, b, c = x
    return (b, c, a) if (b, c) in mk else (b, c, (a + 1) % m)


def main():
    m = int(sys.argv[1])
    blockmode = len(sys.argv) > 2
    h = m // 2
    full = marked_set(m)
    block = {(b, c) for b in range(h) for c in range(h, m)}
    if m % 2 == 1:
        block.discard((0, h))
    extra = sorted(full - block)
    ycells = set(extra)
    mk = block if blockmode else full
    print("Y cells", extra)
    total = 0
    for (b, c) in extra:
        row = []
        for a in range(m):
            x = step(m, mk, (a, b, c))
            t = 1
            while (x[1], x[2]) not in ycells:
                x = step(m, mk, x)
                t += 1
            total += t
            row.append("%d/%d,%d %d" % (x[0], x[1], x[2], t))
        print("b=%d c=%d:" % (b, c), " | ".join(row))
    print("total time", total, "m^3", m ** 3)


if __name__ == "__main__":
    main()
