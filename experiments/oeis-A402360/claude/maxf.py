"""For each r, the largest number of squarefree factorizations f(n) over n < primorial(r).

If max f(n) < Bell(r) for all n < primorial(r), the A402360 conjecture
a(Bell(r)) = primorial(r) follows (f(primorial(r)) = Bell(r)).
Reuses f and signatures_below from probe.py.
Usage: python experiments/oeis-A402360/claude/maxf.py [R]   (default 10)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe import PRIMES, bell, f, signatures_below  # noqa: E402


def main():
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    prim = 1
    for r in range(1, R + 1):
        prim *= PRIMES[r - 1]
        if r < 2:
            continue
        best = max(((f(sig), n, sig) for n, sig in signatures_below(prim)
                    if n < prim))
        # also the max over n with omega(n) = r-1 and over Omega(n) >= r
        print(f"r={r} Bell={bell(r)} max f below primorial = {best[0]} at n={best[1]} "
              f"sig={best[2]}  ratio={best[0]/bell(r):.4f}", flush=True)


if __name__ == "__main__":
    main()
