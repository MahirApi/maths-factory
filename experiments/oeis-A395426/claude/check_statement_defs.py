# Review check for oeis-A395426 (claude-opus-5-5, 2026-12-24). Runtime about 10 s; covers n*k <= 15.
# Model of the Lean definition: T n k = #{ rooted s : s subset of grid n k },
# rooted s = { shift s (-p) : p in s }.  Compare with OEIS data and the formula.
oeis = [2,3,11,5,45,401,9,185,3393,57857,17,753,27905,954369,31522817]
def T(n, k):
    cells = [(i, j) for i in range(n) for j in range(k)]
    codes = set()
    for mask in range(1 << (n * k)):
        s = [cells[b] for b in range(n * k) if mask >> b & 1]
        code = frozenset(frozenset((x - p[0], y - p[1]) for (x, y) in s) for p in s)
        codes.add(code)
    return len(codes)
def formula(n, k):
    return 2**(n*k) - 2**(n*(k-1)) - 2**((n-1)*k) + 2**((n-1)*(k-1)) + 1
idx = 0
for n in range(1, 6):
    for k in range(1, n + 1):
        if n * k > 16:
            idx += 1
            print(n, k, "skip", oeis[idx-1], formula(n, k))
            continue
        t = T(n, k)
        print(n, k, t, oeis[idx], formula(n, k), t == oeis[idx] == formula(n, k))
        idx += 1
