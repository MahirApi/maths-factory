"""A391636: k with A088116(k) = k, where A088116(k) = sum over the digits of k of
(digit) * (the number obtained by deleting that digit).  Question (Gonzalo Martinez, 2026):
are there terms other than 36*10^j and 1314*10^j?  (Max Alekseyev: none below 10^25.)

Reformulation.  Write k = sum_j d_j 10^j.  Deleting digit i gives
sum_{j<i} d_j 10^j + sum_{j>i} d_j 10^(j-1), so
    A088116(k) = sum_{i<j} d_i d_j (10^(j-1) + 10^i) = sum_j d_j 10^j (P_j/10 + Q_j),
with P_j = sum of the digits below position j and Q_j = sum of the digits above it.
Hence A088116(k) = k  <=>  sum_j d_j 10^j c_j = 0,  c_j = 10 - P_j - 10*Q_j.

Digit-sum bound.  For the top nonzero digit e, Q = 0 and c = 10 - (S - e) (S = digit sum).
Every other nonzero digit has Q >= e >= 1, so c_j <= -P_j <= 0.  The sum is 0, so the top term
is >= 0: S <= 10 + e <= 19.

Automaton.  For fixed S, Q_j = S - P_j - d_j, so c_j depends only on (P_j, d_j).  Read the digits
from the bottom with a carry: from state (P, carry) the digit d is allowed iff
t = carry + d*c is divisible by 10, and leads to (P + d, t/10).  The equation holds iff the
path starting at (0, 0) ends at (S, 0) (after the last nonzero digit only zeros follow, and
they keep a nonzero carry nonzero or make t indivisible).  The carry stays bounded, so the
automaton is finite.  We build it for every S, keep the states that can reach (S, 0), and
enumerate all paths from (0, 0) to (S, 0), aborting if a cycle appears (other than the
zero self-loop at (0, 0), which is a trailing zero of k, and the one at (S, 0), which is a
leading zero).

Result (2026-12-25, < 1 s): for S <= 199 (only S <= 19 is needed) the automaton has no cycle
and accepts exactly 36 and 1314 (S = 9).  So the terms of A391636 are exactly 36*10^j and
1314*10^j.  The script also checks the reformulation against the definition for k < 2*10^5.
Usage: python experiments/oeis-A391636/claude/automaton.py
"""
import sys
from collections import defaultdict

sys.setrecursionlimit(10000)


def a088116(k: int) -> int:  # the definition, digit by digit
    s = str(k)
    return sum(int(s[i]) * int(s[:i] + s[i + 1:] or "0") for i in range(len(s)))


def via_pairs(k: int) -> int:
    d = list(map(int, str(k)))[::-1]
    return sum(d[i] * d[j] * (10 ** (j - 1) + 10 ** i)
               for i in range(len(d)) for j in range(i + 1, len(d)))


assert all(a088116(k) == via_pairs(k) for k in range(1, 200000))
assert a088116(1234) == 1366 and a088116(36) == 36 and a088116(1314) == 1314

found = []
for S in range(1, 200):
    bound = 10 * (S + 2)
    edges = defaultdict(list)
    states, frontier = {(0, 0)}, [(0, 0)]
    while frontier:
        P, c = frontier.pop()
        for d in range(10):
            if P + d > S:
                break
            if (P, c, d) == (0, 0, 0):
                continue
            t = c + d * (10 - P - 10 * (S - P - d))
            if t % 10:
                continue
            nxt = (P + d, t // 10)
            assert abs(nxt[1]) <= bound
            edges[(P, c)].append((d, nxt))
            if nxt not in states:
                states.add(nxt)
                frontier.append(nxt)
    goal = (S, 0)
    if goal not in states:
        continue
    rev = defaultdict(list)
    for u, lst in edges.items():
        for d, v in lst:
            if not (u == goal and d == 0):
                rev[v].append(u)
    good, stack = {goal}, [goal]
    while stack:
        v = stack.pop()
        for u in rev[v]:
            if u not in good:
                good.add(u)
                stack.append(u)

    def paths(u, digits, onpath):
        if u == goal and digits:
            found.append(int("".join(map(str, digits[::-1]))))
        for d, v in edges[u]:
            if (u == goal and d == 0) or v not in good:
                continue
            if v in onpath:
                raise SystemExit(f"cycle for S = {S}: infinitely many essentially new solutions")
            paths(v, digits + [d], onpath | {v})

    paths((0, 0), [], {(0, 0)})

assert all(a088116(k) == k for k in found)
print("solutions without trailing zeros:", sorted(found))
