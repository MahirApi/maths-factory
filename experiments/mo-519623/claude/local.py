"""Local (congruence) obstruction search for a^(a+b) + b^(b+c) = c^(c+a).

For a modulus M let lam = Carmichael lambda(M) and t = largest prime exponent in M.
For exponents e >= t, x^e mod M depends only on x mod M and e mod lam.  So, for
triples with all three exponents a+b, b+c, c+a >= t, the congruence mod M depends only
on (a, b, c) mod L = lcm(M, lam).  We count residue triples mod L satisfying it.
A count of 0 would be a local obstruction (for exponents >= t).

Usage: python experiments/mo-519623/claude/local.py [Mmax]
Standard library only.
"""
import math
import sys
import time


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def carmichael(n):
    lam = 1
    for p, e in factor(n).items():
        if p == 2:
            l = 1 if e == 1 else (2 if e == 2 else 2 ** (e - 2))
        else:
            l = (p - 1) * p ** (e - 1)
        lam = lam * l // math.gcd(lam, l)
    return lam


def count(M):
    f = factor(M)
    lam = carmichael(M)
    t = max(f.values())
    L = M * lam // math.gcd(M, lam)
    # pw[x][r] = x^e mod M for an exponent e >= t with e = r mod lam
    pw = []
    for x in range(M):
        row = []
        for r in range(lam):
            e = r
            while e < t:
                e += lam
            row.append(pow(x, e, M))
        pw.append(row)
    sols = 0
    for a in range(L):
        am, ra = a % M, a % lam
        for c in range(L):
            cm, rc = c % M, c % lam
            rhs = pw[cm][(rc + ra) % lam]
            for b in range(L):
                if (pw[am][(ra + b) % lam] + pw[b % M][(b + rc) % lam] - rhs) % M == 0:
                    sols += 1
    return L, sols


def main():
    Mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    t0 = time.time()
    for M in range(2, Mmax + 1):
        lam = carmichael(M)
        L = M * lam // math.gcd(M, lam)
        if L > 130:
            continue
        L, s = count(M)
        print("M=%d L=%d solutions mod L: %d of %d (%.4f)" % (M, L, s, L ** 3, s / L ** 3))
    print("time %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
