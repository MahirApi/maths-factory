"""Debug: look at the coefficients of A_3 around the expected period 15."""


def mul_1mqk(f, k):
    g = f[:]
    for i in range(len(f) - 1, k - 1, -1):
        g[i] -= f[i - k]
    return g


def div_1mqk(f, k):
    g = f[:]
    for i in range(k, len(g)):
        g[i] += g[i - k]
    return g


def A(m, N):
    f = [0] * (N + 1)
    f[0] = 1
    for j in range(1, m):
        f = mul_1mqk(f, 2 * j)
    for j in range(1, m + 1):
        f = div_1mqk(f, 2 * j - 1)
    return f


a = A(3, 100)
print(a[:50])
