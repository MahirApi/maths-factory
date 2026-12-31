"""Print the first rows of the mo-509200 triangle and a few derived columns,
to look for structure (and for OEIS lookups). Runs in well under a second.
Usage: python experiments/mo-509200/claude/rows.py [N]
"""
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10


def rows(N):
    out = {1: [None, 1]}
    for n in range(2, N + 1):
        prev = out[n - 1]
        row = [None] * (n + 1)
        row[1] = 1
        for k in range(2, n):
            row[k] = prev[k] + (n - k + 1) * row[k - 1] + (n - k) * prev[k - 1]
        row[n] = row[n - 1]
        out[n] = row
    return out


R = rows(N)
for n in range(1, N + 1):
    print(n, R[n][1:])
print("flattened:", ",".join(str(x) for n in range(1, min(N, 7) + 1) for x in R[n][1:]))
for d in range(0, 4):
    print("diagonal T(n, n-%d):" % d, [R[n][n - d] for n in range(d + 1, N + 1)])
for k in range(2, 5):
    print("column %d:" % k, [R[n][k] for n in range(k, N + 1)])
