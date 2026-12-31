"""Symbolic (parametric) verification of the first-return formulas R_base, t_base
(MO 510810, deep round 1) for ALL m of a given parity with h >= H0.

States (p,q,r) are affine forms in the parameters (h, a, i).  Regions are sets of
linear constraints f >= 0 over the integers.  Every comparison the base rule needs
is decided by exact Fourier-Motzkin elimination (with Chvatal-Gomory rounding,
which is valid for integer points); when it is not decided, the region is split.
Long stretches are accelerated: on a "run" the types (L = [0,h), H = [h,m)) of the
three coordinates stay fixed, so T^3 is translation by a fixed v in {0,1}^3; the
run length k is the min of the distances to the type boundaries.  Inside a run,
every pair (2nd,3rd coordinate) that is evaluated is checked, with an extra integer
variable j for the run index, never to be a Y cell (that would be an earlier
return) and never to be a special cell of the odd base rule.

Soundness: a branch is only reported OK when the region-wise symbolic path reaches
Y with the conjectured (a', i', t).  Infeasibility is decided over the rationals
after integer rounding, so "infeasible" is always correct for integer points.
A reported failure may be spurious (a region with no integer point); the script
then searches for an integer point with h <= 40.

Usage: python experiments/mo-510810/claude/symbolic.py even|odd [H0]
"""
import sys
from math import gcd

NV = 4  # variables: h, a, i, j   (form = (const, h, a, i, j))


def F(c=0, h=0, a=0, i=0, j=0):
    return (c, h, a, i, j)


def add(f, g):
    return tuple(x + y for x, y in zip(f, g))


def sub(f, g):
    return tuple(x - y for x, y in zip(f, g))


def sc(k, f):
    return tuple(k * x for x in f)


def subst_j(f, g):
    """replace the variable j in f by the form g (g has no j)."""
    cj = f[4]
    base = f[:4] + (0,)
    return add(base, sc(cj, g))


