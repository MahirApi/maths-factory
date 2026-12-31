"""Probe for mo-516850.

Question (Philip Weiss, MathOverflow 516850): are there infinitely many n for
which some simple graph on n vertices has exactly half of its spanning subgraphs
connected?  A spanning subgraph = any subset of the edges (on the same vertex
set); it is connected iff the resulting graph on all n vertices is connected.
A graph with m edges has 2^m spanning subgraphs, so "exactly half connected"
means the number C(G) of connected spanning subgraphs equals 2^(m-1).

We compute C(G) with the standard subset recurrence.  Fix v = lowest vertex of
a vertex set S; a spanning subgraph of G[S] decomposes by the component of v:
    2^E(S) = sum_{T subset S, v in T} C(G[T]) * 2^E(S\T)
so  C(G[S]) = 2^E(S) - sum_{T proper subset of S, v in T} C(G[T]) * 2^E(S\T).

This probe (standard library only, deterministic):
  1. verifies the triangle has C=4=2^(3-1) (fraction 1/2);
  2. exhaustively searches all labeled simple graphs on n=1..6 vertices and
     reports whether any has C(G)=2^(m-1) (the asker reports 0,1,1,0,0,0);
  3. verifies the asker's explicit n=7 construction has C=2^(m-1).
"""
import itertools
import sys


def edges_within(mask, adj_pairs):
    c = 0
    for (a, b) in adj_pairs:
        if (mask >> a) & 1 and (mask >> b) & 1:
            c += 1
    return c


def connected_spanning_count(n, edge_set):
    """Number of connected spanning subgraphs of the graph (V={0..n-1}, edge_set)."""
    adj_pairs = list(edge_set)
    full = (1 << n) - 1
    # E[mask] = number of edges inside mask
    E = [0] * (1 << n)
    for mask in range(1 << n):
        E[mask] = edges_within(mask, adj_pairs)
    C = [0] * (1 << n)
    for mask in range(1 << n):
        bits = bin(mask).count("1")
        if bits <= 1:
            C[mask] = 1
            continue
        v = (mask & -mask)  # lowest set bit (as a mask)
        rest = mask ^ v
        total = 1 << E[mask]
        # sum over proper subsets T of mask with v in T
        # T = v | (subset of rest), excluding T == mask
        sub = rest
        acc = 0
        # iterate over all subsets of rest
        s = rest
        while True:
            if s != rest:  # T = v|s is proper (s != rest means T != mask)
                T = v | s
                comp = mask ^ T
                acc += C[T] * (1 << E[comp])
            if s == 0:
                break
            s = (s - 1) & rest
        C[mask] = total - acc
    return C[full]


def is_connected(n, edge_set):
    if n <= 1:
        return True
    adj = {i: set() for i in range(n)}
    for (a, b) in edge_set:
        adj[a].add(b)
        adj[b].add(a)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


def main():
    # 1. triangle
    tri = [(0, 1), (1, 2), (0, 2)]
    c = connected_spanning_count(3, tri)
    print("triangle: C =", c, " m =", 3, " 2^(m-1) =", 1 << 2,
          " half?", c == (1 << 2))

    # 2. exhaustive search n=1..6
    print("\nExhaustive search over all labeled simple graphs:")
    for n in range(1, 7):
        all_edges = list(itertools.combinations(range(n), 2))
        found = 0
        total_graphs = 0
        for r in range(len(all_edges) + 1):
            for es in itertools.combinations(all_edges, r):
                total_graphs += 1
                m = len(es)
                if m == 0:
                    continue
                if not is_connected(n, es):
                    continue
                c = connected_spanning_count(n, es)
                if c == (1 << (m - 1)):
                    found += 1
        print(f"  n={n}: labeled graphs={total_graphs}, "
              f"count with C=2^(m-1) (connected) = {found}")

    # 3. asker's n=7 construction:
    # "triangular prism and join a new vertex to the four corners of one
    #  rectangular face."  Triangular prism: two triangles {0,1,2},{3,4,5}
    #  with matching edges 0-3,1-4,2-5.  One rectangular face is e.g.
    #  0-1-4-3 (square 0-1,1-4,4-3,3-0).  New vertex 6 joined to 0,1,3,4.
    prism = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5),
             (0, 3), (1, 4), (2, 5)]
    extra = [(6, 0), (6, 1), (6, 3), (6, 4)]
    g7 = prism + extra
    c = connected_spanning_count(7, g7)
    m = len(g7)
    print("\nn=7 construction (prism + vertex to a rectangular face):")
    print("  m =", m, " C =", c, " 2^(m-1) =", 1 << (m - 1),
          " half?", c == (1 << (m - 1)))


if __name__ == "__main__":
    main()
