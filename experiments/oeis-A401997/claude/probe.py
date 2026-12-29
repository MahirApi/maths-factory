"""Probe for OEIS A401997 / Hamilton-Guy question:
"Do all polyominoes have at least one inscribed square with corners on integer
lattice points [of the perimeter]?"

Cells are unit squares [x,x+1]x[y,y+1] indexed by (x,y).  A lattice point (u,v)
is on the perimeter iff among the 4 cells around it, (u-1,v-1),(u,v-1),(u-1,v),(u,v),
at least one and at most three belong to the polyomino.  A square is any set of
4 perimeter points forming a square of positive area (any orientation).

Part 1: enumerate fixed polyominoes with n cells (Redelmeier), count the number
of FREE polyominoes with exactly one square (to compare with the OEIS data
1,0,0,...,0,1 for n = 1..13) and with zero squares (the question).
Part 2: randomized local search over larger simply-connected polyominoes for
one with zero squares.

Usage: python experiments/oeis-A401997/claude/probe.py ENUM_MAX SEARCH_STEPS SEED
Standard library only; deterministic for a fixed seed.
"""
import random
import sys
import time


def perimeter_points(cells):
    pts = set()
    cand = set()
    for (x, y) in cells:
        for dx in (0, 1):
            for dy in (0, 1):
                cand.add((x + dx, y + dy))
    for (u, v) in cand:
        c = ((u - 1, v - 1) in cells) + ((u, v - 1) in cells) + \
            ((u - 1, v) in cells) + ((u, v) in cells)
        if 1 <= c <= 3:
            pts.add((u, v))
    return pts


def count_squares(cells, stop_at=None):
    pts = perimeter_points(cells)
    pl = sorted(pts)
    n = 0
    # each square counted once: take p = lexicographically smallest corner,
    # q = its neighbour corner going "counterclockwise-first"; count all
    # (p,q) with q-p = (a,b), a>0,b>=0 and the other two corners present;
    # each square is counted exactly once this way.
    for p in pl:
        px, py = p
        for q in pl:
            a = q[0] - px
            b = q[1] - py
            if a > 0 and b >= 0:
                r = (q[0] - b, q[1] + a)
                s = (px - b, py + a)
                if r in pts and s in pts:
                    n += 1
                    if stop_at is not None and n >= stop_at:
                        return n
    return n


def canon(cells):
    """Canonical form of a free polyomino (8 symmetries, translated)."""
    best = None
    for t in range(8):
        pts = []
        for (x, y) in cells:
            if t & 1:
                x, y = y, x
            if t & 2:
                x = -x
            if t & 4:
                y = -y
            pts.append((x, y))
        mx = min(p[0] for p in pts)
        my = min(p[1] for p in pts)
        f = tuple(sorted((p[0] - mx, p[1] - my) for p in pts))
        if best is None or f < best:
            best = f
    return best


def enumerate_fixed(nmax, callback):
    """Redelmeier's algorithm for fixed polyominoes up to nmax cells."""
    def neighbors(c):
        x, y = c
        return ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))

    def ok(c):
        x, y = c
        return y > 0 or (y == 0 and x >= 0)

    poly = []
    polyset = set()

    def rec(untried, seen):
        while untried:
            c = untried.pop()
            poly.append(c)
            polyset.add(c)
            callback(polyset, len(poly))
            if len(poly) < nmax:
                new = []
                for d in neighbors(c):
                    if ok(d) and d not in seen:
                        new.append(d)
                seen2 = seen | set(new)
                rec(list(untried) + new, seen2)
            poly.pop()
            polyset.discard(c)

    rec([(0, 0)], {(0, 0)})


def part1(nmax):
    one = {}
    zero = {}
    t0 = time.time()

    def cb(cells, n):
        k = count_squares(cells, stop_at=2)
        if k == 1:
            one.setdefault(n, set()).add(canon(cells))
        elif k == 0:
            zero.setdefault(n, set()).add(canon(cells))

    enumerate_fixed(nmax, cb)
    for n in range(1, nmax + 1):
        print(f"n={n}: free with exactly one square = {len(one.get(n, ()))}, "
              f"with zero squares = {len(zero.get(n, ()))}", flush=True)
    for n in sorted(one):
        if n > 1:
            for f in sorted(one[n]):
                print("  one-square example n=%d: %s" % (n, f))
    print(f"part1 time {time.time()-t0:.1f}s", flush=True)


def is_connected(cells):
    if not cells:
        return False
    start = next(iter(cells))
    stack = [start]
    seen = {start}
    while stack:
        x, y = stack.pop()
        for d in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if d in cells and d not in seen:
                seen.add(d)
                stack.append(d)
    return len(seen) == len(cells)


def has_hole(cells):
    xs = [c[0] for c in cells]
    ys = [c[1] for c in cells]
    x0, x1, y0, y1 = min(xs) - 1, max(xs) + 1, min(ys) - 1, max(ys) + 1
    start = (x0, y0)
    stack = [start]
    seen = {start}
    while stack:
        x, y = stack.pop()
        for d in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if x0 <= d[0] <= x1 and y0 <= d[1] <= y1 and d not in cells \
                    and d not in seen:
                seen.add(d)
                stack.append(d)
    total = (x1 - x0 + 1) * (y1 - y0 + 1)
    return len(seen) + len(cells) != total


def part2(steps, seed, nlo=14, nhi=60):
    rng = random.Random(seed)
    best_overall = None
    t0 = time.time()
    restarts = 0
    while steps > 0:
        restarts += 1
        # start from a random blob
        n0 = rng.randint(nlo, nhi)
        cells = {(0, 0)}
        while len(cells) < n0:
            x, y = rng.choice(sorted(cells))
            d = rng.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
            cells.add((x + d[0], y + d[1]))
        if has_hole(cells):
            continue
        score = count_squares(cells)
        temp = 2.0
        for it in range(3000):
            steps -= 1
            if steps <= 0:
                break
            new = set(cells)
            if rng.random() < 0.5 and len(new) > nlo:
                c = rng.choice(sorted(new))
                new.discard(c)
            elif len(new) < nhi:
                x, y = rng.choice(sorted(new))
                d = rng.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
                c = (x + d[0], y + d[1])
                if c in new:
                    continue
                new.add(c)
            else:
                continue
            if not is_connected(new) or has_hole(new):
                continue
            s = count_squares(new)
            if s <= score or rng.random() < pow(2.718, -(s - score) / temp):
                cells, score = new, s
                if best_overall is None or score < best_overall[0]:
                    best_overall = (score, canon(cells))
                    print(f"  new best: {score} squares, {len(cells)} cells, "
                          f"t={time.time()-t0:.0f}s: {best_overall[1]}", flush=True)
                if score == 0:
                    print("ZERO-SQUARE POLYOMINO FOUND:", canon(cells), flush=True)
                    return canon(cells)
            temp = max(0.05, temp * 0.999)
    print(f"part2: {restarts} restarts, best {best_overall}, "
          f"time {time.time()-t0:.0f}s", flush=True)
    return None


if __name__ == "__main__":
    enum_max = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    search_steps = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    if enum_max > 0:
        part1(enum_max)
    if search_steps > 0:
        part2(search_steps, seed)