def norm(f):
    g = 0
    for x in f[1:]:
        g = gcd(g, abs(x))
    if g == 0:
        return f
    return (f[0] // g,) + tuple(x // g for x in f[1:])


def feasible(cons):
    cs = set(norm(f) for f in cons)
    for v in range(1, NV + 1):
        if any(all(x == 0 for x in f[1:]) and f[0] < 0 for f in cs):
            return False
        pos = [f for f in cs if f[v] > 0]
        neg = [f for f in cs if f[v] < 0]
        new = set(f for f in cs if f[v] == 0)
        for p in pos:
            for n in neg:
                new.add(norm(add(sc(-n[v], p), sc(p[v], n))))
        cs = new
        if len(cs) > 20000:
            raise RuntimeError("FM blow-up")
    return all(f[0] >= 0 for f in cs)


def split(region, f):
    """yield (subregion, sign) with sign True where f >= 0, False where f <= -1."""
    out = []
    r1 = region + [f]
    if feasible(r1):
        out.append((r1, True))
    r2 = region + [sub(F(-1), f)]
    if feasible(r2):
        out.append((r2, False))
    return out


def always_zero(region, f):
    return not feasible(region + [sub(f, F(1))]) and not feasible(region + [sub(F(-1), f)])


def sample(region, hmax=40):
    for h in range(1, hmax + 1):
        for a in range(0, 2 * h + 2):
            for i in range(0, h + 2):
                pt = (1, h, a, i, 0)
                if all(sum(x * y for x, y in zip(f, pt)) >= 0 for f in region if f[4] == 0):
                    return (h, a, i)
    return None


class Sim:
    def __init__(self, par):
        self.par = par              # m = 2h + par
        self.m = F(par, 2)
        self.ok = 0
        self.fail = []
        self.undet = []
        self.maxsteps = 0
        self.traces = []
        self.cur_path = ()

    # ---- cell sets -------------------------------------------------------
    def y_conds(self, beta, gamma):
        """constraints (all >= 0) saying the pair (beta,gamma) is a Y cell."""
        m1 = sub(self.m, F(1))
        g = sub(add(beta, gamma), m1)
        return [sub(beta, F(1, 1)), g, sc(-1, g)]

    def special_cells(self):
        if self.par == 0:
            return []
        # (0,h): unmarked instead of marked; (m-1,h) = (2h,h): marked instead of unmarked
        return [(F(0), F(0, 1)), (F(0, 2), F(0, 1))]

    # ---- main ------------------------------------------------------------
    def run(self, name, region, start, expect):
        stack = [(region, start, F(0), 0, ())]
        while stack:
            reg, x, t, n, path = stack.pop()
            self.cur_path = path
            self.maxsteps = max(self.maxsteps, n)
            if n > 400:
                self.undet.append((name, "too many steps", sample(reg)))
                continue
            p, q, r = x
            if n > 0:
                # is x in Y ?
                yc = self.y_conds(q, r)
                inY = reg + yc
                if feasible(inY):
                    # split precisely: region where x in Y vs not
                    self.leaf(name, inY, x, t, expect)
                    # complement: not (q >= h+1 and q+r = m-1)
                    rest = []
                    for sr, s1 in split(reg, yc[0]):
                        if not s1:
                            rest.append(sr)
                            continue
                        for sr2, s2 in split(sr, yc[1]):
                            if not s2:
                                rest.append(sr2)
                                continue
                            for sr3, s3 in split(sr2, yc[2]):
                                if not s3:
                                    rest.append(sr3)
                    for sr in rest:
                        self.advance(name, sr, x, t, n, stack)
                    continue
            self.advance(name, reg, x, t, n, stack)

    def leaf(self, name, reg, x, t, expect):
        p, q, r = x
        ea, ei, et = expect
        got = (p, sub(q, F(0, 1)), t)
        bad = [k for k, (g, e) in enumerate(zip(got, (ea, ei, et))) if not always_zero(reg, sub(g, e))]
        if bad:
            self.fail.append((name, bad, got, sample(reg)))
        else:
            self.ok += 1
            self.traces.append((name, reg, self.cur_path))

    def types(self, reg, x):
        """yield (subregion, (tp,tq,tr)) with True = H."""
        out = [(reg, ())]
        for c in x:
            nxt = []
            for rg, ty in out:
                for sr, s in split(rg, sub(c, F(0, 1))):
                    nxt.append((sr, ty + (s,)))
            out = nxt
        return out

    @staticmethod
    def e_type(tb, tc):
        """base-rule increment from the types of the pair (b,c): 0 iff b in L, c in H."""
        return 0 if (not tb and tc) else 1

    def advance(self, name, reg, x, t, n, stack):
        for reg1, ty in self.types(reg, x):
            P, Q, R = ty
            v1 = self.e_type(Q, R)
            v2 = self.e_type(R, P)
            v3 = self.e_type(P, Q)
            v = (v1, v2, v3)
            tops = []
            for c, T, vk in zip(x, ty, v):
                if vk:
                    top = sub(self.m, F(1)) if T else F(-1, 1)
                    tops.append(sub(top, c))
            # choose the minimal candidate
            choices = [(reg1, None)]
            for idx in range(len(tops)):
                pass
            mins = []
            for idx, c in enumerate(tops):
                rg = [reg1]
                for jdx, d in enumerate(tops):
                    if jdx == idx:
                        continue
                    # c <= d  (strict for jdx < idx to keep disjoint)
                    f = sub(d, c) if jdx > idx else sub(sub(d, c), F(1))
                    rg = [sr for g in rg for sr, s in split(g, f) if s]
                for g in rg:
                    mins.append((g, c))
            for reg2, k in mins:
                for reg3, s in split(reg2, sub(k, F(1))):
                    if not s:
                        # k = 0 : single step
                        self.single(name, reg3, x, ty, t, n, stack)
                    else:
                        self.macro(name, reg3, x, v, k, t, n, stack)

    def single(self, name, reg, x, ty, t, n, stack):
        p, q, r = x
        P, Q, R = ty
        e0 = self.e_type(Q, R)
        # special cells of the odd rule
        branches = [(reg, e0)]
        for (sb, scc) in self.special_cells():
            nb = []
            for rg, e in branches:
                c1 = sub(q, sb)
                c2 = sub(r, scc)
                eq = [c1, sc(-1, c1), c2, sc(-1, c2)]
                if feasible(rg + eq):
                    nb.append((rg + eq, 1 - e0))
                # complement of (q = sb and r = scc)
                for s1r, s1 in split(rg, c1):
                    for s2r, s2 in split(s1r, sc(-1, c1)):
                        if s1 and s2:
                            for s3r, s3 in split(s2r, c2):
                                for s4r, s4 in split(s3r, sc(-1, c2)):
                                    if not (s3 and s4):
                                        nb.append((s4r, e))
                        else:
                            nb.append((s2r, e))
            branches = nb
        for rg, e in branches:
            pth = self.cur_path + (("save" if e == 0 else "bump"),)
            if e == 0:
                stack.append((rg, (q, r, p), add(t, F(1)), n + 1, pth))
            else:
                # wrap if p = m-1
                top = sub(self.m, F(1))
                d = sub(top, p)
                for sr, s in split(rg, sub(d, F(1))):
                    if s:
                        stack.append((sr, (q, r, add(p, F(1))), add(t, F(1)), n + 1, pth))
                    else:
                        stack.append((sr, (q, r, F(0)), add(t, F(1)), n + 1, pth))

    def complement(self, reg, conds):
        """partition of reg minus (reg and all conds) into regions."""
        out = []
        cur = [reg]
        for cnd in conds:
            nxt = []
            for rg in cur:
                for sr, s in split(rg, cnd):
                    if s:
                        nxt.append(sr)
                    else:
                        out.append(sr)
            cur = nxt
        return out

    def solve_hit(self, b, c, jlo, target):
        """return (jstar, extra) : the pair (b(j),c(j)) equals the target at j = jstar iff extra
        holds; or None if the j-dependence is not of slope <= 1 (then the caller uses FM)."""
        sb, scc = b[4], c[4]
        b0 = b[:4] + (0,)
        c0 = c[:4] + (0,)
        if target == "Y":
            m1 = sub(self.m, F(1))
            if sb + scc == 0:
                g = sub(add(b0, c0), m1)
                return F(jlo), [g, sc(-1, g), sub(b0, F(1, 1))]
            if sb + scc == 1:
                g = sub(add(b0, c0), m1)
                js = sc(-1, g)
                bj = add(b0, sc(sb, js))
                return js, [sub(bj, F(1, 1))]
            return None
        tb, tc = target
        if sb == 1:
            js = sub(tb, b0)
            cj = add(c0, sc(scc, js))
            d = sub(cj, tc)
            return js, [d, sc(-1, d)]
        if scc == 1:
            js = sub(tc, c0)
            d = sub(b0, tb)
            return js, [d, sc(-1, d)]
        d1, d2 = sub(b0, tb), sub(c0, tc)
        return F(jlo), [d1, sc(-1, d1), d2, sc(-1, d2)]

    def macro(self, name, reg, x, v, k, t, n, stack, depth=0):
        p, q, r = x
        J = F(0, 0, 0, 0, 1)
        pj = add(p, sc(v[0], J))
        qj = add(q, sc(v[1], J))
        rj = add(r, sc(v[2], J))
        # pairs evaluated at T^3-index j, and the first j that still has to be checked
        pairs = [((qj, rj), 1), ((rj, add(pj, F(v[0]))), 0),
                 ((add(pj, F(v[0])), add(qj, F(v[1]))), 0)]
        targets = []
        for (b, c), jlo in pairs:
            targets.append((b, c, jlo, "Y"))
        for (b, c), _ in pairs:
            for cell in self.special_cells():
                targets.append((b, c, 0, cell))
        km1 = sub(k, F(1))
        regions = [reg]
        for b, c, jlo, tg in targets:
            nreg = []
            for rg in regions:
                sol = self.solve_hit(b, c, jlo, tg)
                if sol is None:
                    rngc = [sub(J, F(jlo)), sub(km1, J)]
                    if feasible(rg + rngc + self.y_conds(b, c)):
                        self.undet.append((name, "slope-2 Y hit?", sample(rg)))
                    else:
                        nreg.append(rg)
                    continue
                js, extra = sol
                hc = [sub(js, F(jlo)), sub(km1, js)] + extra
                hr = rg + hc
                if feasible(hr):
                    # truncate the run at js (js < k), then continue step by step
                    if depth > 20:
                        self.undet.append((name, "truncation depth", sample(hr)))
                    else:
                        for sr, s in split(hr, sub(js, F(1))):
                            if s:
                                self.macro(name, sr, x, v, js, t, n, stack, depth + 1)
                            else:
                                ty = tuple(not feasible(sr + [sub(F(-1, 1), cc)]) for cc in x)
                                self.single(name, sr, x, ty, t, n, stack)
                nreg.extend(self.complement(rg, hc))
            regions = nreg
        for rg in regions:
            nx = (add(p, sc(v[0], k)), add(q, sc(v[1], k)), add(r, sc(v[2], k)))
            stack.append((rg, nx, add(t, sc(3, k)), n + 1,
                          self.cur_path + (("run", "".join(map(str, v)), k),)))


def even_branches(h0):
    h, a, i = F(0, 1), F(0, 0, 1), F(0, 0, 0, 1)
    one = F(1)
    m = F(0, 2)
    base = [sub(h, F(h0)), a, sub(sub(m, one), a), sub(i, one), sub(sub(h, one), i)]

    def eq(f):
        return [f, sc(-1, f)]
    br = []
    br.append(("1a a=0,i=1", eq(a) + eq(sub(i, one)), (sub(m, F(2)), F(1), sub(sc(18, h), F(6)))))
    br.append(("1b a=0,i>=2", eq(a) + [sub(i, F(2))], (sub(m, one), sub(i, one), sub(sc(9, h), sc(3, i)))))
    br.append(("2 1<=a<i", [sub(a, one), sub(sub(i, one), a)],
               (sub(sub(m, one), i), a, sub(sub(sc(6, h), F(1)), sc(3, i)))))
    br.append(("3 i<=a<=h-2", [sub(a, i), sub(sub(h, F(2)), a)],
               (sub(sub(m, F(2)), i), add(a, one), sub(sub(sc(6, h), F(4)), sc(3, a)))))
    br.append(("4 h-1<=a<=m-2-i", [sub(a, sub(h, one)), sub(sub(sub(m, F(2)), i), a)],
               (sub(i, one), sub(sub(m, F(2)), a), add(add(sc(3, h), F(1)), sc(3, i)))))
    br.append(("5 m-1-i<=a<=m-2", [sub(a, sub(sub(m, one), i)), sub(sub(m, F(2)), a)],
               (i, sub(sub(m, one), a), sub(sub(sc(9, h), F(2)), sc(3, a)))))
    br.append(("6a a=m-1,i<=h-2", eq(sub(a, sub(m, one))) + [sub(sub(h, F(2)), i)],
               (sub(m, F(2)), add(i, one), sub(sub(sc(9, h), F(3)), sc(3, i)))))
    br.append(("6b a=m-1,i=h-1", eq(sub(a, sub(m, one))) + eq(sub(i, sub(h, one))),
               (sub(m, one), sub(h, one), add(sc(6, h), F(2)))))
    return base, br


def odd_branches(h0):
    """odd m = 2h+1, i in [1,h]; regions follow t_odd / oddRcheck.conj (timecheck.py)."""
    h, a, i = F(0, 1), F(0, 0, 1), F(0, 0, 0, 1)
    one = F(1)
    m = F(1, 2)
    base = [sub(h, F(h0)), a, sub(sub(m, one), a), sub(i, one), sub(h, i)]

    def eq(f):
        return [f, sc(-1, f)]

    def ge(f, g):
        return [sub(f, g)]
    br = []
    # a = 0
    br.append(("o1a a=0,i=1", eq(a) + eq(sub(i, one)), (F(0), F(1), add(sc(6, h), F(5)))))
    br.append(("o1b a=0,i=2", eq(a) + eq(sub(i, F(2))), (sub(m, F(3)), F(1), sub(sc(6, h), F(4)))))
    br.append(("o1c a=0,i>=3", eq(a) + ge(i, F(3)), (sub(m, one), sub(i, one), sub(add(sc(9, h), F(6)), sc(3, i)))))
    # 1 <= a <= h-1
    lo = ge(a, one) + ge(sub(h, one), a)
    br.append(("o2a (h-1,h)", eq(sub(a, sub(h, one))) + eq(sub(i, h)), (add(h, one), sub(h, one), add(sc(6, h), F(4)))))
    # a <= i-3, excluding (h-1,h): a <= i-3 and a = h-1 forces i >= h+2 impossible
    br.append(("o2b a<=i-3", lo + ge(sub(i, F(3)), a), (sub(m, i), a, sub(add(sc(6, h), F(5)), sc(3, i)))))
    # a = i-1, excluding (h-1,h)
    for nm, extra in (("o2c a=i-1,a<=h-2", ge(sub(h, F(2)), a)),):
        br.append((nm, lo + eq(sub(a, sub(i, one))) + extra, (sub(m, i), a, sub(add(sc(6, h), F(5)), sc(3, i)))))
    br.append(("o2d a=i-2", lo + eq(sub(a, sub(i, F(2)))),
               (sub(sub(m, one), i), add(a, one), sub(sub(sc(6, h), F(4)), sc(3, a)))))
    br.append(("o2e a>=i", lo + ge(a, i),
               (sub(sub(m, one), i), add(a, one), sub(sub(sc(6, h), F(1)), sc(3, a)))))
    # h <= a <= m-1
    hi = ge(a, h)
    br.append(("o3a (h,h)", eq(sub(a, h)) + eq(sub(i, h)), (h, h, add(sc(3, h), F(2)))))
    br.append(("o3b (m-1,1)", eq(sub(a, sub(m, one))) + eq(sub(i, one)), (sub(m, one), F(1), sc(9, h))))
    br.append(("o3c (m-1,h)", eq(sub(a, sub(m, one))) + eq(sub(i, h)), (sub(m, one), h, add(sc(6, h), F(5)))))
    br.append(("o3d i=h,h+2<=a<=m-2", eq(sub(i, h)) + ge(a, add(h, F(2))) + ge(sub(m, F(2)), a),
               (h, sub(sub(m, one), a), sub(add(sc(9, h), F(4)), sc(3, a)))))
    # remaining with h <= a: exclude i = h and a >= h+2 (a <= m-2) -> handled above; and the 3 points
    # a <= m-2-i  (then i <= h-1 automatically when a >= h ... a <= m-2-i = 2h-1-i -> i <= h-1)
    br.append(("o3e a<=m-2-i", hi + ge(sub(sub(m, F(2)), i), a), (sub(i, one), sub(sub(m, one), a), add(add(sc(3, h), F(1)), sc(3, i)))))
    # a = m-i, excluding (m-1,1) (i=1), (h+1,h) has a = m-h = h+1 with i=h: is it in o3d? a>=h+2 no -> here
    br.append(("o3f a=m-i,i>=2", hi + eq(sub(a, sub(m, i))) + ge(i, F(2)),
               (sub(i, one), sub(sub(m, one), a), sub(add(sc(9, h), F(1)), sc(3, a)))))
    # otherwise: a >= m-1-i, a != m-i, not the special points / o3d
    # split: a = m-1-i  or  a >= m-i+1 ; exclude i = h with a >= h+2 (o3d), (h,h), (m-1,1), (m-1,h)
    br.append(("o3g a=m-1-i,i<=h-1", hi + eq(sub(a, sub(sub(m, one), i))) + ge(sub(h, one), i),
               (i, sub(m, a), sub(add(sc(9, h), F(4)), sc(3, a)))))
    br.append(("o3h a>=m-i+1,i<=h-1,a<=m-2", hi + ge(a, add(sub(m, i), one)) + ge(sub(h, one), i) + ge(sub(m, F(2)), a),
               (i, sub(m, a), sub(add(sc(9, h), F(4)), sc(3, a)))))
    br.append(("o3i a=m-1,2<=i<=h-1", eq(sub(a, sub(m, one))) + ge(i, F(2)) + ge(sub(h, one), i),
               (i, sub(m, a), sub(add(sc(9, h), F(4)), sc(3, a)))))
    return base, br


def main():
    par = 0 if sys.argv[1] == "even" else 1
    h0 = int(sys.argv[2]) if len(sys.argv) > 2 else (7 if par == 0 else 6)
    base, br = even_branches(h0) if par == 0 else odd_branches(h0)
    if len(sys.argv) > 3 and sys.argv[3] == "coverage":
        # (1) symbolic: the branch regions partition the base region
        sim = Sim(par)
        remaining = [base]
        for name, cons, _ in br:
            nxt = []
            for rg in remaining:
                nxt.extend(sim.complement(rg, cons))
            remaining = nxt
        print("uncovered regions: %d" % len(remaining), [sample(r) for r in remaining[:5]])
        over = [(x[0], y[0]) for k, x in enumerate(br) for y in br[k + 1:] if feasible(base + x[1] + y[1])]
        print("overlapping branch pairs: %s" % (over or "none"))
        # (2) concrete: the branch formulas agree with timecheck.py / evenR.py / oddRcheck.py
        sys.path.insert(0, __file__.rsplit("symbolic.py", 1)[0])
        from timecheck import t_even, t_odd, conj_even, conj_odd
        tf, cf = (t_even, conj_even) if par == 0 else (t_odd, conj_odd)
        bad = 0
        for hh in range(h0, 61):
            mm = 2 * hh + par
            for aa in range(mm):
                for ii in range(1, hh + par):
                    pt = (1, hh, aa, ii, 0)
                    ev = lambda f: sum(u * w for u, w in zip(f, pt))
                    hit = [e for _, cons, e in br if all(ev(f) >= 0 for f in base + cons)]
                    if len(hit) != 1:
                        bad += 1
                        continue
                    ea, ei, et = (ev(f) for f in hit[0])
                    if (ea, ei) != cf(mm, aa, ii) or et != tf(mm, aa, ii):
                        bad += 1
        print("concrete agreement with timecheck formulas, h = %d..60: %s" % (h0, "OK" if bad == 0 else "%d mismatches" % bad))
        return
    if len(sys.argv) > 3 and sys.argv[3] == "selftest":
        # perturb every conjectured formula; each branch must then FAIL (no OK leaf)
        for comp in range(3):
            bad = 0
            for name, cons, expect in br:
                e = list(expect)
                e[comp] = add(e[comp], F(1))
                s = Sim(par)
                i_, a_ = F(0, 0, 0, 1), F(0, 0, 1)
                st = (a_, add(F(0, 1), i_), sub(sub(sub(s.m, F(1)), F(0, 1)), i_))
                reg = base + cons
                if not feasible(reg):
                    continue
                s.run(name, reg, st, tuple(e))
                if s.ok > 0 or not s.fail:
                    bad += 1
                    print("selftest: perturbed component %d of %s NOT caught" % (comp, name))
            print("selftest component %d: %s" % (comp, "all perturbations caught" if bad == 0 else "PROBLEM"))
        return
    sim = Sim(par)
    h = F(0, 1)
    for name, cons, expect in br:
        reg = base + cons
        if not feasible(reg):
            print("branch %s: empty" % name)
            continue
        i = F(0, 0, 0, 1)
        a = F(0, 0, 1)
        start = (a, add(h, i), sub(sub(sub(sim.m, F(1)), h), i))
        before = (sim.ok, len(sim.fail), len(sim.undet))
        sim.run(name, reg, start, expect)
        print("branch %-28s leaves OK %d, failures %d, undetermined %d" %
              (name, sim.ok - before[0], len(sim.fail) - before[1], len(sim.undet) - before[2]))
    if len(sys.argv) > 3 and sys.argv[3] == "trace":
        def fmt(f):
            s = ""
            for coef, nm in zip(f[1:4], "hai"):
                if coef:
                    s += ("%+d" % coef if abs(coef) != 1 else ("+" if coef > 0 else "-")) + nm
            if f[0] or not s:
                s += "%+d" % f[0]
            return s.lstrip("+")
        for name, reg, path in sim.traces:
            extra = [fmt(f) + ">=0" for f in reg[len(base):]]
            print("[%s] region %s" % (name, ", ".join(extra)))
            print("    " + "  ".join(("%s x(%s)" % (p[1], fmt(p[2])) if isinstance(p, tuple) else p)
                                     for p in path))
    for f in sim.fail[:20]:
        print("FAIL", f)
    for u in sim.undet[:20]:
        print("UNDET", u)
    print("max symbolic steps per path: %d" % sim.maxsteps)
    print("RESULT (%s, h >= %d): %s" % (sys.argv[1], h0,
          "all branches verified" if not sim.fail and not sim.undet else "NOT verified"))


if __name__ == "__main__":
    main()
