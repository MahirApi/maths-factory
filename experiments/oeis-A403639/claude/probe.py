"""Scout probe for OEIS A403639: a(n) = max |S|, S subset of {1..n}, such that for x < y in S
with y - x >= 2, (y - x) does not divide y.  Conjecture: a(n) = ceil(n/2) + ceil(floor(log2 n)/2).

Computes a(n) exactly by a maximum-independent-set branch and bound on the conflict graph
(x ~ y iff y - x >= 2 and (y - x) | y), and compares with the conjectured formula.
Usage: python probe.py [N]
"""
import sys
from functools import lru_cache


def conj(n):
    return (n + 1) // 2 + ((n.bit_length() - 1) + 1) // 2


def mis_size(n):
    # vertices 1..n -> bits 0..n-1
    adj = [0] * n
    for x in range(1, n + 1):
        for y in range(x + 2, n + 1):
            if y % (y - x) == 0:
                adj[x - 1] |= 1 << (y - 1)
                adj[y - 1] |= 1 << (x - 1)

    best = [0]

    def popc(m):
        return bin(m).count("1")

    def rec(cand, size):
        if cand == 0:
            if size > best[0]:
                best[0] = size
            return
        if size + popc(cand) <= best[0]:
            return
        # vertex of max degree within cand; if all degrees 0 take all
        maxd, v = -1, -1
        c = cand
        while c:
            b = c & -c
            i = b.bit_length() - 1
            d = popc(adj[i] & cand)
            if d > maxd:
                maxd, v = d, i
            c ^= b
        if maxd == 0:
            rec(0, size + popc(cand))
            return
        # degree-<=1 vertices could be taken greedily; keep it simple: branch on v
        rec(cand & ~(1 << v) & ~adj[v], size + 1)  # take v
        rec(cand & ~(1 << v), size)  # skip v

    rec((1 << n) - 1, 0)
    return best[0]


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    bad = []
    vals = []
    for n in range(1, N + 1):
        a = mis_size(n)
        vals.append(a)
        if a != conj(n):
            bad.append((n, a, conj(n)))
    print("a(1..%d) =" % N, vals)
    print("mismatches with conjecture:", bad)


if __name__ == "__main__":
    main()
