"""Probe for mo-513835 (F. Wiesner, MathOverflow 513835).

Conjecture: a commutative medial magma S of order n has r(S) >= floor((n-1)/2), where
r(S) = max over a != b of the largest matching in R_S(a,b) = {(x,y): x != b, y != a, ax = by}
(a matching = pairs with distinct x's and distinct y's).

Probe: every union-closed family F of subsets of [m] is a commutative medial magma under union.
We enumerate all union-closed families on [m] for m <= 4 (as subsets of the power set) and
report the minimum of r(S) - floor((n-1)/2). Standard library only, deterministic.
Usage: python probe.py [m]   (default 4)
"""
import sys
from itertools import combinations


def max_matching(pairs):
    # bipartite matching x-side to y-side, simple augmenting paths
    adj = {}
    for x, y in pairs:
        adj.setdefault(x, []).append(y)
    match_y = {}

    def aug(x, seen):
        for y in adj[x]:
            if y in seen:
                continue
            seen.add(y)
            if y not in match_y or aug(match_y[y], seen):
                match_y[y] = x
                return True
        return False

    return sum(1 for x in adj if aug(x, set()))


def r_of(elems, op):
    n = len(elems)
    best = 0
    for a in range(n):
        for b in range(n):
            if a == b:
                continue
            pairs = [(x, y) for x in range(n) for y in range(n)
                     if x != b and y != a and op[a][x] == op[b][y]]
            if len(pairs) > best:
                m = max_matching(pairs)
                best = max(best, m)
    return best


def union_closed_families(m):
    U = 1 << m
    sets = list(range(U))
    # enumerate union-closed families by backtracking over sets in increasing order
    res = []

    def rec(i, fam):
        if i == U:
            if fam:
                res.append(list(fam))
            return
        rec(i + 1, fam)
        s = sets[i]
        # add s if closure consistent: unions with smaller members must be present or > s
        ok = True
        for t in fam:
            u = s | t
            if u < s:  # impossible
                pass
            if u <= s and u != s and u not in fam:
                ok = False
                break
        if ok:
            fam.add(s)
            rec(i + 1, fam)
            fam.discard(s)

    rec(0, set())
    out = []
    for fam in res:
        fs = set(fam)
        if all((a | b) in fs for a in fam for b in fam):
            out.append(sorted(fam))
    return out


if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    fams = union_closed_families(m)
    print("union-closed families on", m, "points:", len(fams))
    worst = {}
    for fam in fams:
        n = len(fam)
        if n < 3:
            continue
        idx = {s: i for i, s in enumerate(fam)}
        op = [[idx[s | t] for t in fam] for s in fam]
        r = r_of(fam, op)
        slack = r - (n - 1) // 2
        if n not in worst or slack < worst[n][0]:
            worst[n] = (slack, fam)
    for n in sorted(worst):
        print(f"n={n}: min r - floor((n-1)/2) = {worst[n][0]}  e.g. {worst[n][1]}")
