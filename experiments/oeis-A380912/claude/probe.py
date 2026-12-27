"""OEIS A380912 (Two-Catalan triangle): is it made of the even rows of A089942?

A380912: T(n,k) = A027907(2n, k) - A027907(2n, k+1) in the entry's indexing, where the PARI
program reads t(2n, 2n+k) - t(2n, 2n+k+1), t(n, j) = coefficient of x^j in (1 + x + x^2)^n,
for 0 <= k <= 2n.
A089942: T(0,0) = 1, T(n,k) = 0 for k < 0 or k > n, T(n,0) = T(n-1,1),
T(n,k) = T(n-1,k-1) + T(n-1,k) + T(n-1,k+1) for k >= 1 (Deleham's comment).

Checks the OEIS data of both, then row 2n of A089942 = row n of A380912 for n <= 200, and the
general identity A089942(n,k) = t(n,n+k) - t(n,n+k+1) for n <= 400.
Run: python experiments/oeis-A380912/claude/probe.py   (a few seconds)
"""


def trinomial_rows(N):
    rows = [[1]]
    for _ in range(N):
        r = rows[-1]
        new = [0] * (len(r) + 2)
        for j, c in enumerate(r):
            new[j] += c
            new[j + 1] += c
            new[j + 2] += c
        rows.append(new)
    return rows


def a089942_rows(N):
    rows = [[1]]
    for n in range(1, N + 1):
        p = rows[-1] + [0, 0]
        row = [p[1]] + [(p[k - 1] + p[k] + p[k + 1]) for k in range(1, n + 1)]
        rows.append(row)
    return rows


if __name__ == "__main__":
    N = 400
    t = trinomial_rows(N)
    A = a089942_rows(N)
    tt = lambda n, j: t[n][j] if 0 <= j <= 2 * n else 0
    flat = [x for r in A[:9] for x in r]
    assert flat[:45] == [1, 0, 1, 1, 1, 1, 1, 3, 2, 1, 3, 6, 6, 3, 1, 6, 15, 15, 10, 4, 1, 15, 36, 40,
                         29, 15, 5, 1, 36, 91, 105, 84, 49, 21, 6, 1, 91, 232, 280, 238, 154, 76, 28,
                         7, 1]
    T = lambda n, k: tt(2 * n, 2 * n + k) - tt(2 * n, 2 * n + k + 1)
    flat2 = [T(n, k) for n in range(5) for k in range(2 * n + 1)]
    assert flat2 == [1, 1, 1, 1, 3, 6, 6, 3, 1, 15, 36, 40, 29, 15, 5, 1, 91, 232, 280, 238, 154, 76,
                     28, 7, 1]
    ok_even = all(A[2 * n][k] == T(n, k) for n in range(201) for k in range(2 * n + 1))
    ok_general = all(A[n][k] == tt(n, n + k) - tt(n, n + k + 1) for n in range(N + 1) for k in range(n + 1))
    print("data ok; even rows match for n <= 200:", ok_even, "; general identity for n <= 400:", ok_general)
