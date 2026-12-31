"""Probe for MathOverflow 504792 (non-Hamiltonian chordal graph with toughness exactly 3/2).

Uses the Bauer-Broersma-Veldman construction G(H,x,y,l,m) (DAM 99 (2000) 317-321):
m copies of a gadget H, all x_i,y_i made into one clique, joined to T = K_l.
If H has no Hamilton x-y path and m >= 2l+1, G is non-Hamiltonian (their Remark 1).
If H + xy is chordal, G is chordal.

Toughness of G: any separating S contains T, so
  tau(G) = min (l + sum s_i) / (c + sum w_i)  over choices S_i in V(H_i) with c + sum w_i >= 2,
where w_i = components of H_i - S_i avoiding surviving x_i,y_i, and c = 1 iff some x_i/y_i survives.

This script enumerates small gadgets H (n <= NMAX vertices, x=0, y=1, edge xy present),
keeps chordal ones without a Hamilton x-y path, and computes tau exactly for l = 1..LMAX and
m = 2l+1 .. 2l+1+EXTRA, reporting gadgets/parameters with tau exactly 3/2.
Standard library only. Deterministic.
"""
import itertools
import sys
from fractions import Fraction

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
LMAX = 3
EXTRA = 2


def is_chordal(n, adj):
    # maximum cardinality search, then check perfect elimination ordering
    weight = [0] * n
    order = []
    used = [False] * n
    for _ in range(n):
        v = max((u for u in range(n) if not used[u]), key=lambda u: weight[u])
        used[v] = True
        order.append(v)
        for u in adj[v]:
            if not used[u]:
                weight[u] += 1
    pos = {v: i for i, v in enumerate(order)}
    # order reversed is a PEO if chordal: for each v, earlier neighbours form a clique
    for v in order:
        earlier = [u for u in adj[v] if pos[u] < pos[v]]
        if not earlier:
            continue
        p = max(earlier, key=lambda u: pos[u])
        for u in earlier:
            if u != p and u not in adj[p]:
                return False
    return True


def connected(n, adj):
    seen = {0}
    st = [0]
    while st:
        v = st.pop()
        for u in adj[v]:
            if u not in seen:
                seen.add(u)
                st.append(u)
    return len(seen) == n


def has_ham_path(n, adj, s, t):
    # DP over subsets
    full = (1 << n) - 1
    reach = {(1 << s, s)}
    frontier = [(1 << s, s)]
    seen = set(frontier)
    while frontier:
        nxt = []
        for mask, v in frontier:
            for u in adj[v]:
                if not mask >> u & 1:
                    st = (mask | 1 << u, u)
                    if st not in seen:
                        seen.add(st)
                        nxt.append(st)
        frontier = nxt
    return (full, t) in seen


def options(n, adj):
    """set of (s, w, survive) for all S subset V(H)."""
    opts = set()
    for mask in range(1 << n):
        s = bin(mask).count("1")
        alive = [v for v in range(n) if not mask >> v & 1]
        aset = set(alive)
        seen = set()
        w = 0
        for v in alive:
            if v in seen:
                continue
            comp = {v}
            st = [v]
            while st:
                a = st.pop()
                for b in adj[a]:
                    if b in aset and b not in comp:
                        comp.add(b)
                        st.append(b)
            seen |= comp
            if 0 not in comp and 1 not in comp:
                w += 1
        survive = (not mask & 1) or (not mask >> 1 & 1)
        opts.add((s, w, survive))
    return opts


def toughness(opts, l, m):
    # achievable (S, W, c) after m copies
    states = {(0, 0, False)}
    for _ in range(m):
        states = {(S + s, W + w, c or sv) for (S, W, c) in states for (s, w, sv) in opts}
    best = None
    for S, W, c in states:
        k = (1 if c else 0) + W
        if k >= 2:
            r = Fraction(l + S, k)
            if best is None or r < best:
                best = r
    return best


def main():
    target = Fraction(3, 2)
    found = 0
    for n in range(3, NMAX + 1):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n) if (i, j) != (0, 1)]
        for bits in range(1 << len(pairs)):
            adj = [set() for _ in range(n)]
            adj[0].add(1)
            adj[1].add(0)
            for k, (i, j) in enumerate(pairs):
                if bits >> k & 1:
                    adj[i].add(j)
                    adj[j].add(i)
            if not connected(n, adj):
                continue
            if not is_chordal(n, adj):
                continue
            if has_ham_path(n, adj, 0, 1):
                continue
            opts = options(n, adj)
            for l in range(1, LMAX + 1):
                for m in range(2 * l + 1, 2 * l + 2 + EXTRA):
                    t = toughness(opts, l, m)
                    if t == target:
                        found += 1
                        edges = sorted((i, j) for i in range(n) for j in adj[i] if i < j)
                        print("n=%d l=%d m=%d tau=%s edges=%s" % (n, l, m, t, edges))
                        if found >= 20:
                            return
    print("found", found)


def check_M():
    # BBV graph M: x=p=0, y=q=1, a=2, b=3, c=4, d=5
    n = 6
    E = [(0, 2), (0, 3), (0, 4), (0, 5), (2, 4), (3, 5), (4, 5), (4, 1), (5, 1), (0, 1)]
    adj = [set() for _ in range(n)]
    for i, j in E:
        adj[i].add(j)
        adj[j].add(i)
    print("chordal", is_chordal(n, adj), "ham x-y path", has_ham_path(n, adj, 0, 1))
    opts = options(n, adj)
    for l in range(1, 4):
        for m in range(1, 8):
            print(l, m, toughness(opts, l, m), Fraction(l + 3 * m, 2 * m + 1))


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "checkM":
        check_M()
    else:
        main()
