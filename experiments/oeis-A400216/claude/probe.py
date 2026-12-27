"""OEIS A400216 / A400217 / A400218: scaled coordinates of a Boerdijk-Coxeter helix.

Vertices v(0..3) are the tetrahedron (-1,-1,-1), (-1,1,1), (1,-1,1), (1,1,-1) in the order of
the entries' examples; v(n+4) is the reflection of v(n) in the plane through v(n+1), v(n+2),
v(n+3) (each new tetrahedron shares a face with the previous one).  Coordinate i of v(n),
scaled by 3^(n-3) for n >= 4 (by 1 for n <= 3), must equal the coefficients of the three
conjectured g.f.s.

The script checks: (1) the reflection recurrence reproduces the OEIS data, (2) the three
conjectured g.f.s agree with the scaled coordinates for n < N, (3) one affine isometry
S(p) = M p + t with M orthogonal, det M = 1, maps v(n) to v(n+1) for all n < N.
Run: python experiments/oeis-A400216/claude/probe.py [N]   (default N = 400, about 2 s)
"""
import sys
from fractions import Fraction as F

N = int(sys.argv[1]) if len(sys.argv) > 1 else 400


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def sc(c, a): return tuple(c * x for x in a)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(u, v): return (u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0])


def refl(p, a, b, c):
    n = cross(sub(b, a), sub(c, a))
    return sub(p, sc(2 * dot(sub(p, a), n) / dot(n, n), n))


v = [tuple(map(F, t)) for t in [(-1, -1, -1), (-1, 1, 1), (1, -1, 1), (1, 1, -1)]]
while len(v) < N:
    v.append(refl(v[-4], v[-3], v[-2], v[-1]))


def scaled(i, n):
    x = v[n][i] * (1 if n <= 3 else 3 ** (n - 3))
    assert x.denominator == 1
    return int(x)


X, Y, Z = ([scaled(i, n) for n in range(N)] for i in range(3))
dataX = [-1,-1,1,1,5,31,83,361,1373,3895,15803,50449,154613,580879,1717475,5616889,19470797,56506279,191825867,618195745,1827325157,6239681791,19032942707,58321973641,195142538045,577395661591,1833773717723,5920407224881,17430033083093]
dataY = [-1,1,-1,1,5,1,77,169,413,3145,5573,23761,104117,196369,993725,3115129,7293773,35259481,89862197,270243745,1123535717,2630035489,9586834733,33287781961,80430818045,320118478441,945468327077,2563091910769,10046230134293]
dataZ = [-1,1,1,-1,5,1,-13,151,-163,265,3323,-6929,24053,44881,-159805,943879,-211507,-1271591,26121803,-35647265,79679717,518667169,-1242104173,4949458039,5328243005,-24016681559,173636777627,-101824261169,-25715808043,4408436020465]
print("data X/Y/Z reproduced:", X[:len(dataX)] == dataX, Y[:len(dataY)] == dataY, Z[:len(dataZ)] == dataZ)


def series(num, den, n_terms):
    out = []
    for n in range(n_terms):
        s = (num[n] if n < len(num) else 0) - sum(den[j] * out[n - j] for j in range(1, min(n, len(den) - 1) + 1))
        assert s % den[0] == 0
        out.append(s // den[0])
    return out


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


den_xy = pmul(pmul([-1, 3], [-1, 3]), [1, 4, 9])      # (3x-1)^2 (9x^2+4x+1)
num_x = [-1, 1, 9, 23, -66, -84, 54]                  # 54x^6 - 84x^5 - 66x^4 + 23x^3 + 9x^2 + x - 1
num_y = [-1, 3, 3, 15, -90, 84, -54]                  # -54x^6 + 84x^5 - 90x^4 + 15x^3 + 3x^2 + 3x - 1
den_z = [-1, -1, 3, 27]                               # 27x^3 + 3x^2 - x - 1
num_z = [1, 0, -5, -24, 26, 18]                       # 18x^5 + 26x^4 - 24x^3 - 5x^2 + 1
print(f"g.f.s agree for n < {N}:", series(num_x, den_xy, N) == X, series(num_y, den_xy, N) == Y,
      series(num_z, den_z, N) == Z)

M = [[F(2, 3), F(2, 3), F(1, 3)], [F(2, 3), F(-1, 3), F(-2, 3)], [F(-1, 3), F(2, 3), F(-2, 3)]]
t = (F(2, 3), F(2, 3), F(2, 3))
S = lambda p: tuple(dot(M[i], p) + t[i] for i in range(3))
MtM = [[sum(M[k][i] * M[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
       + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
print("M orthogonal:", MtM == [[1, 0, 0], [0, 1, 0], [0, 0, 1]], " det M =", det)
print(f"v(n+1) = M v(n) + t for all n < {N - 1}:", all(S(v[n]) == v[n + 1] for n in range(N - 1)))
