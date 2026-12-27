"""Search for powerful m with r(m) = sigma(m)/usigma(m) = 2 having at most K distinct primes,
with NO bound on the size of m (complementary to powerful_search.py, which bounds m').

Same setup as powerful_search.py: primes in increasing order, the largest prime power P^E is
solved exactly (P in {floor(b/d), floor(b/d)+1}, P^E = (a(P-1)+b)/(bP-a(P-1))).

Middle primes: if s slots remain (this prime plus s-1 later ones, the last one included), the
product of ratios is < prod of q/(q-1) over the s smallest primes >= p, so p is bounded in terms
of the remaining target t. This makes the search finite for fixed K and a fixed exponent cap.
Middle exponents are capped at EMAX (the largest prime power has no cap). Middle primes come from
a sieve; if a branch is still feasible past the sieve limit, the run says INCOMPLETE and lists
the (t, slots) of those branches.

Usage: python experiments/oeis-A063880/claude/kbounded_search.py K [EMAX] [sieve limit]
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from powerful_search import r, sieve, solve_last  # noqa: E402


def main() -> None:
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    EMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    limit = int(float(sys.argv[3])) if len(sys.argv) > 3 else 10 ** 7
    t0 = time.time()
    primes = sieve(limit)
    pf = [p / (p - 1) for p in primes]
    # prefix sums of log(q/(q-1)) for fast products of consecutive ratios
    lp = [0.0]
    for x in pf:
        lp.append(lp[-1] + math.log(x))
    sols: set[tuple] = set()
    stats = {"nodes": 0}
    incomplete: list[tuple[float, int, tuple]] = []

    def max_log(i: int, j: int) -> float:
        """log of the product of q/(q-1) over primes[i:i+j]; inf past the sieve."""
        if i + j > len(primes):
            return math.inf
        return lp[i + j] - lp[i]

    def dfs(i0: int, slots: int, t: Fraction, chosen: tuple) -> None:
        stats["nodes"] += 1
        q = chosen[-1][0] if chosen else 1
        for P, E in solve_last(t, q):
            sols.add(chosen + ((P, E),))
        if slots < 2:
            return
        lt = math.log(float(t)) - 1e-12
        i = i0
        while True:
            if i >= len(primes):
                incomplete.append((float(t), slots, chosen))
                return
            # this prime and slots-1 later ones: best case are the next consecutive primes
            if max_log(i, slots) <= lt:
                return
            p = primes[i]
            for e in range(2, EMAX + 1):
                nt = t / r(p, e)
                if nt < 1:
                    break
                if nt == 1:
                    sols.add(chosen + ((p, e),))
                    break
                dfs(i + 1, slots - 1, nt, chosen + ((p, e),))
            i += 1

    dfs(0, K, Fraction(2), ())
    dt = time.time() - t0
    print(f"K = {K}, middle exponents <= {EMAX}, sieve limit {limit:.3g}: "
          f"nodes {stats['nodes']}, time {dt:.1f}s")
    if incomplete:
        print(f"INCOMPLETE: {len(incomplete)} branches still feasible past the sieve, e.g.")
        for tf, s, ch in sorted(incomplete, key=lambda x: x[0])[:10]:
            print(f"   t = 1 + {tf - 1:.3e}, slots {s}, after {ch}")
    for s in sorted(sols, key=lambda c: math.prod(p ** e for p, e in c)):
        m = math.prod(p ** e for p, e in s)
        d = dict(s)
        ok = d.get(2, 0) == 2 and d.get(3, 0) >= 3
        print(f"solution m = {' * '.join(f'{p}^{e}' for p, e in s)}  (m mod 216 = {m % 216}, "
              f"{'consistent with conjecture' if ok else 'COUNTEREXAMPLE'})")


if __name__ == "__main__":
    main()
