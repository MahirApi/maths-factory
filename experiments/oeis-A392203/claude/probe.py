"""OEIS A392203: G.f. A(x) = Sum_{n>=2} a(n) x^n satisfies A(x - A(x)) = x^2 + x*A(x).

Conjecture (Paul D. Hanna): a(2n) == 1 (mod 8) and a(2n+1) == 3 (mod 8) for n >= 1.
Equivalently A(x) == R(x) := x^2 (1 + 3x) / (1 - x^2) in (Z/8)[[x]].

The script (1) computes a(n) exactly from the functional equation (coefficient recursion),
checks the data and the mod-8 pattern for n <= N; (2) checks the exact polynomial congruence
that says R satisfies the functional equation in (Z/8)[[x]]:
  with u = (x - x^2 - 4x^3)/(1 - x^2) = x - R(x),
  R(u) = u^2 (1+3u)/(1-u^2) and x^2 + x R(x) = (x^2 + x^3 + 2x^4)/(1 - x^2),
  i.e.  Nu^2 (Du + 3 Nu) (1 - x^2) == (x^2 + x^3 + 2x^4) Du (Du^2 - Nu^2)  (mod 8),
  where Nu = x - x^2 - 4x^3, Du = 1 - x^2 (all denominators have constant term 1).
Since the functional equation determines a(n) from a(2..n-1) (also mod 8), (2) proves the
conjecture; (1) is a sanity check.
Run: python experiments/oeis-A392203/claude/probe.py [N]   (default N = 120)
"""
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 120


def mul(a, b, n):
    r = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[:n - i]):
                r[i + j] += x * y
    return r


def compose(A, U, n):
    # A(U) truncated to n terms, U has zero constant term
    res = [0] * n
    p = [1] + [0] * (n - 1)
    for k in range(n):
        if k > 0:
            p = mul(p, U, n)
        if k < len(A) and A[k]:
            res = [r + A[k] * q for r, q in zip(res, p)]
    return res


# exact coefficients: solve for a(n) one at a time
A = [0] * N
for n in range(2, N):
    # with a(n) = 0, compute defect of [x^n] in A(x - A) - x^2 - x A; then a(n) = -defect
    U = [0, 1] + [-c for c in A[2:]]
    L = compose(A, U, n + 1)
    R = [0] * (n + 1)
    R[2] += 1
    for i in range(n):
        R[i + 1] += A[i]
    A[n] = -(L[n] - R[n])
data = [1,3,17,131,1209,12603,143705,1757491,22757185,309200275,4379508569,64351215435,977255533513,15293433060851,246053862272561,4062182941958115,68709331512058329,1189147445297326075,21035145258308840825,379963541493964080211,7002903321182451248641]
print("data reproduced:", A[2:2 + len(data)] == data)
print(f"mod-8 pattern (1 for even n, 3 for odd n) for 2 <= n < {N}:",
      all(A[n] % 8 == (1 if n % 2 == 0 else 3) for n in range(2, N)))


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def padd(a, b):
    m = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(m)]


def psc(c, a): return [c * x for x in a]


Nu = [0, 1, -1, -4]
Du = [1, 0, -1]
lhs = pmul(pmul(pmul(Nu, Nu), padd(Du, psc(3, Nu))), [1, 0, -1])
rhs = pmul(pmul([0, 0, 1, 1, 2], Du), padd(pmul(Du, Du), psc(-1, pmul(Nu, Nu))))
diff = padd(lhs, psc(-1, rhs))
print("polynomial congruence holds mod 8:", all(c % 8 == 0 for c in diff))
print("  (and fails mod 16:", not all(c % 16 == 0 for c in diff), ")")
