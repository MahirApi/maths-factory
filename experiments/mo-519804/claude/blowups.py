"""Probe for MathOverflow 519804 (Sylvain Le Coassin): for connected triangle-free G on n>=3
vertices, is gamma(G) <= nu(G) - delta(G) + 2 ?
Searched family: unequal blow-ups H[w] of small triangle-free base graphs H (C5, C6, C7, C9,
Petersen, Andrasfai And(3), And(4), cube Q3), every part size 1..WMAX (1..2 for bases with
8 or more vertices), total size <= NMAX. Blow-up: vertex v of H becomes an
independent set of size w(v); adjacent parts are joined completely. Triangle-free is kept.
gamma: exact (smallest dominating set by increasing size, bitmasks), nu: Edmonds blossom.
Usage: python blowups.py NMAX WMAX. Standard library only, deterministic.
"""
import sys
import time
import itertools


def max_matching(n, adj):
    match = [-1] * n
    base = list(range(n))
    p = [-1] * n

    def lca(a, b):
        used = [False] * n
        while True:
            a = base[a]
            used[a] = True
            if match[a] == -1:
                break
            a = p[match[a]]
        while True:
            b = base[b]
            if used[b]:
                return b
            b = p[match[b]]

    def mark_path(v, b, children, blossom):
        while base[v] != b:
            blossom[base[v]] = blossom[base[match[v]]] = True
            p[v] = children
            children = match[v]
            v = p[match[v]]

    def find_path(root):
        nonlocal p
        used = [False] * n
        p = [-1] * n
        for i in range(n):
            base[i] = i
        used[root] = True
        q = [root]
        qh = 0
        while qh < len(q):
            v = q[qh]
            qh += 1
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and p[match[to]] != -1):
                    curbase = lca(v, to)
                    blossom = [False] * n
                    mark_path(v, curbase, to, blossom)
                    mark_path(to, curbase, v, blossom)
                    for i in range(n):
                        if blossom[base[i]]:
                            base[i] = curbase
                            if not used[i]:
                                used[i] = True
                                q.append(i)
                elif p[to] == -1:
                    p[to] = v
                    if match[to] == -1:
                        return to
                    to2 = match[to]
                    used[to2] = True
                    q.append(to2)
        return -1

    for i in range(n):
        if match[i] == -1:
            v = find_path(i)
            while v != -1:
                pv = p[v]
                ppv = match[pv]
                match[v] = pv
                match[pv] = v
                v = ppv
    return sum(1 for x in match if x != -1) // 2


def gamma(n, closed, limit):
    """smallest dominating set size, or limit+1 if > limit"""
    full = (1 << n) - 1
    for k in range(1, limit + 1):
        for comb in itertools.combinations(range(n), k):
            m = 0
            for v in comb:
                m |= closed[v]
            if m == full:
                return k
    return limit + 1


def cycle(k):
    return k, [(i, (i + 1) % k) for i in range(k)]


def andrasfai(k):
    m = 3 * k - 1
    return m, [(i, j) for i in range(m) for j in range(i + 1, m) if (j - i) % 3 == 1]


def petersen():
    e = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + \
        [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return 10, e


def cube():
    e = []
    for i in range(8):
        for b in range(3):
            j = i ^ (1 << b)
            if i < j:
                e.append((i, j))
    return 8, e


def blowup(hn, hedges, w):
    offs = [0]
    for x in w:
        offs.append(offs[-1] + x)
    n = offs[-1]
    adj = [[] for _ in range(n)]
    for (u, v) in hedges:
        for a in range(offs[u], offs[u + 1]):
            for b in range(offs[v], offs[v + 1]):
                adj[a].append(b)
                adj[b].append(a)
    return n, adj


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    wmax = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    t0 = time.time()
    bases = [("C5", cycle(5)), ("C7", cycle(7)), ("C9", cycle(9)), ("And3", andrasfai(3)),
             ("And4", andrasfai(4)), ("Petersen", petersen()), ("Q3", cube()), ("C6", cycle(6))]
    tested = 0
    tight = 0
    for name, (hn, he) in bases:
        seen = set()
        wm = wmax if hn < 8 else min(wmax, 2)
        for w in itertools.product(range(1, wm + 1), repeat=hn):
            if sum(w) > nmax:
                continue
            n, adj = blowup(hn, he, w)
            closed = [(1 << v) | sum(1 << u for u in adj[v]) for v in range(n)]
            delta = min(len(a) for a in adj)
            nu = max_matching(n, adj)
            bound = nu - delta + 2
            g = gamma(n, closed, bound)
            tested += 1
            if g == bound:
                tight += 1
            if g > bound:
                print("COUNTEREXAMPLE", name, w, "n", n, "gamma>", bound, "nu", nu, "delta", delta)
    print("tested %d blow-ups (n<=%d, parts<=%d), equality cases %d, time %.1fs" % (
        tested, nmax, wmax, tight, time.time() - t0))


if __name__ == "__main__":
    main()
