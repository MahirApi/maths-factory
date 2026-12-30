"""Check the Borcea-Branden route to Conjecture 6.6 of arXiv 2612.29742 by exact arithmetic.

Claim tested (finite version of the argument):
  eta(x I, mu_1 A, ..., mu_N A)  (Borcea-Branden mixed determinant, Definition 2.5)
    == sum_sigma sgn(sigma) x^fix(sigma) prod_{cycles c, |c|>=2} (sum_k mu_k^|c|) prod_{v in c} A[v][sigma v]
and it is real-rooted for every real mu_k (Theorem 2.6).
Also checks that p_m = sum_{k in Z} (2/((2k+1)pi))^m equals |t_{m-1}| (tanh coefficients),
so the cycle weight in the paper's Theorem 6.3 is z_m = -2 p_m (m even >= 4).

Standard library only, deterministic (seed 2026). Runtime: a few seconds.
"""
import itertools
import math
import random
from fractions import Fraction as F

random.seed(2026)


def padd(p, q):
    r = [F(0)] * max(len(p), len(q))
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pmul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def det(M):
    M = [row[:] for row in M]
    n = len(M)
    d = F(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return F(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            if f:
                for k in range(c, n):
                    M[r][k] -= f * M[c][k]
    return d


def eta(A, mus):
    """eta(xI, mu_1 A, ..., mu_N A) as polynomial in x (coeff list, low degree first)."""
    n = len(A)
    N = len(mus)
    total = [F(0)]
    for f in itertools.product(range(N + 1), repeat=n):
        term = F(1)
        deg = 0
        for k in range(N + 1):
            S = [i for i in range(n) if f[i] == k]
            if k == 0:
                deg = len(S)
            else:
                term *= mus[k - 1] ** len(S) * det([[A[i][j] for j in S] for i in S])
                if term == 0:
                    break
        if term:
            total = padd(total, [F(0)] * deg + [term])
    return total


def cycles(perm):
    seen = [False] * len(perm)
    out = []
    for s in range(len(perm)):
        if not seen[s]:
            c = []
            v = s
            while not seen[v]:
                seen[v] = True
                c.append(v)
                v = perm[v]
            out.append(c)
    return out


def cycle_formula(A, p):
    n = len(A)
    total = [F(0)]
    for perm in itertools.permutations(range(n)):
        cs = cycles(perm)
        sign = (-1) ** sum(len(c) - 1 for c in cs)
        term = F(sign)
        fix = 0
        for c in cs:
            if len(c) == 1:
                fix += 1
                continue
            term *= p(len(c))
            for v in c:
                term *= A[v][perm[v]]
            if term == 0:
                break
        if term:
            total = padd(total, [F(0)] * fix + [term])
    return total


def sturm_real_root_count_ok(poly):
    """True iff all roots of poly (rational coeffs) are real, counted with multiplicity."""
    p = poly[:]
    deg = len(p) - 1
    # remove repeated factors: count distinct real roots of squarefree part, compare with
    # degrees via gcd chain multiplicities
    def deriv(q):
        return [i * q[i] for i in range(1, len(q))] or [F(0)]

    def pdivmod(a, b):
        a = a[:]
        q = [F(0)] * max(1, len(a) - len(b) + 1)
        while len(a) >= len(b) and any(a):
            c = a[-1] / b[-1]
            s = len(a) - len(b)
            q[s] = c
            for i, bc in enumerate(b):
                a[i + s] -= c * bc
            a.pop()
            while len(a) > 1 and a[-1] == 0:
                a.pop()
        return q, a

    def gcd(a, b):
        while any(b):
            _, r = pdivmod(a, b)
            a, b = b, r
        return a

    def sign_changes_at_inf(seq, neg):
        vals = []
        for q in seq:
            lead = q[-1]
            d = len(q) - 1
            v = lead * ((-1) ** d if neg else 1)
            if v != 0:
                vals.append(v)
        return sum(1 for a, b in zip(vals, vals[1:]) if (a > 0) != (b > 0))

    def distinct_real(q):
        seq = [q, deriv(q)]
        while len(seq[-1]) > 1 or seq[-1][0] != 0:
            _, r = pdivmod(seq[-2], seq[-1])
            if not any(r):
                break
            seq.append([-c for c in r])
        return sign_changes_at_inf(seq, True) - sign_changes_at_inf(seq, False)

    # real roots with multiplicity = sum over gcd chain of distinct real roots
    count = 0
    q = p
    while len(q) > 1:
        count += distinct_real(q)
        q = gcd(q, deriv(q))
        q = [c / q[-1] for c in q]
    return count == deg


def random_graph(n, prob):
    A = [[F(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if random.random() < prob:
                A[i][j] = A[j][i] = F(1)
    return A


def main():
    # 1. p_m vs tanh coefficients
    # tanh x = sum t_N x^N; t_{2j-1} = 2^{2j}(2^{2j}-1) B_{2j}/(2j)!
    def bernoulli(m):
        B = [F(0)] * (m + 1)
        B[0] = F(1)
        for k in range(1, m + 1):
            B[k] = -sum(math.comb(k + 1, j) * B[j] for j in range(k)) / (k + 1)
        return B

    Bn = bernoulli(20)
    for m in range(2, 21, 2):
        t = F(2 ** m * (2 ** m - 1)) * Bn[m] / math.factorial(m)
        s = sum((2 / ((2 * k + 1) * math.pi)) ** m for k in range(-200000, 200000))
        print(f"m={m:2d}  |t_(m-1)|={float(abs(t)):.15f}  sum mu^m={s:.15f}  z_m=-2p_m={-2*abs(t)}")

    # 2. mixed determinant identity and real-rootedness for random real mu
    graphs = []
    C4 = [[F(0)] * 4 for _ in range(4)]
    for i in range(4):
        C4[i][(i + 1) % 4] = C4[(i + 1) % 4][i] = F(1)
    graphs.append(("C4", C4))
    K4 = [[F(int(i != j)) for j in range(4)] for i in range(4)]
    graphs.append(("K4", K4))
    for t in range(6):
        n = random.choice([4, 5])
        graphs.append((f"G{t}(n={n})", random_graph(n, 0.6)))
    ok = True
    for name, A in graphs:
        for trial in range(2):
            N = random.choice([2, 3])
            mus = [F(random.randint(-9, 9), random.randint(1, 5)) for _ in range(N)]
            e = eta(A, mus)
            c = cycle_formula(A, lambda m: sum(mu ** m for mu in mus))
            same = e == c
            rr = sturm_real_root_count_ok(e)
            ok &= same and rr
            print(f"{name:10s} mus={[str(m) for m in mus]}  identity={same}  real-rooted={rr}")
    # 3. exact Abar(C4) from p_2 = 1, p_4 = 1/3
    pex = {2: F(1), 4: F(1, 3)}
    print("Abar(C4) coefficients (low->high):", [str(c) for c in cycle_formula(C4, lambda m: pex.get(m, F(0)))])
    print("ALL OK" if ok else "FAILURE")


if __name__ == "__main__":
    main()
