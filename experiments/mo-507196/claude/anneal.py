"""MO 507196 Statement 2: simulated annealing for |(A+B)A| < |BA|.
By scaling (A,B) -> (qA, qB) every rational example becomes an integer one, so
A is a fixed small set of integers and B ranges over subsets of [-L, L].
Objective: margin = |(A+B)A| - |BA| (a counterexample has margin < 0).
Deterministic (seeded). Usage:
python experiments/mo-507196/claude/anneal.py L ITERS RESTARTS"""
import sys
import math
import random


def margin(A, B):
    big = {a * (c + b) for a in A for c in A for b in B}
    small = {a * b for a in A for b in B}
    return len(big) - len(small)


AS = [(1, 2), (1, 3), (1, -2), (2, 3), (1, -1, 2), (1, 2, 4), (1, 2, 3), (1, 3, 9),
      (1, 2, 4, 8), (1, 2, 3, 6), (1, -1, 2, -2), (2, 3, 4, 6), (1, 2, 3, 4)]

if __name__ == "__main__":
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    iters = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    rng = random.Random(507196)
    universe = list(range(-L, L + 1))
    for A in AS:
        bestA = None
        for r in range(restarts):
            B = set(rng.sample(universe, rng.randint(3, 2 * L)))
            m = margin(A, B)
            for it in range(iters):
                T = 2.0 * (1 - it / iters) + 0.05
                x = rng.choice(universe)
                B2 = set(B)
                if x in B2:
                    if len(B2) <= 1:
                        continue
                    B2.remove(x)
                else:
                    B2.add(x)
                m2 = margin(A, B2)
                if m2 <= m or rng.random() < math.exp(-(m2 - m) / T):
                    B, m = B2, m2
                if bestA is None or m < bestA[0]:
                    bestA = (m, sorted(B))
                if m < 0:
                    break
            if bestA[0] < 0:
                break
        print("A", A, "best margin", bestA[0], "|B|", len(bestA[1]),
              "B", bestA[1] if bestA[0] <= 0 else "")
        sys.stdout.flush()
