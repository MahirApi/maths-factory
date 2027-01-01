"""Independent check of Kao's G39 = K_3 v (X_3 u X_3) (Zenodo 10.5281/zenodo.24605475).

Block B_i (as reconstructed from Kao's NOTE.md description): vertices u,v,a,b,p,q with
edges ua, ub, ab (central triangle), pu, pa, qu, qb, va, vb (3-sun) and uv (extra edge).
X_m: m blocks, all u_i, v_i form one clique C.

Checks (exact, exhaustive over X_3, 18 vertices):
 1. chordality of X_3 via the perfect elimination order p*, q*, a*, b*, then C;
 2. D = max over S subset of V(X_3) of (3/2)*c(X_3 - S) - |S|  (expected 3/2);
 3. minimum path cover number of X_3 (expected 2) by subset DP.
Then for G39 = K_3 v (X_3 u X_3):
 - every disconnecting set contains T (T is universal), so
   tau(G39) = min over (S1,S2) with c1+c2 >= 2 of (3+|S1|+|S2|)/(c1+c2),
   which is computed exactly from the per-copy table of (|S|, c) pairs;
 - a Hamilton cycle minus T gives <= 3 paths covering X_3 u X_3, needing >= 2+2 = 4.
Also a self-contained chordality check of G39 by maximum cardinality search + PEO test.
Runtime: a few seconds to a minute.
"""
from fractions import Fraction
from itertools import combinations


def build_X(m):
    names = []
    for i in range(m):
        for s in "uvabpq":
            names.append(f"{s}{i}")
    idx = {n: k for k, n in enumerate(names)}
    adj = [set() for _ in names]

    def e(x, y):
        adj[idx[x]].add(idx[y])
        adj[idx[y]].add(idx[x])

    for i in range(m):
        for x, y in ["ua", "ub", "ab", "pu", "pa", "qu", "qb", "va", "vb", "uv"]:
            e(f"{x}{i}", f"{y}{i}")
    C = [f"u{i}" for i in range(m)] + [f"v{i}" for i in range(m)]
    for x, y in combinations(C, 2):
        e(x, y)
    return names, idx, adj


def is_peo(order, adj):
    pos = {v: k for k, v in enumerate(order)}
    for v in order:
        later = [w for w in adj[v] if pos[w] > pos[v]]
        for x, y in combinations(later, 2):
            if y not in adj[x]:
                return False
    return True


def mcs_chordal(adj):
    n = len(adj)
    weight = [0] * n
    done = [False] * n
    order = []
    for _ in range(n):
        v = max((w for w in range(n) if not done[w]), key=lambda w: weight[w])
        done[v] = True
        order.append(v)
        for w in adj[v]:
            if not done[w]:
                weight[w] += 1
    order.reverse()  # reverse MCS order is a PEO iff chordal
    return is_peo(order, adj)


def components(mask_keep, adj, n):
    seen = 0
    c = 0
    for v in range(n):
        if (mask_keep >> v) & 1 and not (seen >> v) & 1:
            c += 1
            stack = [v]
            seen |= 1 << v
            while stack:
                x = stack.pop()
                for y in adj[x]:
                    if (mask_keep >> y) & 1 and not (seen >> y) & 1:
                        seen |= 1 << y
                        stack.append(y)
    return c


def min_path_cover(adj, n):
    # f[mask] = min number of paths covering exactly mask; via g[mask][v] = mask coverable by
    # a path ending at v.  Simple: reach[mask] = bitset of v such that a Hamilton path of
    # G[mask] ends at v.
    full = (1 << n) - 1
    nbr = [sum(1 << w for w in adj[v]) for v in range(n)]
    reach = [0] * (1 << n)
    for v in range(n):
        reach[1 << v] = 1 << v
    for mask in range(1, 1 << n):
        r = reach[mask]
        if not r:
            continue
        rr = r
        while rr:
            v = (rr & -rr).bit_length() - 1
            rr &= rr - 1
            ext = nbr[v] & ~mask
            while ext:
                w = (ext & -ext).bit_length() - 1
                ext &= ext - 1
                reach[mask | (1 << w)] |= 1 << w
    # path cover number >= 2 iff no Hamilton path; = 2 iff some mask/complement both traceable
    if reach[full]:
        return 1
    for mask in range(1, full):
        if reach[mask] and reach[full ^ mask]:
            return 2
    return 3  # means ">= 3"


def main():
    names, idx, adj = build_X(3)
    n = len(names)
    order = [idx[f"{s}{i}"] for s in "pqab" for i in range(3)] + \
            [idx[f"{s}{i}"] for s in "uv" for i in range(3)]
    print("X_3: vertices", n, "edges", sum(len(a) for a in adj) // 2)
    print("PEO p,q,a,b,C valid:", is_peo(order, adj))

    # table of achievable (s, c) pairs
    pairs = set()
    D = None
    full = (1 << n) - 1
    for S in range(1 << n):
        s = bin(S).count("1")
        c = components(full & ~S, adj, n)
        pairs.add((s, c))
        val = Fraction(3, 2) * c - s
        if D is None or val > D:
            D = val
    print("D_{3/2}(X_3) = max (3/2)c - |S| =", D)
    print("max components of X_3 - S:", max(c for _, c in pairs))

    # exact toughness of G39
    best = None
    for s1, c1 in pairs:
        for s2, c2 in pairs:
            if c1 + c2 >= 2:
                r = Fraction(3 + s1 + s2, c1 + c2)
                if best is None or r < best:
                    best = r
    print("tau(G39) =", best)

    pc = min_path_cover(adj, n)
    print("min path cover of X_3:", pc, "-> G39 Hamiltonian would need 2*pc <= 3:", 2 * pc <= 3)

    # chordality of the full G39 by MCS
    N = 3 + 2 * n
    G = [set() for _ in range(N)]
    for t in range(3):
        for w in range(N):
            if w != t:
                G[t].add(w)
                G[w].add(t)
    for copy in range(2):
        off = 3 + copy * n
        for v in range(n):
            for w in adj[v]:
                G[off + v].add(off + w)
    print("G39: vertices", N, "edges", sum(len(a) for a in G) // 2, "chordal (MCS):", mcs_chordal(G))


if __name__ == "__main__":
    main()
