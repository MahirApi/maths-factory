"""Witness graphs for the six exceptional windows of A400369 (deep round 3).

For each exceptional (J, D) the target is t = C(J,3) + C(J,2) - D on J+2 vertices.
Witness: K_m (m = J-1) on 0..m-1, plus x ~ X, y ~ Y + {x}, z ~ Z + {x, y}.
Triangles = C(m,3) + C(|X|,2) + C(|Y|,2) + |Y&X| + C(|Z|,2) + |Z&X| + |Z&Y| + 1.

The script builds the sets from Venn region sizes, checks the formula against the target,
counts the triangles of the actual graph by brute force, and prints Lean finset literals.
Runtime: well under a second.  Usage: python experiments/oeis-A400369/claude/exc3.py
"""
from itertools import combinations
from math import comb

# J, D, |X|, |Y|, |Z|, |XY|, |XZ|, |YZ|, |XYZ|  (Venn sizes from deep round 1)
DATA = [
    (9, 4, 5, 6, 7, 3, 4, 6, 3),
    (10, 1, 6, 7, 8, 4, 5, 6, 3),
    (11, 3, 6, 8, 9, 4, 5, 8, 4),
    (15, 2, 6, 13, 13, 5, 5, 12, 4),
    (19, 10, 6, 17, 17, 5, 5, 16, 4),
    (21, 7, 9, 18, 19, 7, 8, 17, 6),
]


def build(m, x, y, z, xy, xz, yz, xyz):
    regions = {
        "xyz": xyz, "xy": xy - xyz, "xz": xz - xyz, "yz": yz - xyz,
    }
    regions["x"] = x - xyz - regions["xy"] - regions["xz"]
    regions["y"] = y - xyz - regions["xy"] - regions["yz"]
    regions["z"] = z - xyz - regions["xz"] - regions["yz"]
    assert all(v >= 0 for v in regions.values()), regions
    assert sum(regions.values()) <= m
    X, Y, Z = set(), set(), set()
    v = 0
    for name, size in regions.items():
        for _ in range(size):
            if "x" in name:
                X.add(v)
            if "y" in name:
                Y.add(v)
            if "z" in name:
                Z.add(v)
            v += 1
    return X, Y, Z


def brute(m, X, Y, Z):
    n = m + 3
    xv, yv, zv = m, m + 1, m + 2
    adj = [[False] * n for _ in range(n)]
    for i in range(m):
        for j in range(m):
            adj[i][j] = i != j
    for S, w in ((X, xv), (Y | {xv}, yv), (Z | {xv, yv}, zv)):
        for u in S:
            adj[u][w] = adj[w][u] = True
    return sum(1 for a, b, c in combinations(range(n), 3) if adj[a][b] and adj[a][c] and adj[b][c])


def lean_set(S):
    return "{" + ", ".join(str(s) for s in sorted(S)) + "}"


for (J, D, *venn) in DATA:
    m = J - 1
    X, Y, Z = build(m, *venn)
    formula = (comb(m, 3) + comb(len(X), 2) + comb(len(Y), 2) + len(Y & X)
               + comb(len(Z), 2) + len(Z & X) + len(Z & Y) + 1)
    target = comb(J, 3) + comb(J, 2) - D
    b = brute(m, X, Y, Z)
    print(f"J={J} D={D} r={comb(J,2)-D} target={target} formula={formula} brute={b} "
          f"ok={formula == target == b}")
    print(f"  X={lean_set(X)} Y={lean_set(Y)} Z={lean_set(Z)}")
    print(f"  cards |X|={len(X)} |Y|={len(Y)} |YX|={len(Y & X)} |Z|={len(Z)} "
          f"|ZX|={len(Z & X)} |ZY|={len(Z & Y)}")
