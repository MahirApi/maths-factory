"""A necessary test for A401119 in degree 2m, using only GF(2^m).

Check both x^q=x and x^q=x+1, where q=2^m. The output lists are
upper bounds until the remaining pairs have been checked.
"""

from math import gcd
from time import perf_counter

from count import field, leaders, orbit, prediction


def circle(exp, log):
    """Return log(z^i + z^-i) for 0<i<q+1, with z of order q+1.

    Try each possible value a=z+z^-1. The recurrence R[i+1]=a R[i]+R[i-1]
    gives R[i]=z^i+z^-i for a root of X^2+aX+1 in the quadratic extension.
    R[i]=0 iff z^i=1, as the field has characteristic two.
    """
    size = len(exp)
    for k, a in enumerate(exp):
        r = [0, a]
        while r[-1] and len(r) <= size + 2:
            r.append(exp[(k + log[r[-1]]) % size] ^ r[-2])
        if len(r) == size + 3 and not r[-1]:
            return [None] + [log[x] for x in r[1:-1]]
    raise AssertionError(size)


def cycles(size, unsigned=False):
    """Cycles of multiplication by two, optionally identifying i and -i."""
    seen = set()
    for i in (range(1, size // 2 + 1) if unsigned else range(size)):
        if i in seen:
            continue
        c = []
        j = i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = 2 * j % size
            if unsigned:
                j = min(j, size - j)
        yield c


def base_counts(e, exp, log):
    """Count subfield pairs at each log of the squared output."""
    size = len(exp)
    counts = [0] * size
    counts[0] = 1  # {0, 1}
    for x in range(2, size, 2):
        b = exp[log[x] * e % size] ^ exp[log[x + 1] * e % size]
        h = 2 * log[b] % size
        counts[h] += 1
        if counts[h] > 2:
            return None
    return counts


def survivors(m):
    q = 1 << m
    exp, log = field(m)
    r = circle(exp, log)
    assert len(r) == q + 1
    # For each input pair {x,x+1} of trace one write x=1/(1+z^i).
    # Its squared output has log r[if] - e*r[i] modulo q-1, where
    # e=d mod (q-1) and f=d mod (q+1). See the accompanying notes.
    inputs = sorted(((c[0], len(c)) for c in cycles(q + 1, True)), key=lambda p: p[1])
    outputs = list(cycles(q - 1))
    group = [0] * (q - 1)
    for j, c in enumerate(outputs):
        for h in c:
            group[h] = j

    # d is a unit, hence e has doubling period m. After choosing its
    # leader, the last two choices differ by multiplication by q, i.e.
    # by replacing f with -f. Keep exactly one of them.
    fs = [f for f in range(1, q // 2 + 1) if gcd(f, q + 1) == 1]
    checked = 0
    keep = []
    for e in leaders(m):
        base = base_counts(e, exp, log)
        if base is None:
            continue
        checked += len(fs)
        capacity = [(2 - base[c[0]]) * len(c) for c in outputs]
        shifts = [(i, length, e * r[i] % (q - 1)) for i, length in inputs]
        for f in fs:
            left = capacity.copy()
            for i, length, shift in shifts:
                # Negative indices implement reduction modulo q-1 here.
                j = group[r[i * f % (q + 1)] - shift]
                left[j] -= length
                if left[j] < 0:
                    break
            else:
                d = e + (q - 1) * ((f - e) * (q // 2) % (q + 1))
                assert d % (q - 1) == e and d % (q + 1) == f
                keep.append(min(orbit(d, 2 * m)))
    assert len(keep) == len(set(keep))
    return checked, sorted(keep)


def direct_trace(m):
    """Cross-check the entire sieve independently in the full field."""
    exp, log = field(2 * m)
    size = len(exp)
    pairs = [(log[x], log[x + 1]) for x in range(2, size, 2)
             if x ^ exp[(log[x] << m) % size] in (0, 1)]
    assert len(pairs) == (1 << m) - 1
    keep = []
    for d in leaders(2 * m):
        count = {1: 1}
        for i, j in pairs:
            b = exp[d * i % size] ^ exp[d * j % size]
            count[b] = count.get(b, 0) + 1
            if count[b] > 2:
                break
        else:
            keep.append(d)
    return keep


if __name__ == "__main__":
    start = perf_counter()
    for m in range(2, 13):
        n = 2 * m
        checked, keep = survivors(m)
        if n <= 16:
            assert direct_trace(m) == keep
        print(n, "checked", checked, "upper", len(keep), "predicted",
              prediction(n) if n >= 12 else "-", "first", keep[:25],
              f"{perf_counter() - start:.2f}s elapsed", flush=True)
