"""Compute the integer polynomial k with
  (x^2+x^3+2x^4)*((1-x^2)^2 - N^2) - ((1-x^2)*N^2 + 3*N^3) = 8*k,  N = x - x^2 - 4x^3.
Used as the linear_combination coefficient in ClaudeMod8.lean. Runtime < 1 s."""


def mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def scal(c, p):
    return [c * a for a in p]


D = [1, 0, -1]
N = [0, 1, -1, -4]
Q = [0, 0, 1, 1, 2]
N2 = mul(N, N)
lhs = mul(Q, add(mul(D, D), scal(-1, N2)))
rhs = add(mul(D, N2), scal(3, mul(N2, N)))
E = add(lhs, scal(-1, rhs))
print("E =", E)
assert all(c % 8 == 0 for c in E)
k = [c // 8 for c in E]
print("k =", k)
print(" + ".join(f"({c}) * X^{i}" for i, c in enumerate(k) if c))
