"""Probe for mo-515645: is the poset OP_n of ordered set partitions of [n]
(ordered by merging consecutive blocks) Sperner?

Method: level sizes N(n,k) = k! S(n,k) are unimodal (checked here). If for every
pair of adjacent levels the smaller level has a matching into the larger one
along cover relations (merging two consecutive blocks), and these matchings all
point toward a peak level, then OP_n is partitioned into max_k N(n,k) chains,
so the largest antichain equals the largest level (Sperner).

For each n <= NMAX this script builds all levels and finds maximum matchings
between adjacent levels (Hopcroft-Karp, standard library only), reporting
whether the smaller side is fully matched. Deterministic.
Usage: python experiments/mo-515645/claude/sperner_probe.py [NMAX]
"""
import sys
import time
from collections import deque


def ordered_partitions(n):
    full = (1 << n) - 1
    out = []

    def rec(rem, prefix):
        if rem == 0:
            out.append(tuple(prefix))
            return
        sub = rem
        while sub:
            prefix.append(sub)
            rec(rem & ~sub, prefix)
            prefix.pop()
            sub = (sub - 1) & rem

    rec(full, [])
    return out


def hopcroft_karp(adj, nleft, nright):
    INF = 1 << 30
    matchL = [-1] * nleft
    matchR = [-1] * nright
    # greedy init
    for u in range(nleft):
        for v in adj[u]:
            if matchR[v] == -1:
                matchL[u] = v
                matchR[v] = u
                break
    while True:
        dist = [INF] * nleft
        q = deque()
        for u in range(nleft):
            if matchL[u] == -1:
                dist[u] = 0
                q.append(u)
        found = False
        while q:
            u = q.popleft()
            for v in adj[u]:
                w = matchR[v]
                if w == -1:
                    found = True
                elif dist[w] == INF:
                    dist[w] = dist[u] + 1
                    q.append(w)
        if not found:
            break
        # iterative DFS
        it = [0] * nleft
        for s in range(nleft):
            if matchL[s] != -1:
                continue
            stack = [s]
            path_found = False
            while stack:
                u = stack[-1]
                if it[u] < len(adj[u]):
                    v = adj[u][it[u]]
                    it[u] += 1
                    w = matchR[v]
                    if w == -1:
                        # augment along stack
                        path_found = True
                        # reconstruct: each stack node u_i matched to the v it last tried
                        vv = v
                        for i in range(len(stack) - 1, -1, -1):
                            uu = stack[i]
                            prev = matchL[uu]
                            matchL[uu] = vv
                            matchR[vv] = uu
                            vv = prev
                        break
                    elif dist[w] == dist[u] + 1:
                        stack.append(w)
                else:
                    dist[u] = INF
                    stack.pop()
            if path_found:
                continue
    return sum(1 for x in matchL if x != -1)


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    for n in range(1, nmax + 1):
        t0 = time.time()
        ops = ordered_partitions(n)
        levels = {}
        for p in ops:
            levels.setdefault(len(p), []).append(p)
        sizes = [len(levels[k]) for k in range(1, n + 1)]
        peak = max(range(n), key=lambda i: sizes[i]) + 1
        unimodal = all(sizes[i] <= sizes[i + 1] for i in range(peak - 1)) and \
            all(sizes[i] >= sizes[i + 1] for i in range(peak - 1, n - 1))
        ok = True
        report = []
        for k in range(1, n):
            lo, hi = levels[k], levels[k + 1]  # hi has k+1 blocks, covers into lo by merging
            idx_lo = {p: i for i, p in enumerate(lo)}
            # adjacency from hi to lo
            adj_hi = []
            for p in hi:
                nb = []
                for i in range(k):
                    q = p[:i] + (p[i] | p[i + 1],) + p[i + 2:]
                    nb.append(idx_lo[q])
                adj_hi.append(nb)
            if k + 1 <= peak:
                # match smaller level lo into hi (toward the peak)
                adj = [[] for _ in lo]
                for j, nb in enumerate(adj_hi):
                    for i in nb:
                        adj[i].append(j)
                m = hopcroft_karp(adj, len(lo), len(hi))
                full = m == len(lo)
                report.append((k, k + 1, len(lo), len(hi), m, full))
            else:
                m = hopcroft_karp(adj_hi, len(hi), len(lo))
                full = m == len(hi)
                report.append((k + 1, k, len(hi), len(lo), m, full))
            ok = ok and full
        dt = time.time() - t0
        print(f"n={n} F_n={len(ops)} sizes={sizes} peak k={peak} unimodal={unimodal} "
              f"all matchings toward peak saturate={ok} ({dt:.1f}s)")
        for r in report:
            if not r[5]:
                print("   FAIL", r)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
