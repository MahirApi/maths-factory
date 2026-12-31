"""Follow-up to family.py at N = 2n: explain the P-invariant coincidences.

family.py 7 8 reported, for n = 8 (N = 16), 127 matching classes but only 123 distinct
P-invariants, all coincidences inside groups with equal distance-profile certificates. This
script groups the matching classes by certificate, tests isomorphism inside each group by
backtracking, and, for every non-isomorphic pair in a group, compares the P-invariants
directly (computing P only for those graphs).

Usage: python experiments/mo-519774/claude/check16.py [n]   (default 8)
Deterministic; standard library only.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0].rsplit("\\", 1)[0])
from family import pi_classes, two_cycles, wl_hash, last_matrix_float, invariant  # noqa: E402


def isomorphic(A, B):
    N = len(A)
    if sorted(map(len, A)) != sorted(map(len, B)):
        return False
    Aset = [set(a) for a in A]
    Bset = [set(b) for b in B]
    order = []  # BFS order in A for good pruning
    seen = set()
    for s in range(N):
        if s in seen:
            continue
        q = [s]; seen.add(s)
        for u in q:
            order.append(u)
            for w in A[u]:
                if w not in seen:
                    seen.add(w); q.append(w)
    mp = {}
    used = set()

    def bt(k):
        if k == N:
            return True
        u = order[k]
        for v in range(N):
            if v in used or len(B[v]) != len(A[u]):
                continue
            ok = True
            for w, x in mp.items():
                if (w in Aset[u]) != (x in Bset[v]):
                    ok = False
                    break
            if ok:
                mp[u] = v; used.add(v)
                if bt(k + 1):
                    return True
                del mp[u]; used.discard(v)
        return False

    return bt(0)


if __name__ == "__main__":
    t0 = time.time()
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    reps = pi_classes(n)
    groups = {}
    for pi in reps:
        adj = two_cycles(n, pi)
        groups.setdefault(wl_hash(adj), []).append((pi, adj))
    iso_classes = 0
    nonios_pairs = []
    for g in groups.values():
        cls = []  # list of representatives of isomorphism classes within this group
        for pi, adj in g:
            if not any(isomorphic(adj, a) for _, a in cls):
                cls.append((pi, adj))
        iso_classes += len(cls)
        if len(cls) > 1:
            nonios_pairs.append(cls)
    print(f"n={n} (N={2*n}): {len(reps)} matching classes, {len(groups)} certificate groups, "
          f"{iso_classes} isomorphism classes; groups holding non-isomorphic graphs: "
          f"{len(nonios_pairs)}")
    for cls in nonios_pairs:
        invs = [invariant(last_matrix_float(2 * n, a)) for _, a in cls]
        same = len(set(invs)) < len(invs)
        print("  group", [pi for pi, _ in cls], "equal P-invariant:" , same)
    print(f"runtime {time.time()-t0:.1f}s")
