"""OEIS A399793: how many bad subsets of {1..n} have the maximum size a(n), and are they all even?

For each n, count the bad m-subsets of {1..n} for m = a(n) (and m = a(n) - 1), and how many of
them consist of even numbers only.  Same exact pruned search as search.py (run lemma, dense
completion, memo), but each node returns the number of bad completions instead of stopping at
the first one; the memo stores counts, which depend only on the same key.

a(n) is taken from search.py's exact results (passed in as A below, checked against the
entry's data for n <= 31).

Run: python experiments/oeis-A399793/claude/count.py [N]
"""
import sys
import time
from math import comb

from search import bad, ell, formula, run_len

# a(0..58) from search.py (exact, all sizes); a(2..31) agree with the OEIS data.
A = [0, 0, 1, 2, 2, 3, 4, 4, 5, 5, 5, 6, 6, 7, 7, 7, 8, 8, 9, 9, 10, 10, 10, 10, 11, 11,
     13, 13, 14, 14, 14, 14, 15, 15, 17, 17, 18, 18, 18, 18, 19, 19, 21, 21, 22, 22, 22, 22,
     23, 23, 25, 25, 26, 26, 26, 26, 27, 27, 29]


class Counter:
    def __init__(self, cand, m, dense):
        self.cand = cand      # candidate elements, decreasing
        self.m = m
        self.dense = dense    # cand is {1..cand[0]}, so the dense-completion prune applies
        self.memo = {}

    def top_sum(self, i, r):
        return sum(self.cand[i:i + r])

    def count(self, B, T, k, i):
        r = self.m - k
        if r == 0:
            return 0 if (B >> (T // 2)) & 1 else 1
        if len(self.cand) - i < r:
            return 0
        v = self.cand[i]
        if run_len(B, T) >= v:
            return 0
        if self.dense and r > A[v] and comb(v, v - r) <= 20000:
            e = ell(v, r)
            if e >= 2:
                c = T // 2
                s = (B & ((2 << c) - 1)).bit_length() - 1
                if T - 2 * s <= e - 2:
                    return 0
        W = self.top_sum(i, r)
        key = (T & 1, r, i, ((B << W) >> (T // 2)) & ((1 << (2 * W + 2)) - 1))
        got = self.memo.get(key)
        if got is not None:
            return got
        res = self.count(B | (B << v), T + v, k + 1, i + 1) + self.count(B, T, k, i + 1)
        self.memo[key] = res
        return res


def count_bad(n, m, evens_only=False):
    cand = list(range(n - (n % 2), 0, -2)) if evens_only else list(range(n, 0, -1))
    return Counter(cand, m, dense=not evens_only).count(1, 0, 0, 0)


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 36
    t0 = time.time()
    for n in range(2, N + 1):
        m = A[n]
        tot, ev = count_bad(n, m), count_bad(n, m, True)
        tot1, ev1 = count_bad(n, m - 1), count_bad(n, m - 1, True)
        print(f"n={n:3d} a(n)={m:3d} formula={formula(n):3d}  bad sets of size a(n): {tot:6d} "
              f"(all-even {ev:6d})   of size a(n)-1: {tot1:7d} (all-even {ev1:7d})  "
              f"({time.time() - t0:.1f}s)", flush=True)


if __name__ == "__main__":
    main()
