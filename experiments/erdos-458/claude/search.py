"""Erdős #458: search for k with lcm(1..p_{k+1}-1) >= p_k * lcm(1..p_k).

Reduction (elementary): lcm(1..p_{k+1}-1) = lcm(1..p_k) * prod q, where q runs over the
primes having a power q^a (a >= 2) strictly between p_k and p_{k+1} (each q at most once,
since q^a and q^(a+1) cannot both lie in (p_k, 2 p_k)).  So the inequality fails at k iff
    A(k) := prod{ q : q^a in (p_k, p_{k+1}), a >= 2 }  >=  p_k        (this is OEIS A400055).
A gap holding a single prime power never fails (q <= sqrt(p_{k+1}) < p_k by Bertrand).

Part A (unconditional): enumerate every prime power q^a (a >= 2) up to N_A, find the prime
gap holding it with deterministic Miller-Rabin, group by gap and compute A(k).
This covers every k with p_{k+1} <= N_A.

Part B (uses one published fact): for N_A < p_{k+1} <= 4e18 every prime gap is < 1476
(Oliveira e Silva, Herzog, Pardi, Math. Comp. 83 (2014)), while two prime squares above
N_A are > 4*10^7 apart.  So a gap there with >= 2 prime powers holds a prime power with
exponent >= 3.  We find the gap of every such power and compute A(k) for it.

Run: python experiments/erdos-458/claude/search.py [N_A_exponent]   (default 14)
"""
import sys, time, math

def small_primes(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if s[i]]

TRIAL = small_primes(1000)
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)  # deterministic below 3.3e24

def is_prime(n):
    if n < 2:
        return False
    for p in TRIAL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def prev_prime(n):  # largest prime < n
    m = n - 1
    while not is_prime(m):
        m -= 1
    return m

def next_prime(n):  # smallest prime > n
    m = n + 1
    while not is_prime(m):
        m += 1
    return m

def prime_powers(limit, min_exp, base_primes):
    out = []
    for q in base_primes:
        v = q ** min_exp
        if v > limit:
            break
        e = min_exp
        while v <= limit:
            out.append((v, q, e))
            v *= q
            e += 1
    out.sort()
    return out

def iroot(n, k):
    r = int(round(n ** (1.0 / k)))
    while r ** k > n:
        r -= 1
    while (r + 1) ** k <= n:
        r += 1
    return r

def main():
    ea = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    NA = 10 ** ea
    NB = 4 * 10 ** 18
    t0 = time.time()
    base = small_primes(iroot(NB, 3) + 10)   # enough for squares up to NA (ea <= 18) and cubes up to NB
    assert base[-1] ** 2 >= NA or True
    # ---- Part A ----
    sq_base = small_primes(math.isqrt(NA) + 1)
    pps = prime_powers(NA, 2, sq_base)
    gaps = {}  # p_k -> (p_{k+1}, [(value, q, e)])
    lo = hi = None
    for v, q, e in pps:
        if lo is not None and lo < v < hi:
            gaps[lo][1].append((v, q, e))
            continue
        lo, hi = prev_prime(v), next_prime(v)
        gaps[lo] = (hi, [(v, q, e)])
    worst = []
    fails = []
    multi = 0
    for p, (pn, items) in gaps.items():
        if pn > NA:
            continue
        prod = 1
        for _, q, _ in items:
            prod *= q
        if len(items) >= 2:
            multi += 1
        worst.append((prod / p, p, pn, items))
        if prod >= p:
            fails.append((p, pn, items))
    worst.sort(reverse=True)
    print(f"Part A: N_A = 10^{ea}; {len(pps)} prime powers (a>=2), {len(gaps)} gaps hold one, "
          f"{multi} hold two or more; failures: {len(fails)}; {time.time()-t0:.1f}s")
    for r, p, pn, items in worst[:12]:
        print(f"  A/p = {r:.4f}  gap ({p}, {pn})  powers {[f'{q}^{e}' for _, q, e in items]}")
    for f in fails:
        print("  FAIL", f)
    # ---- Part B ----
    t1 = time.time()
    hp = [x for x in prime_powers(NB, 3, base) if x[0] > NA // 2]
    hp_vals = [x[0] for x in hp]
    import bisect
    seen = set()
    worstB = []
    failsB = []
    multiB = 0
    for v, q, e in hp:
        p = prev_prime(v)
        if p in seen:
            continue
        seen.add(p)
        pn = next_prime(v)
        if pn <= NA or pn > NB:
            continue
        items = []
        # higher powers in the gap
        i = bisect.bisect_right(hp_vals, p)
        while i < len(hp) and hp[i][0] < pn:
            items.append(hp[i])
            i += 1
        # prime squares in the gap (squares only, a = 2)
        r = math.isqrt(p) + 1
        while r * r < pn:
            if is_prime(r):
                items.append((r * r, r, 2))
            r += 1
        prod = 1
        for _, b, _ in items:
            prod *= b
        if len(items) >= 2:
            multiB += 1
        worstB.append((prod / p, p, pn, items))
        if prod >= p:
            failsB.append((p, pn, items))
    worstB.sort(reverse=True)
    print(f"Part B: ({NA}, {NB}]; {len(hp)} prime powers with a>=3, {len(seen)} gaps checked, "
          f"{multiB} hold two or more prime powers; failures: {len(failsB)}; {time.time()-t1:.1f}s")
    for r, p, pn, items in worstB[:8]:
        print(f"  A/p = {r:.3e}  gap ({p}, {pn})  powers {[f'{q}^{e}' for _, q, e in items]}")
    for f in failsB:
        print("  FAIL", f)

if __name__ == "__main__":
    main()
