# Screen check for oeis-A395426 (claude-opus-5-5, 2026-12-24).
# Idea: every nonempty translation class of subsets of the n x k grid has exactly one
# member that touches row 0 and column 0 (shift by the minimum row and minimum column).
# Then T(n,k) = 1 + #{subsets touching row 0 and column 0}, which is the OEIS formula
# by inclusion-exclusion.  This script checks both facts by brute force for n*k <= 16.
# Runtime: about 20 s on the owner's PC.

def classes(n, k):
    cells = [(i, j) for i in range(n) for j in range(k)]
    seen = {}
    for mask in range(1 << (n * k)):
        s = [cells[b] for b in range(n * k) if mask >> b & 1]
        if not s:
            continue
        m1 = min(x for x, _ in s)
        m2 = min(y for _, y in s)
        rep = frozenset((x - m1, y - m2) for (x, y) in s)
        code = frozenset(frozenset((x - p[0], y - p[1]) for (x, y) in s) for p in s)
        seen.setdefault(code, set()).add(rep)
    return seen


def touching(n, k):
    cells = [(i, j) for i in range(n) for j in range(k)]
    c = 0
    for mask in range(1 << (n * k)):
        s = [cells[b] for b in range(n * k) if mask >> b & 1]
        if any(x == 0 for x, _ in s) and any(y == 0 for _, y in s):
            c += 1
    return c


def formula(n, k):
    return 2**(n*k) - 2**(n*(k-1)) - 2**((n-1)*k) + 2**((n-1)*(k-1)) + 1


ok = True
for n in range(1, 17):
    for k in range(1, n + 1):
        if n * k > 16:
            continue
        cl = classes(n, k)
        unique = all(len(r) == 1 for r in cl.values())
        t = len(cl) + 1
        tc = touching(n, k)
        good = unique and t == tc + 1 == formula(n, k)
        ok &= good
        print(n, k, t, tc + 1, formula(n, k), "unique reps" if unique else "NOT UNIQUE", good)
print("all ok" if ok else "MISMATCH")
