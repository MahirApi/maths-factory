"""Scout probe for mo-514705 (weighted Frankl strengthening).

For a union-closed family F on [n] (containing a nonempty set), 0 <= m < n and x >= 0,
gap_k(x) = sum_{A in F, k in A} e_m(x restricted to A minus k)
         - sum_{A in F, k not in A} e_m(x restricted to A).
The conjecture says max_k gap_k(x) >= 0.  We search random families and, for each,
minimise max_k gap_k / (sum x)^m over x in the simplex by random restarts and
coordinate perturbation.  Deterministic (fixed seed).  Standard library only.
"""
import random
import itertools
import sys


def esym(vals, m):
    # elementary symmetric polynomial e_m of the list vals
    e = [1.0] + [0.0] * m
    for v in vals:
        for j in range(m, 0, -1):
            e[j] += e[j - 1] * v
    return e[m]


def union_close(sets):
    fam = set(sets)
    changed = True
    while changed:
        changed = False
        cur = list(fam)
        for a in cur:
            for b in cur:
                u = a | b
                if u not in fam:
                    fam.add(u)
                    changed = True
    return sorted(fam)


def worst(F, n, m, x):
    best = -1e300
    for k in range(n):
        bit = 1 << k
        g = 0.0
        for A in F:
            if A & bit:
                g += esym([x[i] for i in range(n) if (A >> i) & 1 and i != k], m)
            else:
                g -= esym([x[i] for i in range(n) if (A >> i) & 1], m)
        if g > best:
            best = g
    s = sum(x)
    return best / (s ** m if s > 0 else 1)


def optimise(F, n, m, rng, restarts=6, steps=300):
    bestval, bestx = 1e300, None
    for _ in range(restarts):
        x = [rng.random() ** 3 for _ in range(n)]
        v = worst(F, n, m, x)
        scale = 0.5
        for t in range(steps):
            y = list(x)
            i = rng.randrange(n)
            y[i] = max(0.0, y[i] + rng.gauss(0, scale))
            if rng.random() < 0.1:
                y[rng.randrange(n)] = 0.0
            w = worst(F, n, m, y)
            if w < v:
                x, v = y, w
            if t % 100 == 99:
                scale *= 0.5
        if v < bestval:
            bestval, bestx = v, x
    return bestval, bestx


def main():
    rng = random.Random(514705)
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    found = 0
    for t in range(trials):
        n = rng.randint(3, 6)
        r = rng.randint(1, 5)
        gens = [rng.randrange(1, 1 << n) for _ in range(r)]
        if rng.random() < 0.5:
            gens.append(0)
        F = union_close(gens)
        m = rng.randint(1, n - 1)
        v, x = optimise(F, n, m, rng)
        if v < -1e-9:
            found += 1
            print("VIOLATION n=%d m=%d F=%s val=%g x=%s" % (
                n, m, [bin(A)[2:].zfill(n)[::-1] for A in F], v,
                [round(c, 4) for c in x]))
            if found >= 5:
                break
    print("done", trials, "trials, violations:", found)


if __name__ == "__main__":
    main()
