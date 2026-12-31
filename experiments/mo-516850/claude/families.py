"""mo-516850, round 1 (claude): test structured graph families for C(G) = 2^(m-1).

C(G) = number of connected spanning subgraphs, by the subset recurrence over the component
of the lowest vertex (O(3^n)); E(S) is built incrementally from adjacency bitmasks.

Families tested (all n in the given range, standard library only, deterministic):
  * all circulant graphs C_n(S), S subset of {1..floor(n/2)}, n = 3..13;
  * prism C_k x K_2 with one apex vertex joined to the 4 corners of one square face
    (the asker's n=7 graph is k=3), k = 3..6;
  * Moebius ladders and prisms themselves, k = 3..6;
  * C_k x K_2 with an apex joined to all 2k vertices, k = 3..6.
Prints every half graph found and a summary.
"""
import time


def conn_count(n, edges):
    adj = [0] * n
    for a, b in edges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    N = 1 << n
    E = [0] * N
    for mask in range(1, N):
        low = (mask & -mask).bit_length() - 1
        rest = mask & (mask - 1)
        E[mask] = E[rest] + bin(adj[low] & rest).count("1")
    C = [0] * N
    for mask in range(1, N):
        if mask & (mask - 1) == 0:
            C[mask] = 1
            continue
        v = mask & -mask
        rest = mask ^ v
        acc = 0
        s = (rest - 1) & rest  # proper subsets of rest, T = v|s != mask
        while True:
            T = v | s
            acc += C[T] << E[mask ^ T]
            if s == 0:
                break
            s = (s - 1) & rest
        C[mask] = (1 << E[mask]) - acc
    return C[N - 1]


def is_half(n, edges):
    m = len(edges)
    return m >= 1 and conn_count(n, edges) == 1 << (m - 1)


def circulant(n, S):
    es = set()
    for i in range(n):
        for s in S:
            j = (i + s) % n
            if i != j:
                es.add((min(i, j), max(i, j)))
    return sorted(es)


def prism(k, moebius=False):
    es = []
    for i in range(k):
        es.append((i, (i + 1) % k))
        es.append((k + i, k + (i + 1) % k))
        es.append((i, k + i))
    if moebius:
        es = [e for e in es if e not in ((k - 1, 0), (2 * k - 1, k))]
        es += [(k - 1, k), (0, 2 * k - 1)]
    return es


def main():
    t0 = time.time()
    hits = []
    for n in range(3, 14):
        for bits in range(1, 1 << (n // 2)):
            S = [i + 1 for i in range(n // 2) if bits >> i & 1]
            es = circulant(n, S)
            if is_half(n, es):
                hits.append(("circulant", n, S, len(es)))
                print("HALF circulant n=%d S=%s m=%d" % (n, S, len(es)))
    print("circulants n=3..13 done, %.1fs" % (time.time() - t0))
    for k in range(3, 7):
        n = 2 * k + 1
        es = prism(k) + [(2 * k, 0), (2 * k, 1), (2 * k, k), (2 * k, k + 1)]
        r = is_half(n, es)
        print("prism k=%d + apex on a square: n=%d m=%d half=%s" % (k, n, len(es), r))
        es2 = prism(k) + [(2 * k, i) for i in range(2 * k)]
        print("prism k=%d + full apex: n=%d m=%d half=%s" % (k, n, len(es2), is_half(n, es2)))
        print("prism k=%d: half=%s ; moebius k=%d: half=%s" % (
            k, is_half(2 * k, prism(k)), k, is_half(2 * k, prism(k, True))))
    print("total hits:", hits)
    print("runtime %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
