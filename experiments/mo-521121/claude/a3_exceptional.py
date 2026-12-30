"""a = 3: describe where the row-shift map phi(l) = (l1+2, l2+1, l3) (zero rows stay zero, variant
'z'; and variant 'a' for comparison) fails, i.e. which R-orbits are not fully 'good' (phi defined,
lands in T, commutes with rowmotion, preserves antichain size). For each bad R-orbit print its
ideals (row lengths), its size-word, and whether phi fails there; also print the T-orbits not hit
by phi(good orbits), with their size-words.
Usage: python experiments/mo-521121/claude/a3_exceptional.py B [var]
"""
import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from convex_order import build  # noqa: E402

b = int(sys.argv[1]) if len(sys.argv) > 1 else 6
var = sys.argv[2] if len(sys.argv) > 2 else "z"
a = 3
n = a + b
Rp = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
Tp = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]


def setup(P, rowstart):
    idx, down, sdown, sup = build(P)
    m = len(P)
    full = (1 << m) - 1

    def tomask(ls):
        x = 0
        for i, L in enumerate(ls, start=1):
            for j in range(L):
                x |= 1 << idx[(i, rowstart(i) + j)]
        return x

    def fromask(x):
        return tuple(sum(1 for (i2, j2) in P if i2 == i and (x >> idx[(i2, j2)]) & 1) for i in range(1, a + 1))

    def rho(I):
        C = full & ~I
        newI = 0
        y = C
        while y:
            low = y & -y
            t = low.bit_length() - 1
            if not (sdown[t] & C):
                newI |= down[t]
            y ^= low
        return newI

    def size(I):
        cnt = 0
        y = I
        while y:
            low = y & -y
            t = low.bit_length() - 1
            if not (sup[t] & I):
                cnt += 1
            y ^= low
        return cnt

    return tomask, fromask, rho, size


tR, fR, rhoR, szR = setup(Rp, lambda i: 1)
tT, fT, rhoT, szT = setup(Tp, lambda i: i)


def inT(m):
    for i in range(3):
        if not (0 <= m[i] <= n - 2 * (i + 1) + 1):
            return False
    for i in range(2):
        if m[i + 1] > 0 and m[i + 1] > m[i] - 1:
            return False
    return True


Rid = [l for l in product(range(b + 1), repeat=3) if l[0] >= l[1] >= l[2]]
Tid = [m for m in product(range(n), repeat=3) if inT(m)]
s = (2, 1, 0)


def phi(l):
    return tuple((l[i] + s[i]) if (var == "a" or l[i] > 0) else 0 for i in range(3))


def orbits_of(ids, to, fr, rho):
    seen = {}
    out = []
    for l in ids:
        if l in seen:
            continue
        orb = []
        x = to(l)
        while True:
            y = fr(x)
            if y in seen:
                break
            seen[y] = len(out)
            orb.append(y)
            x = rho(x)
        out.append(orb)
    return out, seen


def canon(word):
    rots = [word[i:] + word[:i] for i in range(len(word))]
    return min(rots)


Ro, _ = orbits_of(Rid, tR, fR, rhoR)
To, Tseen = orbits_of(Tid, tT, fT, rhoT)


def why(l):
    m = phi(l)
    if not inT(m):
        return "phi(l) not in T"
    rl = fR(rhoR(tR(l)))
    if not inT(phi(rl)):
        return "phi(rho l) not in T"
    if fT(rhoT(tT(m))) != phi(rl):
        return "no commute: rhoT phi=%s phi rho=%s" % (fT(rhoT(tT(m))), phi(rl))
    if szR(tR(l)) != szT(tT(m)):
        return "size %d vs %d" % (szR(tR(l)), szT(tT(m)))
    return None


hitT = set()
quiet = len(sys.argv) > 3 and sys.argv[3] == "summary"
print("b=%d var=%s" % (b, var))
badR = []
for o in Ro:
    bad = [(l, why(l)) for l in o if why(l)]
    word = "".join(str(szR(tR(l))) for l in o)
    if not bad:
        hitT.add(Tseen[phi(o[0])])
        continue
    badR.append((o, word))
    if quiet:
        continue
    print("R-orbit len %d word %s (canon %s): %d bad" % (len(o), word, canon(word), len(bad)))
    for l in o:
        w = why(l)
        print("    %s size %d %s" % (l, szR(tR(l)), "" if w is None else "<- " + w))
if not quiet:
    print("T-orbits not hit by phi of a good R-orbit:")
badT = []
for t, o in enumerate(To):
    if t in hitT:
        continue
    word = "".join(str(szT(tT(m))) for m in o)
    badT.append((o, word))
    if not quiet:
        print("T-orbit len %d word %s (canon %s): %s" % (len(o), word, canon(word), " ".join(str(m) for m in o)))


def onerow(o):
    return any(x[1] == 0 and x[2] == 0 for x in o)


# summary: are the bad orbits exactly the orbits through one-row ideals (j,0,0)?
oneR = [o for o in Ro if onerow(o)]
oneT = [o for o in To if onerow(o)]
print("bad R orbits %d (all through (j,0,0): %s); R orbits through (j,0,0): %d"
      % (len(badR), all(onerow(o) for o, _ in badR), len(oneR)))
print("bad T orbits %d (all through (j,0,0): %s); T orbits through (j,0,0): %d"
      % (len(badT), all(onerow(o) for o, _ in badT), len(oneT)))
print("bad orbit lengths R %s T %s" % (sorted(set(len(o) for o, _ in badR)), sorted(set(len(o) for o, _ in badT))))
cR = sorted(canon(w) for _, w in badR)
cT = sorted(canon(w) for _, w in badT)
common = [w for w in cR if w in cT]
print("necklaces common to bad R and bad T: %s" % common)
