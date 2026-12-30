"""Growth classification for OEIS A394183 (round 2 of the claude screen).

For every 2-state 2-symbol machine (encoding of probe.py / the OEIS program), up to the two
symmetries that preserve all halting times (left-right mirror; complementing every tape
symbol), compute f_M(n) = exact max halting time over all start tapes (state A, head at
cell 0) for n = 1..NMAX, then list the machines whose f_M grows fastest.

The tape is kept rotated so that the head is always at cell 0: a configuration is
(state, tape) with 2 * 2^n values.  Exact method as in probe.py (functional graph, memo,
cycles = never halts).

Usage: python experiments/oeis-A394183/claude/growth.py NMAX TOP
"""
import sys

from probe import OEIS, decode


def encode(T):
    m = 0
    for write, move, nxt in reversed(T):
        c = write + 2 * (1 if move == 1 else 0) + 4 * nxt
        m = m * 12 + c
    return m


def mirror(T):
    return [(w, -mv, nx) for (w, mv, nx) in T]


def complement(T):
    out = []
    for q in range(2):
        for s in range(2):
            w, mv, nx = T[2 * q + (1 - s)]
            out.append((1 - w, mv, nx))
    return out


def rep(m):
    # the write and move of a halting rule never matter: normalise them to (0, left)
    T = [(0, -1, 2) if t[2] == 2 else t for t in decode(m)]
    orbit = [T, mirror(T), complement(T), complement(mirror(T))]
    return min(encode([(0, -1, 2) if t[2] == 2 else t for t in x]) for x in orbit)


def fmax(T, n):
    mask = (1 << n) - 1
    hi = n - 1
    size = 2 << n
    dist = [0] * size  # 0 unknown, -1 loops, >0 steps to halt
    # precompute the four rules
    rules = T
    best = 0
    for tape0 in range(1 << n):
        if dist[tape0]:
            d = dist[tape0]
            if d > best:
                best = d
            continue
        path = []
        onpath = set()
        c = tape0
        while True:
            d = dist[c]
            if d:
                res = d
                break
            if c in onpath:
                res = -1
                break
            onpath.add(c)
            path.append(c)
            q = c >> n
            tape = c & mask
            s = tape & 1
            w, mv, nx = rules[2 * q + s]
            if nx == 2:
                path.pop()
                dist[c] = 1
                res = 1
                break
            tape = (tape & ~1) | w
            if mv == 1:
                tape = (tape >> 1) | ((tape & 1) << hi)
            else:
                tape = ((tape << 1) & mask) | (tape >> hi)
            c = (nx << n) | tape
        if res == -1:
            for p in path:
                dist[p] = -1
        else:
            v = res
            for p in reversed(path):
                v += 1
                dist[p] = v
        d = dist[tape0]
        if d > best:
            best = d
    return best


def main():
    if sys.argv[1] == "follow":
        # python growth.py follow NMIN NMAX m1 m2 ...: exact f_M(n) for the given machines
        nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
        ms = [int(x) for x in sys.argv[4:]]
        for n in range(nmin, nmax + 1):
            vals = [fmax(decode(m), n) for m in ms]
            print("n=%d" % n, " ".join("%d:%d" % (m, v) for m, v in zip(ms, vals)),
                  "oeis=%s" % (OEIS[n - 1] if n <= len(OEIS) else "?"), flush=True)
        return
    nmax = int(sys.argv[1])
    top = int(sys.argv[2])
    reps = sorted({rep(m) for m in range(12 ** 4)})
    reps = [m for m in reps if any(t[2] == 2 for t in decode(m))]
    print("symmetry classes with a halting rule:", len(reps), flush=True)
    table = {m: [] for m in reps}
    for n in range(1, nmax + 1):
        b = 0
        for m in reps:
            v = fmax(decode(m), n)
            table[m].append(v)
            if v > b:
                b = v
        print("n=%d max=%d oeis=%d" % (n, b, OEIS[n - 1]), flush=True)
    rows = sorted(reps, key=lambda m: table[m][-1], reverse=True)
    # growth buckets by f(nmax) relative to n
    buckets = {}
    for m in reps:
        v = table[m][-1]
        k = "<=n" if v <= nmax else "<=2n+2" if v <= 2 * nmax + 2 else \
            "<=4n" if v <= 4 * nmax else ">4n"
        buckets[k] = buckets.get(k, 0) + 1
    print("buckets at n=%d:" % nmax, buckets)
    for m in rows[:top]:
        print(m, decode(m), table[m])
    # classes whose f is NOT "linear on each parity class" over n = 6..nmax
    irregular = []
    for m in reps:
        f = table[m]
        ok = True
        for par in (0, 1):
            ns = [n for n in range(6, nmax + 1) if n % 2 == par]
            d = {f[ns[i + 1] - 1] - f[ns[i] - 1] for i in range(len(ns) - 1)}
            if len(d) > 1:
                ok = False
        if not ok:
            irregular.append(m)
    print("classes not linear per parity on n=6..%d: %d" % (nmax, len(irregular)))
    for m in irregular:
        print("  irregular", m, decode(m), table[m])
    slopes = {}
    for m in reps:
        if m in irregular:
            continue
        f = table[m]
        s = (f[nmax - 1] - f[nmax - 3]) / 2.0, (f[nmax - 2] - f[nmax - 4]) / 2.0
        slopes[s] = slopes.get(s, 0) + 1
    print("per-parity slopes (even-ish, odd-ish) of the regular classes:", sorted(slopes.items()))


if __name__ == "__main__":
    main()
