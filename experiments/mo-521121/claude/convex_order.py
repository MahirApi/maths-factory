"""Probe for MathOverflow 521121 (Tony Lee): rectangle R=[a]x[b] vs trapezoid
T={(i,j): 1<=i<=a, i<=j<=n-i}, n=a+b, rowmotion rho(A)=min(P minus downset(A)) on antichains.
S_k(A)=sum_{t<k}|rho^t A|, F_k(q)=sum_A q^{S_k(A)}.
Question: is H_k=(F_{R,k}-F_{T,k})/(1-q)^2 a polynomial with nonnegative coefficients for
1<=k<=n, and zero exactly for k in {1,n-1,n}?
Usage: python convex_order.py NMAX [NMIN]   (checks all 2<=a<=b with NMIN<=a+b<=NMAX)
Standard library only, deterministic.
"""
import sys
import time


def build(elems):
    idx = {e: t for t, e in enumerate(elems)}
    m = len(elems)
    down = [0] * m
    sdown = [0] * m
    sup = [0] * m
    for t, (i, j) in enumerate(elems):
        for u, (i2, j2) in enumerate(elems):
            if i2 <= i and j2 <= j:
                down[t] |= 1 << u
                if u != t:
                    sdown[t] |= 1 << u
            if i2 >= i and j2 >= j and u != t:
                sup[t] |= 1 << u
    return idx, down, sdown, sup


def ideals_rect(a, b, idx):
    out = []

    def rec(i, maxlen, mask):
        if i > a:
            out.append(mask)
            return
        rowmask = 0
        for L in range(0, maxlen + 1):
            if L > 0:
                rowmask |= 1 << idx[(i, L)]
            rec(i + 1, L, mask | rowmask)

    rec(1, b, 0)
    return out


def ideals_trap(a, b, idx):
    n = a + b
    out = []

    # rows must be "nonempty prefix": if row i empty, rows > i empty
    def rec2(i, prevm, mask):
        if i > a:
            out.append(mask)
            return
        cap = n - 2 * i + 1
        if i > 1:
            cap = min(cap, prevm - 1)
        out.append(mask)  # row i (and all later) empty
        rowmask = 0
        for m in range(1, cap + 1):
            rowmask |= 1 << idx[(i, i + m - 1)]
            rec2(i + 1, m, mask | rowmask)

    rec2(1, 10**9, 0)
    return out


def orbit_sizes(ideals, m, down, sdown, sup):
    full = (1 << m) - 1
    bits = list(range(m))
    seen = set()
    orbits = []
    for I0 in ideals:
        if I0 in seen:
            continue
        orb = []
        I = I0
        while True:
            seen.add(I)
            # antichain size of max(I)
            cnt = 0
            x = I
            while x:
                low = x & -x
                t = low.bit_length() - 1
                if not (sup[t] & I):
                    cnt += 1
                x ^= low
            orb.append(cnt)
            C = full & ~I
            newI = 0
            x = C
            while x:
                low = x & -x
                t = low.bit_length() - 1
                if not (sdown[t] & C):
                    newI |= down[t]
                x ^= low
            I = newI
            if I == I0:
                break
        orbits.append(orb)
    return orbits


def dist(orbits, k):
    d = {}
    for orb in orbits:
        L = len(orb)
        ext = orb * ((k // L) + 2)
        s = sum(ext[:k])
        for st in range(L):
            d[s] = d.get(s, 0) + 1
            s += ext[st + k] - ext[st]
    return d


def H_of(dR, dT):
    hi = max(max(dR), max(dT))
    diff = [dR.get(e, 0) - dT.get(e, 0) for e in range(hi + 1)]
    # divide by (1-q)^2: divide by (1-q) twice, i.e. partial sums twice
    for _ in range(2):
        out = []
        acc = 0
        for c in diff:
            acc += c
            out.append(acc)
        if out[-1] != 0:
            return None
        diff = out[:-1]
    return diff


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    nmin = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    t0 = time.time()
    bad = []
    for n in range(nmin, nmax + 1):
        for a in range(2, n // 2 + 1):
            b = n - a
            R = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
            T = [(i, j) for i in range(1, a + 1) for j in range(i, n - i + 1)]
            iR, dR_, sdR, suR = build(R)
            iT, dT_, sdT, suT = build(T)
            IR = ideals_rect(a, b, iR)
            IT = ideals_trap(a, b, iT)
            oR = orbit_sizes(IR, len(R), dR_, sdR, suR)
            oT = orbit_sizes(IT, len(T), dT_, sdT, suT)
            zeroks = []
            negs = []
            for k in range(1, n + 1):
                H = H_of(dist(oR, k), dist(oT, k))
                if H is None:
                    negs.append((k, "not divisible"))
                    continue
                if any(c < 0 for c in H):
                    negs.append((k, "negative", H))
                if all(c == 0 for c in H):
                    zeroks.append(k)
            ok = (not negs) and zeroks == [1, n - 1, n]
            print("a=%d b=%d #ideals R=%d T=%d orbitsR=%d orbitsT=%d zero k=%s %s" % (
                a, b, len(IR), len(IT), len(oR), len(oT), zeroks, "OK" if ok else "FAIL %s" % negs[:3]))
            if a == 4 and b == 4:
                print("  H_2 =", H_of(dist(oR, 2), dist(oT, 2)))
            if not ok:
                bad.append((a, b))
            sys.stdout.flush()
    print("failures:", bad, "time %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
