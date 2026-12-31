"""Search 3 for MathOverflow 519638 (faster version of search2.py).

Cover {s..N} by disjoint triples {c, a, b}, 1/c = 1/a + 1/b, elements distinct and >= s
(elements may exceed N).  DFS on the smallest uncovered c (it must be the sum:
a = c + d, b = c + c^2/d, d | c^2, d < c).  Forward check: after placing a triple, every
uncovered y <= N sharing a triple with a newly used number must still have a triple of
uncovered numbers.  All triples through every y <= N are precomputed, with a reverse
index from each element to the y's whose triple lists contain it.

Usage: python experiments/mo-519638/claude/search3.py [N] [start] [order] [node_limit]
  order 'small': try d = 1, 2, ... first (huge b);  'big': largest d first.
Deterministic; standard library only.
"""
import sys
import time


def spf_table(M):
    spf = list(range(M + 1))
    i = 2
    while i * i <= M:
        if spf[i] == i:
            for j in range(i * i, M + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


def build(N, s):
    spf = spf_table(N)
    trip = [None] * (N + 1)      # trip[y] = list of (u, v): {y, u, v} a solution, u, v >= s
    as_c = [None] * (N + 1)      # options for y as the sum, (a, b), in increasing d
    rev = {}
    for y in range(s, N + 1):
        f = {}
        x = y
        while x > 1:
            p = spf[x]
            f[p] = f.get(p, 0) + 1
            x //= p
        ds = [1]
        for p, e in f.items():
            ds = [d * p ** k for d in ds for k in range(2 * e + 1)]
        ds = sorted(d for d in ds if d < y)
        lst = []
        cs = []
        for d in ds:
            cs.append((y + d, y + y * y // d))
            lst.append((y + d, y + y * y // d))
            c = y - d
            o = c * y // d
            if c >= s and o != y:
                lst.append((c, o))
        trip[y] = lst
        as_c[y] = cs
        for u, v in lst:
            rev.setdefault(u, []).append(y)
            rev.setdefault(v, []).append(y)
    return trip, as_c, rev


def search(N, s, order="small", node_limit=10**7, report=0):
    trip, as_c, rev = build(N, s)
    used = bytearray(0)
    usedset = set()

    def alive(y):
        for u, v in trip[y]:
            if u not in usedset and v not in usedset:
                return True
        return False

    def count(y, cap=2):
        k = 0
        for u, v in trip[y]:
            if u not in usedset and v not in usedset:
                k += 1
                if k >= cap:
                    return k
        return k

    def ok_after(n, a, b):
        """None if some affected y dies; else number of affected y left with 1 option."""
        fragile = 0
        seen = set()
        for x in (n, a, b):
            for y in rev.get(x, ()):
                if y in seen or y in usedset:
                    continue
                seen.add(y)
                k = count(y)
                if k == 0:
                    return None
                if k == 1:
                    fragile += 1
        return fragile

    stack = []
    n = s
    nodes = 0
    deepest = s
    t0 = time.time()
    nextrep = report
    while True:
        while n <= N and n in usedset:
            n += 1
        if n > N:
            return "covered", nodes, N, stack
        if n > deepest:
            deepest = n
            if report and deepest >= nextrep:
                print(f"  reached {deepest} nodes={nodes} t={time.time()-t0:.0f}s")
                sys.stdout.flush()
                nextrep += report
        opts = []
        cand = as_c[n][::-1] if order == "big" else as_c[n]
        for a, b in cand:
            if a in usedset or b in usedset:
                continue
            usedset.add(n); usedset.add(a); usedset.add(b)
            good = ok_after(n, a, b)
            usedset.discard(n); usedset.discard(a); usedset.discard(b)
            if good is not None:
                opts.append((good if order == "frag" else 0, len(opts), a, b))
        opts.sort()
        opts = [(a, b) for _, _, a, b in opts]
        stack.append([n, opts, 0])
        while True:
            if not stack:
                return "impossible", nodes, deepest, stack
            top = stack[-1]
            if top[2] > 0:
                a, b = top[1][top[2] - 1]
                usedset.discard(top[0]); usedset.discard(a); usedset.discard(b)
            if top[2] < len(top[1]):
                a, b = top[1][top[2]]
                top[2] += 1
                usedset.add(top[0]); usedset.add(a); usedset.add(b)
                nodes += 1
                if nodes > node_limit:
                    return "limit", nodes, deepest, stack
                n = top[0] + 1
                break
            stack.pop()


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    s = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    order = sys.argv[3] if len(sys.argv) > 3 else "small"
    lim = int(sys.argv[4]) if len(sys.argv) > 4 else 10**6
    t = time.time()
    st, nodes, deep, stack = search(N, s, order, lim, report=max(1, N // 10))
    print(f"start={s} N={N} order={order}: {st} nodes={nodes} deepest={deep}")
    if st == "covered":
        tr = [(e[0],) + e[1][e[2] - 1] for e in stack]
        seen = set()
        for c, a, b in tr:
            assert a * b == c * (a + b) and len({a, b, c}) == 3
            for x in (a, b, c):
                assert x >= s and x not in seen
                seen.add(x)
        assert all(x in seen for x in range(s, N + 1))
        dcount = {}
        for c, a, b in tr:
            dcount[a - c] = dcount.get(a - c, 0) + 1
        print("verified cover; triples:", len(tr), "first 10:", tr[:10])
        print("most used d:", sorted(dcount.items(), key=lambda z: -z[1])[:8])
    print(f"runtime {time.time() - t:.1f}s")
