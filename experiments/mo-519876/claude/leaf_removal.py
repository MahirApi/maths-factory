"""Probe for MathOverflow 519876 (Evan Drake): uniform random leaf removal on a tree T until one
vertex survives; pi_T(v)=P(v survives). X,Y independent ~ pi_T. Conjecture: for n>=4, every
tree T != P_n and every 1<=k<=n-1, P[d_T(X,Y)>=k] < P[d_{P_n}(X,Y)>=k].
All non-isomorphic trees with n vertices (n<=NMAX) are generated; pi_T is computed exactly
with Fractions by memoised recursion over subtrees (bitmasks).
Usage: python leaf_removal.py NMAX. Standard library only, deterministic.
"""
import sys
import time
from fractions import Fraction


def canon(adj, n):
    # canonical form of a free tree via centre(s) + AHU encoding
    deg = [len(a) for a in adj]
    leaves = [v for v in range(n) if deg[v] <= 1]
    rem = n
    removed = [False] * n
    while rem > 2:
        nl = []
        for v in leaves:
            removed[v] = True
            rem -= 1
            for u in adj[v]:
                if not removed[u]:
                    deg[u] -= 1
                    if deg[u] == 1:
                        nl.append(u)
        leaves = nl
    centres = [v for v in range(n) if not removed[v]]

    def enc(v, p):
        return "(" + "".join(sorted(enc(u, v) for u in adj[v] if u != p)) + ")"

    return min(enc(c, -1) for c in centres)


def trees(nmax):
    level = {"()": [[]]}
    out = {1: [[[]]]}
    cur = [[[]]]
    for n in range(2, nmax + 1):
        seen = {}
        for adj in cur:
            for v in range(n - 1):
                new = [list(a) for a in adj] + [[v]]
                new[v].append(n - 1)
                c = canon(new, n)
                if c not in seen:
                    seen[c] = new
        cur = list(seen.values())
        out[n] = cur
    return out


def survival(adj, n):
    nb = [sum(1 << u for u in adj[v]) for v in range(n)]
    memo = {}

    def rec(S):
        if S in memo:
            return memo[S]
        if S & (S - 1) == 0:
            res = {S.bit_length() - 1: Fraction(1)}
            memo[S] = res
            return res
        leaves = [v for v in range(n) if (S >> v) & 1 and bin(nb[v] & S).count("1") == 1]
        acc = {}
        w = Fraction(1, len(leaves))
        for l in leaves:
            for v, p in rec(S & ~(1 << l)).items():
                acc[v] = acc.get(v, 0) + w * p
        memo[S] = acc
        return acc

    r = rec((1 << n) - 1)
    return [r.get(v, Fraction(0)) for v in range(n)]


def dists(adj, n):
    D = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = [s]
        for x in q:
            for y in adj[x]:
                if d[y] < 0:
                    d[y] = d[x] + 1
                    q.append(y)
        D.append(d)
    return D


def tail(adj, n):
    pi = survival(adj, n)
    D = dists(adj, n)
    t = [Fraction(0)] * (n + 1)
    for u in range(n):
        for v in range(n):
            t[D[u][v]] += pi[u] * pi[v]
    # P[d>=k]
    out = [Fraction(0)] * (n + 1)
    acc = Fraction(0)
    for k in range(n, -1, -1):
        acc += t[k]
        out[k] = acc
    return out


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    t0 = time.time()
    allt = trees(nmax)
    for n in range(4, nmax + 1):
        path = [[1]] + [[i - 1, i + 1] for i in range(1, n - 1)] + [[n - 2]]
        tp = tail(path, n)
        pc = canon(path, n)
        bad = 0
        mingap = None
        for adj in allt[n]:
            if canon(adj, n) == pc:
                continue
            tt = tail(adj, n)
            for k in range(1, n):
                gap = tp[k] - tt[k]
                if gap <= 0:
                    bad += 1
                    print("VIOLATION n=%d k=%d tree=%s" % (n, k, canon(adj, n)))
                if k == 1 and (mingap is None or gap < mingap):
                    mingap = gap
        print("n=%d trees=%d violations=%d min k=1 gap=%.3e" % (n, len(allt[n]), bad, float(mingap)))
        sys.stdout.flush()
    print("time %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
