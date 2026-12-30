"""Probe for OEIS A394183: max halting time of 2-state 2-symbol Turing machines on an
n-cell circular tape, over all machines, all binary start tapes, head start at cell 0
(circular symmetry), start state A.

Conventions follow the Python program in the OEIS entry: a transition is
(write, move, next) with next in {A, B, H}; the transition into H counts as a step.

Exact method: for a fixed machine, the configurations (state, pos, tape) form a functional
graph; we compute the exact number of steps to halt from each configuration with memo
(cycles -> never halts). No step limit is needed.

Usage:
  python experiments/oeis-A394183/claude/probe.py all NMAX     exhaustive a(n), n <= NMAX
  python experiments/oeis-A394183/claude/probe.py follow NMIN NMAX K
        exhaustive at n = NMIN, keep the K best machines (by halting time at NMIN and at
        NMIN-1), then compute their exact max halting time for n up to NMAX.
"""
import sys

INF = -1


def decode(m):
    T = []
    for _ in range(4):
        c = m % 12
        m //= 12
        T.append((c % 2, 1 if (c // 2) % 2 else -1, c // 4))
    return T


def machine_max(T, n):
    """Exact max halting time over tapes, from state A at pos 0. Returns (steps, tape)."""
    size = 2 * n << n
    dist = [0] * size  # 0 = unknown, -1 = never halts, >0 = steps to halt
    mask_all = (1 << n) - 1
    best = 0
    besttape = None
    for tape0 in range(1 << n):
        start = tape0  # state 0, pos 0
        if dist[start] == 0:
            path = []
            onpath = {}
            c = start
            result = None
            while True:
                d = dist[c]
                if d != 0:
                    result = d
                    break
                if c in onpath:
                    result = INF
                    break
                onpath[c] = len(path)
                path.append(c)
                tape = c & mask_all
                sp = c >> n
                state, pos = divmod(sp, n)
                sym = (tape >> pos) & 1
                write, move, nstate = T[2 * state + sym]
                if write:
                    tape |= 1 << pos
                else:
                    tape &= ~(1 << pos)
                if nstate == 2:
                    # this config halts in 1 step
                    dist[c] = 1
                    path.pop()
                    del onpath[c]
                    result = 1
                    break
                pos = (pos + move) % n
                c = ((nstate * n + pos) << n) | tape
            # unwind
            if result == INF:
                for p in path:
                    dist[p] = INF
            else:
                v = result
                for p in reversed(path):
                    v += 1
                    dist[p] = v
        d = dist[start]
        if d > best:
            best = d
            besttape = tape0
    return best, besttape


def interesting(T):
    # some transition must halt; start transition must not halt immediately for long runs
    return any(t[2] == 2 for t in T)


def exhaustive(n, keep=0):
    best = 0
    scores = []
    for m in range(12 ** 4):
        T = decode(m)
        if not interesting(T):
            continue
        s, tape = machine_max(T, n)
        if s > best:
            best = s
        if keep:
            scores.append((s, m))
    if keep:
        scores.sort(reverse=True)
        return best, scores[:keep]
    return best, None


def formula(n):
    if n % 2 == 1 and n >= 5:
        return (n + 1) * (n + 2) // 2
    if n % 2 == 0 and n >= 14:
        return (n * n - 3 * n + 8) // 2
    return None


OEIS = [4, 7, 11, 13, 21, 23, 36, 35, 55, 47, 78, 59, 105, 81, 136, 108, 171, 139, 210,
        174, 253, 213, 300, 256, 351, 303, 406]


def main():
    mode = sys.argv[1]
    if mode == "all":
        nmax = int(sys.argv[2])
        for n in range(1, nmax + 1):
            b, _ = exhaustive(n)
            print("n=%d a(n)=%d oeis=%d" % (n, b, OEIS[n - 1]), flush=True)
    elif mode == "follow":
        nmin, nmax, k = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        cand = set()
        for n0 in (nmin - 1, nmin):
            b, top = exhaustive(n0, keep=k)
            print("exhaustive n=%d a(n)=%d oeis=%d" % (n0, b, OEIS[n0 - 1]), flush=True)
            for s, m in top:
                cand.add(m)
        print("following %d machines" % len(cand), flush=True)
        for n in range(nmin + 1, nmax + 1):
            res = []
            for m in cand:
                s, tape = machine_max(decode(m), n)
                res.append((s, m, tape))
            res.sort(reverse=True)
            s, m, tape = res[0]
            print("n=%d best among followed=%d (machine %d %s, tape %s) oeis=%s formula=%s"
                  % (n, s, m, decode(m), bin(tape) if tape is not None else None,
                     OEIS[n - 1] if n <= len(OEIS) else "?", formula(n)), flush=True)


if __name__ == "__main__":
    main()
