"""Scout probe for arxiv-2612-08962 (Conjecture 5.5 of Buyukcolak-Kuenzel):
no connected well-ve-covered graph with minimum degree >= 2 and girth exactly 8.

A vertex v ve-dominates edge ab if v in N[a] or v in N[b].  S is ve-dominating if every edge
is ve-dominated.  Well-ve-covered: all minimal independent ve-dominating sets have the same
size (a subset of an independent set is independent, so minimality is plain inclusion
minimality among ve-dominating sets).

Families tested (all connected, min degree >= 2, girth exactly 8):
  cycles C_8; theta graphs theta(a,b,c); dumbbells (two cycles joined by a path);
  figure-eights (two cycles sharing a vertex); subdivisions of K4 with path lengths 1..L.
Sanity checks: C6, C9 must be well-ve-covered, C10..C14 must not be (paper's theorems).
Standard library only, deterministic.
"""
import itertools
import sys
from collections import deque


def girth(n, adj):
    best = 10 ** 9
    for s in range(n):
        dist = [-1] * n
        par = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if dist[w] < 0:
                    dist[w] = dist[u] + 1
                    par[w] = u
                    q.append(w)
                elif par[u] != w:
                    best = min(best, dist[u] + dist[w] + 1)
    return best


def well_ve_covered(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    full = (1 << len(edges)) - 1
    cover = []
    for v in range(n):
        closed = adj[v] | {v}
        m = 0
        for i, (a, b) in enumerate(edges):
            if a in closed or b in closed:
                m |= 1 << i
        cover.append(m)
    nbr = [sum(1 << w for w in adj[v]) for v in range(n)]
    sizes = set()

    def rec(i, chosen, forbidden, cov):
        if len(sizes) > 1:
            return
        if cov == full:
            # check minimality: each chosen vertex has a private edge
            for v in chosen:
                other = 0
                for u in chosen:
                    if u != v:
                        other |= cover[u]
                if other == full:
                    return
            sizes.add(len(chosen))
            return
        if i == n:
            return
        # prune: remaining vertices cannot complete the cover
        rest = cov
        for u in range(i, n):
            if not (forbidden >> u) & 1:
                rest |= cover[u]
        if rest != full:
            return
        if not (forbidden >> i) & 1:
            chosen.append(i)
            rec(i + 1, chosen, forbidden | nbr[i], cov | cover[i])
            chosen.pop()
        rec(i + 1, chosen, forbidden, cov)

    rec(0, [], 0, 0)
    return len(sizes) == 1, sizes


class G:
    def __init__(self):
        self.n = 0
        self.edges = []

    def v(self):
        self.n += 1
        return self.n - 1

    def path(self, a, b, length):
        # path of `length` edges from a to b through new internal vertices
        prev = a
        for _ in range(length - 1):
            w = self.v()
            self.edges.append((prev, w))
            prev = w
        self.edges.append((prev, b))


def cycle(k):
    g = G()
    vs = [g.v() for _ in range(k)]
    for i in range(k):
        g.edges.append((vs[i], vs[(i + 1) % k]))
    return g


def check(g, label, stats):
    adj = [set() for _ in range(g.n)]
    for a, b in g.edges:
        adj[a].add(b)
        adj[b].add(a)
    if min(len(s) for s in adj) < 2 or girth(g.n, adj) != 8:
        return
    stats[0] += 1
    ok, sizes = well_ve_covered(g.n, g.edges)
    if ok:
        stats[1] += 1
        print("WITNESS", label, "n=%d" % g.n, sorted(sizes), g.edges)


def main():
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    for k in range(3, 15):
        ok, s = well_ve_covered(k, cycle(k).edges)
        print("C%d well-ve-covered=%s sizes=%s" % (k, ok, sorted(s)))
    stats = [0, 0]
    check(cycle(8), "C8", stats)
    for a in range(1, L + 1):
        for b in range(a, L + 1):
            for c in range(b, L + 1):
                g = G(); x = g.v(); y = g.v()
                g.path(x, y, a); g.path(x, y, b); g.path(x, y, c)
                if a == 1 and b == 1:
                    continue
                check(g, "theta%s" % ((a, b, c),), stats)
    for p in range(3, L + 4):
        for q in range(p, L + 4):
            # figure eight
            g = G(); x = g.v()
            g.path(x, x, p) if False else None
            g = G(); x = g.v()
            prev = x
            for _ in range(p - 1):
                w = g.v(); g.edges.append((prev, w)); prev = w
            g.edges.append((prev, x))
            prev = x
            for _ in range(q - 1):
                w = g.v(); g.edges.append((prev, w)); prev = w
            g.edges.append((prev, x))
            check(g, "eight(%d,%d)" % (p, q), stats)
            for r in range(1, L + 1):
                g = G(); x = g.v(); y = g.v()
                for (z, ln) in ((x, p), (y, q)):
                    prev = z
                    for _ in range(ln - 1):
                        w = g.v(); g.edges.append((prev, w)); prev = w
                    g.edges.append((prev, z))
                g.path(x, y, r)
                check(g, "dumbbell(%d,%d,%d)" % (p, q, r), stats)
    LK = min(L, 4)
    pairs = list(itertools.combinations(range(4), 2))
    for lens in itertools.product(range(1, LK + 1), repeat=6):
        g = G(); vs = [g.v() for _ in range(4)]
        for (i, j), ln in zip(pairs, lens):
            g.path(vs[i], vs[j], ln)
        check(g, "K4sub%s" % (lens,), stats)
    print("girth-8 graphs tested: %d, well-ve-covered among them: %d" % tuple(stats))


if __name__ == "__main__":
    main()
