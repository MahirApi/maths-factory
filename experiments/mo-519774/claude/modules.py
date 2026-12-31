"""Module-substitution family for MathOverflow 519774 (non-regular graphs beyond 11 vertices).

Take a tree T on h vertices and a vertex u of T. Replace u by a module M of m vertices whose
internal graph is K_m or C_m; every neighbour of u in T becomes adjacent to all of M. (K_n vs
C_n is the case h = 1.) All resulting graphs (over all trees, all u, both module types) are
compared by the floating-point P-invariant of family.py; any invariant collision between graphs
with different colour-refinement/distance certificates is printed.

Usage: python experiments/mo-519774/claude/modules.py [h] [m]   (default h=7, m=5 -> N=11)
Deterministic; standard library only.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0].rsplit("\\", 1)[0])
from family import last_matrix_float, invariant, wl_hash  # noqa: E402


def trees(h):
    if h == 1:
        return [[[]]]
    if h == 2:
        return [[[1], [0]]]
    seen = {}
    for code in itertools.product(range(h), repeat=h - 2):
        deg = [1] * h
        for c in code:
            deg[c] += 1
        adj = [[] for _ in range(h)]
        for c in code:
            leaf = min(i for i in range(h) if deg[i] == 1)
            adj[leaf].append(c); adj[c].append(leaf)
            deg[leaf] -= 1; deg[c] -= 1
        a, b = [i for i in range(h) if deg[i] == 1]
        adj[a].append(b); adj[b].append(a)
        seen.setdefault(wl_hash(adj), adj)  # distance profiles separate small trees
    return list(seen.values())


def blow_up(tree, u, m, kind):
    h = len(tree)
    others = [v for v in range(h) if v != u]
    newid = {v: i for i, v in enumerate(others)}
    N = h - 1 + m
    M = list(range(h - 1, N))
    adj = [set() for _ in range(N)]
    def add(a, b):
        adj[a].add(b); adj[b].add(a)
    for v in others:
        for w in tree[v]:
            if w != u and v < w:
                add(newid[v], newid[w])
    for w in tree[u]:
        for x in M:
            add(newid[w], x)
    if kind == "K":
        for a, b in itertools.combinations(M, 2):
            add(a, b)
    else:
        for i in range(m):
            add(M[i], M[(i + 1) % m])
    return [sorted(s) for s in adj]


if __name__ == "__main__":
    t0 = time.time()
    h = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    m = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    ts = trees(h)
    buckets = {}
    count = 0
    for T in ts:
        done_u = set()
        for u in range(h):
            for kind in ("K", "C"):
                adj = blow_up(T, u, m, kind)
                cert = wl_hash(adj)
                if (cert, kind) in done_u:
                    continue
                done_u.add((cert, kind))
                P = last_matrix_float(len(adj), adj)
                buckets.setdefault(invariant(P), set()).add(cert)
                count += 1
    coll = [v for v in buckets.values() if len(v) > 1]
    print(f"h={h} m={m} N={h-1+m}: {len(ts)} trees, {count} graphs computed, "
          f"{len(buckets)} distinct P-invariants, collisions between distinct certificates: "
          f"{len(coll)}")
    for v in coll:
        print("  COLLISION", v)
    print(f"runtime {time.time()-t0:.1f}s")
