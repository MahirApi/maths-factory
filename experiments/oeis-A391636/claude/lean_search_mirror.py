"""Python mirror of the search in MathsFactory/OeisA391636/ClaudeSearch.lean (A391636).

search(S, n, P, x): fuel n; at P = S accept iff x = 0; at an interior state with x = 0 only
nonzero digits are tried and the result must be empty (else "fail"); otherwise digits
d = 0..9 with P + d <= S and 10 | x + d*c(P, d). rootSearch tries nonzero first digits from
(0, 0). Prints the result for S = 0..19 at fuel 10 and the least fuel that works.
Usage: python experiments/oeis-A391636/claude/lean_search_mirror.py   (< 1 s)
"""
def cc(S, P, d):
    return 10 - P - 10 * (S - P - d)

def search(S, n, P, x):
    if n == 0:
        return None
    if P == S:
        return [[]] if x == 0 else []
    r = children(S, n - 1, P, x)
    if x == 0:
        return [] if r == [] else None
    return r

def children(S, n, P, x):
    out = []
    for d in range(10):
        if P + d <= S and (x != 0 or d != 0) and (x + d * cc(S, P, d)) % 10 == 0:
            t = x + d * cc(S, P, d)
            # Lean's Int `/` is Euclidean division; t is divisible by 10 here, so exact.
            w = search(S, n, P + d, t // 10)
            if w is None:
                return None
            out += [[d] + v for v in w]
    return out

for fuel in range(1, 12):
    res = [children(S, fuel, 0, 0) for S in range(20)]
    if all(r is not None for r in res):
        print("least fuel that works:", fuel)
        break
for S in range(20):
    print(S, children(S, 10, 0, 0))
