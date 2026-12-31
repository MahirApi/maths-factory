"""Explicit candidate for MathOverflow 504792: a chordal, non-Hamiltonian graph of toughness 3/2.

Construction (a mixed version of Bauer-Broersma-Veldman, DAM 99 (2000) 317-321, Thm 3 / Remark 1):
  T = K_2 = {t0, t1} joined to everything;
  copy 0 is gadget K: x, y, w, z with edges xy, xw, yw, wz (z pendant at w);
  copies 1..4 are BBV's gadget M: p, q, a, b, c, d with edges
      pa, pb, pc, pd, ac, bd, cd, cq, dq, pq;
  all x_i, y_i (x=p, y=q in M) form one clique.
Total 2 + 4 + 4*6 = 30 vertices.

Checks done here, independently of the paper:
  1. chordality of the whole graph (maximum cardinality search + perfect elimination check);
  2. toughness: exact, by enumerating S with T in S (if a T vertex survives, G - S is connected),
     combining per-copy options (s_i, w_i, survive_i) -> exact minimum of |S| / comp(G - S);
     plus a brute-force cross-check of comp(G - S) on random S using the full graph;
  3. non-Hamiltonicity: exhaustive backtracking search for a Hamilton cycle in the full graph.
Standard library only, deterministic.
"""
import random
import sys
from fractions import Fraction

sys.setrecursionlimit(10000)


def build():
    names = []
    E = set()

    def v(name):
        names.append(name)
        return len(names) - 1

    T = [v("t0"), v("t1")]
    xs = []
    copies = []
    # gadget K
    x, y, w, z = v("x0"), v("y0"), v("w0"), v("z0")
    copies.append([x, y, w, z])
    for a, b in [(x, y), (x, w), (y, w), (w, z)]:
        E.add((min(a, b), max(a, b)))
    xs += [x, y]
    for i in range(1, 5):
        p, q, a, b, c, d = [v(s + str(i)) for s in "pqabcd"]
        copies.append([p, q, a, b, c, d])
        for u1, u2 in [(p, a), (p, b), (p, c), (p, d), (a, c), (b, d), (c, d), (c, q), (d, q), (p, q)]:
            E.add((min(u1, u2), max(u1, u2)))
        xs += [p, q]
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            E.add((min(xs[i], xs[j]), max(xs[i], xs[j])))
    n = len(names)
    for t in T:
        for u in range(n):
            if u != t:
                E.add((min(t, u), max(t, u)))
    adj = [set() for _ in range(n)]
    for a, b in E:
        adj[a].add(b)
        adj[b].add(a)
    return n, names, adj, T, copies


def is_chordal(n, adj):
    weight = [0] * n
    used = [False] * n
    order = []
    for _ in range(n):
        v = max((u for u in range(n) if not used[u]), key=lambda u: (weight[u], -u))
        used[v] = True
        order.append(v)
        for u in adj[v]:
            if not used[u]:
                weight[u] += 1
    pos = {v: i for i, v in enumerate(order)}
    for v in order:
        earlier = [u for u in adj[v] if pos[u] < pos[v]]
        if not earlier:
            continue
        p = max(earlier, key=lambda u: pos[u])
        for u in earlier:
            if u != p and u not in adj[p]:
                return False
    return True


def components(n, adj, removed):
    seen = set(removed)
    k = 0
    for s in range(n):
        if s in seen:
            continue
        k += 1
        st = [s]
        seen.add(s)
        while st:
            a = st.pop()
            for b in adj[a]:
                if b not in seen:
                    seen.add(b)
                    st.append(b)
    return k


def copy_options(adj, verts):
    x, y = verts[0], verts[1]
    vs = list(verts)
    opts = set()
    for mask in range(1 << len(vs)):
        S = {vs[i] for i in range(len(vs)) if mask >> i & 1}
        alive = [u for u in vs if u not in S]
        aset = set(alive)
        seen = set()
        wcount = 0
        for u in alive:
            if u in seen:
                continue
            comp = {u}
            st = [u]
            while st:
                a = st.pop()
                for b in adj[a]:
                    if b in aset and b not in comp:
                        comp.add(b)
                        st.append(b)
            seen |= comp
            if x not in comp and y not in comp:
                wcount += 1
        opts.add((len(S), wcount, x not in S or y not in S))
    return opts


def toughness(adj, T, copies):
    states = {(0, 0, False)}
    for verts in copies:
        opts = copy_options(adj, verts)
        states = {(S + s, W + w, c or sv) for (S, W, c) in states for (s, w, sv) in opts}
    best = None
    for S, W, c in states:
        k = (1 if c else 0) + W
        if k >= 2:
            r = Fraction(len(T) + S, k)
            if best is None or r < best:
                best = r
    return best


def cross_check(n, adj, T, copies, tau, trials=200000):
    rng = random.Random(12345)
    nonT = [u for u in range(n) if u not in T]
    for _ in range(trials):
        S = set(T) | {u for u in nonT if rng.random() < rng.choice([0.2, 0.4, 0.6])}
        k = components(n, adj, S)
        if k >= 2 and Fraction(len(S), k) < tau:
            return S
    # also: specific witness
    return None


def ham_cycle(n, adj):
    start = 0
    path = [start]
    on = [False] * n
    on[start] = True
    nodes = [0]

    def rec():
        nodes[0] += 1
        v = path[-1]
        if len(path) == n:
            return start in adj[v]
        # prune: every unvisited vertex needs >= 2 usable neighbours (unvisited or path ends)
        for u in range(n):
            if not on[u]:
                cnt = sum(1 for b in adj[u] if not on[b] or b == v or b == start)
                if cnt < 2:
                    return False
        for u in sorted(adj[v], key=lambda b: len(adj[b])):
            if not on[u]:
                on[u] = True
                path.append(u)
                if rec():
                    return True
                path.pop()
                on[u] = False
        return False

    found = rec()
    return found, nodes[0]


def main():
    n, names, adj, T, copies = build()
    print("vertices", n, "edges", sum(len(a) for a in adj) // 2)
    print("chordal", is_chordal(n, adj))
    tau = toughness(adj, T, copies)
    print("toughness", tau)
    w = set(T) | {names.index("w0")}
    print("witness S = T + {w0}: |S| =", len(w), "components =", components(n, adj, w))
    bad = cross_check(n, adj, T, copies, tau)
    print("random cross-check found smaller ratio:", bad)
    if len(sys.argv) > 1 and sys.argv[1] == "ham":
        found, nodes = ham_cycle(n, adj)
        print("hamiltonian cycle found:", found, "search nodes", nodes)


if __name__ == "__main__":
    main()
