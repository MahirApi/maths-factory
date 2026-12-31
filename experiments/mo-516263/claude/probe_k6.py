"""Probe for MathOverflow 516263 (scout, claude-opus-5-5).

Search 2-dimensional simplicial complexes whose 1-skeleton is the complete graph K_v
and which have exactly t triangles.  For such complexes L_0 is the Laplacian of K_v
(same for all), and the spectra of L_1, L_2 are determined by the spectrum of
B^T B where B = boundary_2 (edges x triangles) together with L_0's spectrum.
(Nonzero spectrum of L_1 = nonzero spec of d1^T d1 (= that of L_0) union nonzero
spec of B B^T (= that of B^T B); multiplicity of 0 is then forced by the dimension.)
So two such complexes have identical Hodge spectra in every degree iff the
characteristic polynomials of B^T B agree.

For every group with equal characteristic polynomial we compute the torsion of
H_1(K; Z) (Smith normal form of B; H_0 is Z since K_v is connected; H_2 is free).
We report groups containing complexes with different H_1 torsion.

Usage: python experiments/mo-516263/claude/probe_k6.py [v] [t]
Standard library only, deterministic.
"""
import sys
import itertools
from collections import defaultdict
from math import gcd


def charpoly(M):
    """Characteristic polynomial coefficients of an integer matrix (Faddeev-LeVerrier
    over the integers; division by k is exact)."""
    n = len(M)
    I = [[int(i == j) for j in range(n)] for i in range(n)]
    coeffs = [1]
    Mk = [row[:] for row in M]  # M * N_{k-1}, starting with N_0 = I
    N = I
    for k in range(1, n + 1):
        AM = [[sum(M[i][l] * N[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
        tr = sum(AM[i][i] for i in range(n))
        assert tr % k == 0
        c = -tr // k
        coeffs.append(c)
        N = [[AM[i][j] + (c if i == j else 0) for j in range(n)] for i in range(n)]
    return tuple(coeffs)


def smith_invariants(A):
    """Nonzero invariant factors of an integer matrix (list of lists)."""
    A = [row[:] for row in A]
    m = len(A)
    n = len(A[0]) if m else 0
    inv = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        while True:
            # find pivot of smallest abs value in submatrix rows r.., cols c..
            best = None
            for i in range(r, m):
                for j in range(c, n):
                    if A[i][j] != 0 and (best is None or abs(A[i][j]) < abs(A[best[0]][best[1]])):
                        best = (i, j)
            if best is None:
                return inv
            i, j = best
            A[r], A[i] = A[i], A[r]
            for row in A:
                row[c], row[j] = row[j], row[c]
            p = A[r][c]
            done = True
            for i in range(r + 1, m):
                q = A[i][c] // p
                if q:
                    A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                if A[i][c] != 0:
                    done = False
            for j in range(c + 1, n):
                q = A[r][j] // p
                if q:
                    for i2 in range(m):
                        A[i2][j] -= q * A[i2][c]
                if A[r][j] != 0:
                    done = False
            if not done:
                continue
            # divisibility condition
            bad = None
            for i in range(r + 1, m):
                for j in range(c + 1, n):
                    if A[i][j] % p != 0:
                        bad = i
                        break
                if bad is not None:
                    break
            if bad is not None:
                A[r] = [a + b for a, b in zip(A[r], A[bad])]
                continue
            inv.append(abs(p))
            r += 1
            break
    return inv


def main():
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    if len(sys.argv) > 2 and sys.argv[2] == "all":
        for t in range(1, v * (v - 1) * (v - 2) // 6 + 1):
            run(v, t)
    else:
        run(v, int(sys.argv[2]) if len(sys.argv) > 2 else 10)


def run(v, t):
    verts = range(v)
    edges = list(itertools.combinations(verts, 2))
    eidx = {e: i for i, e in enumerate(edges)}
    tris = list(itertools.combinations(verts, 3))
    cols = []
    for (a, b, c) in tris:
        col = [0] * len(edges)
        col[eidx[(b, c)]] += 1
        col[eidx[(a, c)]] -= 1
        col[eidx[(a, b)]] += 1
        cols.append(col)
    # Gram matrix of all triangle columns
    G = [[sum(x * y for x, y in zip(cols[i], cols[j])) for j in range(len(tris))] for i in range(len(tris))]
    # one representative per orbit of the vertex relabelling action (isomorphic
    # complexes have equal spectra and equal torsion)
    tidx = {T: i for i, T in enumerate(tris)}
    perm_maps = []
    for p in itertools.permutations(verts):
        perm_maps.append([tidx[tuple(sorted((p[a], p[b], p[c])))] for (a, b, c) in tris])
    seen = set()
    reps = []
    count = 0
    for S in itertools.combinations(range(len(tris)), t):
        count += 1
        mask = 0
        for j in S:
            mask |= 1 << j
        if mask in seen:
            continue
        reps.append(S)
        for pm in perm_maps:
            m2 = 0
            for j in S:
                m2 |= 1 << pm[j]
            seen.add(m2)
    groups = defaultdict(list)
    for S in reps:
        M = [[G[i][j] for j in S] for i in S]
        cp = charpoly(M)
        groups[cp].append(S)
    print(f"v={v} t={t}: {count} complexes, {len(reps)} orbits, {len(groups)} distinct spectra")
    tcount = defaultdict(int)
    for S in reps:
        B = [[cols[j][e] for j in S] for e in range(len(edges))]
        tcount[tuple(x for x in smith_invariants(B) if x > 1)] += 1
    print("  H1 torsion types among orbits:", dict(tcount))
    found = 0
    for cp, members in groups.items():
        if len(members) < 2:
            continue
        tors = {}
        for S in members:
            B = [[cols[j][e] for j in S] for e in range(len(edges))]
            invs = tuple(x for x in smith_invariants(B) if x > 1)
            tors.setdefault(invs, S)
            if len(tors) > 1:
                break
        if len(tors) > 1:
            found += 1
            if found <= 5:
                print("charpoly", cp)
                for invs, S in tors.items():
                    print("  torsion", invs, "triangles", [tris[j] for j in S])
    print("groups with differing H1 torsion:", found)


if __name__ == "__main__":
    main()
