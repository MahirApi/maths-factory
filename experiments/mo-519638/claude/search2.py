"""Search 2 for MathOverflow 519638: cover {s..N} by disjoint triples {c, a, b} with
1/c = 1/a + 1/b (elements may exceed N, all distinct, all >= s).

Depth-first search over the smallest uncovered c (it must be the sum, a = c + d,
b = c + c^2/d, d | c^2, d < c), with one-step forward checking: after placing a
triple, every uncovered y <= N that shared a triple with one of the three newly used
numbers must still lie in at least one triple of uncovered numbers >= s.

Usage: python experiments/mo-519638/claude/search2.py [N] [start] [order]
  order: 'small' (d small first = big partner b), 'big' (d large first).
Deterministic; standard library only.
"""
import sys
import time


def make_spf(M):
    spf = list(range(M + 1))
    i = 2
    while i * i <= M:
        if spf[i] == i:
            for j in range(i * i, M + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    return spf


class Searcher:
    def __init__(self, N, s):
        self.N, self.s = N, s
        self.M = 2 * N + 10
        self.spf = make_spf(self.M)

    def fac(self, x):
        f = {}
        if x <= self.M:
            while x > 1:
                p = self.spf[x]
                f[p] = f.get(p, 0) + 1
                x //= p
            return f
        p = 2
        while p * p <= x:
            while x % p == 0:
                f[p] = f.get(p, 0) + 1
                x //= p
            p += 1 if p == 2 else 2
        if x > 1:
            f[x] = f.get(x, 0) + 1
        return f

    @staticmethod
    def divs_sq_below(x, f):
        ds = [1]
        for p, e in f.items():
            ds = [d * p ** k for d in ds for k in range(2 * e + 1)]
        return [d for d in ds if d < x]

    def triples_through(self, x, f=None):
        """all pairs (u, v) such that {x, u, v} is a solution with distinct elements."""
        if f is None:
            f = self.fac(x)
        out = []
        for d in self.divs_sq_below(x, f):
            # x as c
            out.append((x + d, x + x * x // d))
            # x as a or b: c = x - d, other = c*x/d
            c = x - d
            o = c * x // d
            if o != x and c >= 1:
                out.append((c, o))
        return out

    def has_option(self, y, used):
        s = self.s
        for u, v in self.triples_through(y):
            if u >= s and v >= s and u not in used and v not in used:
                return True
        return False

    def run(self, order="small", node_limit=10**7, report=None):
        N, s = self.N, self.s
        used = set()
        stack = []
        n = s
        nodes = 0
        deepest = s
        t0 = time.time()
        while True:
            while n <= N and n in used:
                n += 1
            if n > N:
                return "covered", nodes, N, stack
            if n > deepest:
                deepest = n
                if report and deepest % report == 0:
                    print(f"  reached {deepest} nodes={nodes} t={time.time()-t0:.0f}s")
                    sys.stdout.flush()
            fn = self.fac(n)
            ds = self.divs_sq_below(n, fn)
            ds.sort(reverse=(order == "big"))
            opts = []
            for d in ds:
                a = n + d
                b = n + n * n // d
                if a in used or b in used:
                    continue
                used.add(n); used.add(a); used.add(b)
                ok = True
                for x in (n, a, b):
                    for u, v in self.triples_through(x):
                        for y in (u, v):
                            if s <= y <= N and y not in used and not self.has_option(y, used):
                                ok = False
                                break
                        if not ok:
                            break
                    if not ok:
                        break
                used.discard(n); used.discard(a); used.discard(b)
                if ok:
                    opts.append((a, b))
            stack.append([n, opts, 0])
            while True:
                if not stack:
                    return "impossible", nodes, deepest, stack
                top = stack[-1]
                if top[2] > 0:
                    a, b = top[1][top[2] - 1]
                    used.discard(top[0]); used.discard(a); used.discard(b)
                if top[2] < len(top[1]):
                    a, b = top[1][top[2]]
                    top[2] += 1
                    used.add(top[0]); used.add(a); used.add(b)
                    nodes += 1
                    if nodes > node_limit:
                        return "limit", nodes, deepest, stack
                    n = top[0] + 1
                    break
                stack.pop()


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    s = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    order = sys.argv[3] if len(sys.argv) > 3 else "small"
    t = time.time()
    S = Searcher(N, s)
    st, nodes, deep, stack = S.run(order, report=max(1, N // 10))
    print(f"start={s} N={N} order={order}: {st} nodes={nodes} deepest={deep}")
    if st == "covered":
        trip = [(e[0],) + e[1][e[2] - 1] for e in stack]
        # verify
        seen = set()
        for c, a, b in trip:
            assert a * b == c * (a + b) and len({a, b, c}) == 3
            for x in (a, b, c):
                assert x >= s and x not in seen
                seen.add(x)
        assert all(x in seen for x in range(s, N + 1))
        ds = {}
        for c, a, b in trip:
            ds[a - c] = ds.get(a - c, 0) + 1
        print("verified; triples:", len(trip), "first 12:", trip[:12])
        print("d usage (top):", sorted(ds.items(), key=lambda x: -x[1])[:10])
    print(f"runtime {time.time() - t:.1f}s")
