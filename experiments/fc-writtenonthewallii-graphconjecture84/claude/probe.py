"""Scout probe for WOWII Conjecture 84: for connected G with min degree delta >= 1,
    tree(G) >= 2 * rad(G) / delta(G),
tree(G) = number of vertices of a largest induced tree.

Observation: if delta >= 2 the claim is automatic, because a diametral shortest path is an
induced path, so tree(G) >= diam(G) + 1 >= rad(G) + 1 > rad(G) >= 2 rad / delta.
So only delta = 1 matters, i.e. we need tree(G) >= 2 rad(G).

Every connected G with a leaf u (neighbour w) is H + pendant at w, with H = G - u connected.
We enumerate H (exhaustively for small n, randomly for larger n), attach a pendant at every w,
and test tree(G) >= 2 rad(G).

Deterministic (fixed seed). Usage: python probe.py [exhaustive_n] [random_trials] [max_n]
"""
import random
import sys
from itertools import combinations


def bfs_ecc(adj, n, s):
    seen = 1 << s
    frontier = 1 << s
    d = 0
    while True:
        nxt = 0
        f = frontier
        while f:
            b = f & -f
            v = b.bit_length() - 1
            nxt |= adj[v]
            f ^= b
        nxt &= ~seen
        if not nxt:
            break
        seen |= nxt
        frontier = nxt
        d += 1
    if seen != (1 << n) - 1:
        return None  # disconnected
    return d


def radius(adj, n):
    best = None
    for s in range(n):
        e = bfs_ecc(adj, n, s)
        if e is None:
            return None
        if best is None or e < best:
            best = e
    return best


def is_induced_tree(adj, S):
    # S nonempty bitmask; tree iff connected and |E| = |S| - 1
    k = bin(S).count("1")
    edges2 = 0
    s = S
    while s:
        b = s & -s
        v = b.bit_length() - 1
        edges2 += bin(adj[v] & S).count("1")
        s ^= b
    if edges2 != 2 * (k - 1):
        return False
    start = S & -S
    seen = start
    frontier = start
    while frontier:
        nxt = 0
        f = frontier
        while f:
            b = f & -f
            nxt |= adj[b.bit_length() - 1]
            f ^= b
        nxt &= S & ~seen
        seen |= nxt
        frontier = nxt
    return seen == S


def tree_stats(adj, n):
    """Return (tree(H), list best_with[w] = largest induced tree of H containing w)."""
    best = 0
    best_with = [0] * n
    for S in range(1, 1 << n):
        if is_induced_tree(adj, S):
            k = bin(S).count("1")
            if k > best:
                best = k
            s = S
            while s:
                b = s & -s
                v = b.bit_length() - 1
                if k > best_with[v]:
                    best_with[v] = k
                s ^= b
    return best, best_with


def check_H(adj, n):
    """Attach a pendant to each vertex w of H; return list of counterexamples."""
    if radius(adj, n) is None:
        return []
    tH, bw = tree_stats(adj, n)
    out = []
    for w in range(n):
        g = list(adj) + [1 << w]
        g[w] |= 1 << n
        r = radius(g, n + 1)
        t = max(tH, bw[w] + 1)
        if t < 2 * r:
            out.append((w, t, r))
    return out


def graph_from_edges(n, edges):
    adj = [0] * n
    for a, b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    return adj


def main():
    ex_n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    max_n = int(sys.argv[3]) if len(sys.argv) > 3 else 11
    found = 0
    for n in range(2, ex_n + 1):
        pairs = list(combinations(range(n), 2))
        cnt = 0
        for mask in range(1 << len(pairs)):
            edges = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
            adj = graph_from_edges(n, edges)
            res = check_H(adj, n)
            cnt += 1
            if res:
                found += 1
                if found <= 5:
                    print("COUNTEREXAMPLE H n=%d edges=%s (w, tree, rad)=%s" % (n, edges, res))
        print("exhaustive n=%d: %d labelled H checked" % (n, cnt))
    rng = random.Random(84)
    for t in range(trials):
        n = rng.randint(ex_n + 1, max_n)
        p = rng.choice([0.2, 0.3, 0.4, 0.5, 0.6, 0.7])
        edges = [(a, b) for a, b in combinations(range(n), 2) if rng.random() < p]
        adj = graph_from_edges(n, edges)
        res = check_H(adj, n)
        if res:
            found += 1
            if found <= 5:
                print("COUNTEREXAMPLE H n=%d edges=%s (w, tree, rad)=%s" % (n, edges, res))
    print("random trials:", trials, "n in [%d,%d]" % (ex_n + 1, max_n), "counterexamples:", found)
    # sparse, large-radius graphs: random spanning tree (or cycle) plus a few chords
    sparse = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    found2 = 0
    for t in range(sparse):
        n = rng.randint(6, max_n)
        if rng.random() < 0.5:
            edges = set((i, i + 1) for i in range(n - 1))
            edges.add((0, n - 1))
        else:
            edges = set()
            for v in range(1, n):
                edges.add((rng.randrange(v), v))
        extra = rng.randint(0, n)
        for _ in range(extra):
            a, b = rng.sample(range(n), 2)
            # mostly short chords, to keep the radius large
            if rng.random() < 0.7 and abs(a - b) > 3:
                continue
            edges.add((min(a, b), max(a, b)))
        adj = graph_from_edges(n, sorted(edges))
        res = check_H(adj, n)
        if res:
            found2 += 1
            if found2 <= 5:
                print("COUNTEREXAMPLE (sparse) H n=%d edges=%s (w, tree, rad)=%s" % (n, sorted(edges), res))
    print("sparse trials:", sparse, "n in [6,%d]" % max_n, "counterexamples:", found2)


if __name__ == "__main__":
    main()
