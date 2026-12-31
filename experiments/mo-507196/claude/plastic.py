"""MO 507196 Statement 2: parity construction in the plastic-number field.
Z[t], t^3 = t + 1 (t = plastic number ~1.3247, real; x^3 - x - 1 irreducible
over Q, so distinct integer triples (u,v,w) = u + v t + w t^2 are distinct reals).
2 is inert (x^3 + x + 1 irreducible mod 2). phi(u,v,w) = u + v mod 2.
A = {1, t^-1, t^-3} = {1, t^2 - 1, t^2 - t}: phi(a) = 1 for all a, and
1 + t + t^3 = 2 + 2t = 0 mod 2, so phi(x/1)+phi(x/a2)+phi(x/a3) = 0 for all x.
B = {x : phi(x) = 1, |x| <= X, |x'| <= Z} (x real embedding, x' complex one).
Then x in all three aB is impossible (1+1+1 != 0) but a(A+B) all share phi = 0.
Usage: python experiments/mo-507196/claude/plastic.py X Z [X Z ...]"""
import sys
import cmath

RHO = 1.324717957244746
# complex roots of x^3 - x - 1: x^2 + RHO x + 1/RHO = 0
SIG = complex(-RHO / 2, (4 / RHO - RHO * RHO) ** 0.5 / 2)


def mul(x, y):
    a0, a1, a2 = x
    b0, b1, b2 = y
    c0 = a0 * b0
    c1 = a0 * b1 + a1 * b0
    c2 = a0 * b2 + a1 * b1 + a2 * b0
    c3 = a1 * b2 + a2 * b1
    c4 = a2 * b2
    # t^3 = t + 1, t^4 = t^2 + t
    return (c0 + c3, c1 + c3 + c4, c2 + c4)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2])


def emb(x):
    u, v, w = x
    return u + v * RHO + w * RHO * RHO, abs(u + v * SIG + w * SIG * SIG)


def counts(A, B):
    S = {add(a, b) for a in A for b in B}
    big = {mul(a, s) for a in A for s in S}
    small = {mul(a, b) for a in A for b in B}
    return len(S), len(big), len(small)


A = [(1, 0, 0), (-1, 0, 1), (0, -1, 1)]


def inv3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return [[(e * i - f * h) / det, (c * h - b * i) / det, (b * f - c * e) / det],
            [(f * g - d * i) / det, (a * i - c * g) / det, (c * d - a * f) / det],
            [(d * h - e * g) / det, (b * g - a * h) / det, (a * e - b * d) / det]]


S2 = SIG * SIG
MINV = inv3([[1, RHO, RHO * RHO], [1, SIG.real, S2.real], [0, SIG.imag, S2.imag]])


def make_B(X, Z):
    # coefficient bounds from (x, Re z, Im z) = M (u, v, w)
    bu = int(abs(MINV[0][0]) * X + (abs(MINV[0][1]) + abs(MINV[0][2])) * Z) + 2
    bv = int(abs(MINV[1][0]) * X + (abs(MINV[1][1]) + abs(MINV[1][2])) * Z) + 2
    B = []
    R2 = RHO * RHO
    for u in range(-bu, bu + 1):
        for v in range(-bv, bv + 1):
            if (u + v) % 2 == 0:
                continue
            base = u + v * RHO
            lo = int((-X - base) / R2) - 1
            hi = int((X - base) / R2) + 1
            for w in range(lo, hi + 1):
                r, c = emb((u, v, w))
                if abs(r) <= X and c <= Z:
                    B.append((u, v, w))
    return B


if __name__ == "__main__":
    assert abs(RHO ** 3 - RHO - 1) < 1e-12 and abs(SIG ** 3 - SIG - 1) < 1e-12
    args = [float(a) for a in sys.argv[1:]] or [2, 2, 4, 4]
    for i in range(0, len(args), 2):
        X, Z = args[i], args[i + 1]
        B = make_B(X, Z)
        s, big, small = counts(A, B)
        print("X", X, "Z", Z, "|B|", len(B), "|A+B|", s, "|(A+B)A|", big, "|BA|", small,
              "margin", big - small)
