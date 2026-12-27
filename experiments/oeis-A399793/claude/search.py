"""OEIS A399793: compute a(n) further than brute force, with an exact pruned search.

S is good iff floor(T/2) is a subset sum of S (T = sum of S); a(n) = largest bad S in {1..n}.
Subset sums are symmetric (s is one iff T - s is), so when floor(T/2) is a subset sum the
maximal run of consecutive subset sums containing it is a symmetric interval [L, T-L].
Call its length T-2L+1 the "middle run" of S (0 if S is bad).

Method (exact, no heuristics):
* a(n) >= a(n-1), and a bad set of size > a(n-1) must contain n.  So for each n we only
  search sets that contain n, of every size m = a(n-1)+1, ..., n (one search per size:
  badness is not inherited by subsets, so we may not stop at the first size without one).
* Depth-first search choosing elements in decreasing order, keeping the subset-sum bitset B
  of the chosen part P (total T); r elements are still to come, all from {1..v}.
* Prune 1 (run lemma): if the middle run of P has length >= v, every completion is good.
  Adding x <= (run length) to a set with middle run [L, T-L] gives the middle run
  [L, T+x-L], and all remaining elements are <= v.
* Prune 2 (dense completion): let ell(v, r) be the smallest middle run of an r-subset Q of
  {1..v} (computed exactly by enumerating the complements; only used when r > a(v), so
  every such Q is good, and when the enumeration is small).  If P has a subset sum s with
  |2s - T| <= ell(v, r) - 2, every completion is good: with c = floor((T+T_Q)/2) and the
  middle run [L', T_Q-L'] of Q (2L' <= T_Q - ell + 1), one checks
  2L' <= 2(c-s) <= 2(T_Q-L'), so c - s is a subset sum of Q and c one of P u Q.
* Memo: whether a node has a bad completion depends only on (T mod 2, r, v) and on the bits
  of B within Wmax of floor(T/2), Wmax = r*v - r(r-1)/2 (the largest possible T_Q).

Run: python experiments/oeis-A399793/claude/search.py [N] [ELL_LIMIT] [WORKERS]
"""
import sys
import time
from math import comb


def formula(n):
    return n // 2 if n % 8 in (2, 3, 4, 5) else n // 2 - 1


def run_len(B, T):
    """Length of the run of 1-bits of B around T/2 (0 if floor(T/2) is not a subset sum)."""
    c = T // 2
    if not (B >> c) & 1:
        return 0
    x = ~(B >> c)
    hi = c + (x & -x).bit_length() - 2  # last set bit of the run going up
    return 2 * hi - T + 1


def bad(S):
    T = sum(S)
    B = 1
    for x in S:
        B |= B << x
    return not (B >> (T // 2)) & 1


ELL = {}


def ell(v, r):
    """Smallest middle run over all r-subsets of {1..v} (enumerating the v-r excluded)."""
    if (v, r) in ELL:
        return ELL[(v, r)]
    best = [10 ** 9]

    def rec(x, B, T, skips):
        # elements 1..x-1 decided; skips = how many of x..v may still be excluded
        if x > v:
            best[0] = min(best[0], run_len(B, T))
            return
        if skips < v - x + 1:  # include x (only if we are not forced to skip all the rest)
            rec(x + 1, B | (B << x), T + x, skips)
        if skips > 0:
            rec(x + 1, B, T, skips - 1)

    rec(1, 1, 0, v - r)
    ELL[(v, r)] = best[0]
    return best[0]


class Search:
    def __init__(self, m, a_known, ell_limit):
        self.m = m
        self.nodes = 0
        self.found = None
        self.memo = set()
        self.a = a_known          # a_known[v] = a(v) for v < n
        self.ell_limit = ell_limit

    def dense_bound(self, v, r):
        if r <= self.a[v] or comb(v, v - r) > self.ell_limit:
            return 0
        return ell(v, r)

    def dfs(self, B, T, chosen, v):
        self.nodes += 1
        r = self.m - len(chosen)
        if r == 0:
            if not (B >> (T // 2)) & 1:
                self.found = tuple(sorted(chosen))
                return True
            return False
        if v < r:
            return False
        if run_len(B, T) >= v:
            return False  # prune 1
        e = self.dense_bound(v, r)
        if e >= 2:
            c = T // 2
            s = (B & ((2 << c) - 1)).bit_length() - 1  # largest subset sum <= T/2
            if T - 2 * s <= e - 2:
                return False  # prune 2
        W = r * v - r * (r - 1) // 2
        key = (T & 1, r, v, ((B << W) >> (T // 2)) & ((1 << (2 * W + 2)) - 1))
        if key in self.memo:
            return False
        chosen.append(v)
        if self.dfs(B | (B << v), T + v, chosen, v - 1):
            return True
        chosen.pop()
        if self.dfs(B, T, chosen, v - 1):
            return True
        self.memo.add(key)
        return False


def solve(task):
    """One size: is there a bad m-subset of {1..n} that contains n?  Returns (m, nodes, witness)."""
    n, m, a_known, ell_limit = task
    s = Search(m, a_known, ell_limit)
    s.dfs(1 | (1 << n), n, [n], n - 1)
    return m, s.nodes, s.found


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    ell_limit = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    pool = None
    if workers > 1:
        from multiprocessing import Pool
        pool = Pool(workers)
    t0 = time.time()
    a_known = [0, 0]  # a(0), a(1) = 0: {1} is good
    for n in range(2, N + 1):
        best, wit, nodes = a_known[n - 1], None, 0
        # Badness is not inherited by subsets ({1, 3} is bad, {1} is good), so every size
        # m > a(n-1) is searched, not only until the first size without a bad set.
        tasks = [(n, m, a_known, ell_limit) for m in range(a_known[n - 1] + 1, n + 1)]
        results = pool.map(solve, tasks, chunksize=1) if pool else map(solve, tasks)
        for m, cnt, found in results:
            nodes += cnt
            if found is not None and m > best:
                best, wit = m, found
                assert bad(wit) and len(wit) == best and max(wit) == n
        a_known.append(best)
        tag = "=" if best == formula(n) else (">" if best > formula(n) else "<")
        print(f"n={n:3d} a(n)={best:3d} formula={formula(n):3d} {tag} nodes={nodes:>12,d} "
              f"new witness={wit}  ({time.time() - t0:.1f}s)", flush=True)
    if pool:
        pool.close()


if __name__ == "__main__":
    main()
