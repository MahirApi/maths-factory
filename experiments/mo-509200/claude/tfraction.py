"""Check the Elvey Price-Sokal T-fraction at x=1 against the triangle's diagonal.

T-fraction 1/(1 - d1 t - a1 t/(1 - d2 t - a2 t/(1 - ...))) with a_i = i, d_i = i-1,
expanded as a power series by truncated series arithmetic (independent of the triangle),
compared with T(n,n) from the asker's recurrence: [t^(n-1)] CF == T(n,n).
Usage: python tfraction.py [N]   (default N = 60)
"""
import sys


def series_inv(f, N):
    # 1/f for power series f with f[0] = 1 (integer coefficients)
    g = [0] * N
    g[0] = 1
    for m in range(1, N):
        g[m] = -sum(f[j] * g[m - j] for j in range(1, m + 1))
    return g


def tfraction(N):
    # depth N is enough to get coefficients t^0..t^(N-1) exactly
    tail = [1] + [0] * (N - 1)  # innermost truncated as 1
    for i in range(N, 0, -1):
        a, d = i, i - 1
        # level i: 1/(1 - d t - a t * tail)
        den = [0] * N
        den[0] = 1
        if N > 1:
            den[1] -= d
        for j in range(N - 1):
            den[j + 1] -= a * tail[j]
        tail = series_inv(den, N)
    return tail


def triangle_diag(N):
    T = {}
    diag = []
    for n in range(1, N + 1):
        T[(n, 1)] = 1
        for k in range(2, n):
            T[(n, k)] = T.get((n - 1, k), 0) + (n - k + 1) * T[(n, k - 1)] + (n - k) * T.get((n - 1, k - 1), 0)
        if n >= 2:
            T[(n, n)] = T[(n, n - 1)]
        diag.append(T[(n, n)])
    return diag


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    cf = tfraction(N)
    dg = triangle_diag(N)
    ok = all(cf[n - 1] == dg[n - 1] for n in range(1, N + 1))
    print("first terms:", cf[:8])
    print("T(n,n) == [t^(n-1)] T-fraction for 1 <= n <=", N, ":", ok)
