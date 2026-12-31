"""Floating-point search of a structured family for MathOverflow 519774.

P_G(x, y) = probability that simple random walk from x visits y last.

Algorithm (layered over visited sets S, largest first): for each visited set S compute the
exit distribution E_S(v, w) = P_v(first vertex outside S is w) by one linear solve on S
(independent of the target y). Then for every target y not in S:
    f_y(S, v) = sum_w E_S(v, w) * ( [S = V - y] if w = y else f_y(S + w, w) ),
with f_y(V - y, v) = 1, and P(x, y) = f_y({x}, x).

Family: two n-cycles a_0..a_{n-1}, b_0..b_{n-1} joined by the perfect matching a_i -- b_{pi(i)}
(the construction suggested in the MO comments). pi is taken up to the dihedral double coset
action and inversion (swapping the cycles). Matrices are compared by an invariant (multiset of
sorted rows, rounded); any invariant collision between non-isomorphic graphs would be printed.

Self-test: compares against the exact probe (probe.py) on all connected graphs with n <= 5.

Usage: python experiments/mo-519774/claude/family.py [n_cycle ...]   (default: 4 5 6 7)
Deterministic; standard library only.
"""
import itertools
import sys
import time
from array import array


def last_matrix_float(N, adj):
    full_mask = (1 << N) - 1
    deg = [len(a) for a in adj]
    # layers: dict S -> array of size N*N, index y*N + v (only y not in S, v in S meaningful)
    by_size = [[] for _ in range(N + 1)]
    for S in range(1, full_mask):
        by_size[bin(S).count("1")].append(S)
    prev = {}  # layer k+1
    P = [[0.0] * N for _ in range(N)]
    for k in range(N - 1, 0, -1):
        cur = {}
        for S in by_size[k]:
            vs = [v for v in range(N) if S >> v & 1]
            idx = {v: i for i, v in enumerate(vs)}
            bnd = sorted({w for v in vs for w in adj[v] if not S >> w & 1})
            bidx = {w: j for j, w in enumerate(bnd)}
            m, b = len(vs), len(bnd)
            # (I - Q_SS) X = Q_S,bnd
            M = [[0.0] * (m + b) for _ in range(m)]
            for v in vs:
                i = idx[v]
                M[i][i] += 1.0
                inv = 1.0 / deg[v]
                for w in adj[v]:
                    if w in idx:
                        M[i][idx[w]] -= inv
                    else:
                        M[i][m + bidx[w]] += inv
            for c in range(m):
                piv = max(range(c, m), key=lambda r: abs(M[r][c]))
                M[c], M[piv] = M[piv], M[c]
                ic = 1.0 / M[c][c]
                rowc = [x * ic for x in M[c]]
                M[c] = rowc
                for r in range(m):
                    if r != c:
                        fct = M[r][c]
                        if fct != 0.0:
                            Mr = M[r]
                            M[r] = [a - fct * bb for a, bb in zip(Mr, rowc)]
            E = [row[m:] for row in M]  # E[i][j]
            arr = array("d", bytes(8 * N * N))
            for y in range(N):
                if S >> y & 1:
                    continue
                last = (S | 1 << y) == full_mask
                vals = []
                for w in bnd:
                    if w == y:
                        vals.append(1.0 if last else 0.0)
                    else:
                        vals.append(prev[S | 1 << w][y * N + w])
                base = y * N
                for v in vs:
                    row = E[idx[v]]
                    arr[base + v] = sum(row[j] * vals[j] for j in range(b))
            cur[S] = arr
            if k == 1:
                x = vs[0]
                for y in range(N):
                    if y != x:
                        P[x][y] = arr[y * N + x]
        prev = cur
    return P


def invariant(P, nd=9):
    rows = sorted(tuple(sorted(round(v, nd) for v in r)) for r in P)
    cols = sorted(tuple(sorted(round(P[i][j], nd) for i in range(len(P)))) for j in range(len(P)))
    return (tuple(rows), tuple(cols))


def selftest():
    sys.path.insert(0, __file__.rsplit("/", 1)[0].rsplit("\\", 1)[0])
    import probe
    worst = 0.0
    cnt = 0
    for n in range(2, 6):
        for g in probe.graphs(n):
            if not probe.connected(n, g):
                continue
            adj = [[] for _ in range(n)]
            for a, bb in g:
                adj[a].append(bb); adj[bb].append(a)
            Pf = last_matrix_float(n, adj)
            Pe = probe.last_matrix(n, g)
            for i in range(n):
                for j in range(n):
                    worst = max(worst, abs(Pf[i][j] - float(Pe[i][j])))
            cnt += 1
    print(f"selftest: {cnt} graphs, max |float - exact| = {worst:.2e}")
    assert worst < 1e-9


def two_cycles(n, pi):
    N = 2 * n
    adj = [set() for _ in range(N)]
    def add(u, v):
        adj[u].add(v); adj[v].add(u)
    for i in range(n):
        add(i, (i + 1) % n)
        add(n + i, n + (i + 1) % n)
        add(i, n + pi[i])
    return [sorted(a) for a in adj]


def wl_hash(adj, rounds=None):
    """Colour refinement certificate (cheap isomorphism invariant)."""
    N = len(adj)
    col = [len(a) for a in adj]
    for _ in range(rounds or N):
        sig = [(col[v], tuple(sorted(col[w] for w in adj[v]))) for v in range(N)]
        mp = {s: i for i, s in enumerate(sorted(set(sig)))}
        new = [mp[s] for s in sig]
        if len(set(new)) == len(set(col)):
            col = new
            break
        col = new
    # add distance-profile invariant
    prof = []
    for s in range(N):
        dist = [-1] * N; dist[s] = 0; q = [s]
        for u in q:
            for w in adj[u]:
                if dist[w] < 0:
                    dist[w] = dist[u] + 1; q.append(w)
        prof.append(tuple(sorted(dist)))
    return tuple(sorted(prof))


def pi_classes(n):
    dih = []
    for r in range(n):
        dih.append(tuple((r + i) % n for i in range(n)))
        dih.append(tuple((r - i) % n for i in range(n)))
    seen = set()
    reps = []
    for pi in itertools.permutations(range(n)):
        if pi in seen:
            continue
        inv = [0] * n
        for i, p in enumerate(pi):
            inv[p] = i
        orbit = set()
        for q in (pi, tuple(inv)):
            for r1 in dih:
                for r2 in dih:
                    orbit.add(tuple(r1[q[r2[i]]] for i in range(n)))
        seen |= orbit
        reps.append(pi)
    return reps


if __name__ == "__main__":
    t0 = time.time()
    selftest()
    ns = [int(a) for a in sys.argv[1:]] or [4, 5, 6, 7]
    for n in ns:
        t1 = time.time()
        reps = pi_classes(n)
        buckets = {}
        for pi in reps:
            adj = two_cycles(n, pi)
            P = last_matrix_float(2 * n, adj)
            buckets.setdefault(invariant(P), []).append((pi, wl_hash(adj)))
        coll = []
        for v in buckets.values():
            if len({h for _, h in v}) > 1:
                coll.append(v)
        print(f"n_cycle={n} (N={2*n}): {len(reps)} matching classes, "
              f"{len(buckets)} distinct P-invariants, "
              f"P-invariant collisions between WL-distinct graphs: {len(coll)} "
              f"({time.time()-t1:.1f}s)")
        for v in coll:
            print("  COLLISION", v)
    print(f"total runtime {time.time()-t0:.1f}s")
