"""Size of the bottom-up digit search planned for the Lean proof (A391636).

State (P, x): P = digit sum read so far, x = carry. Reading digit d (P + d <= S):
t = x + d*c, c = 10 - P - 10*(S - P - d); needs 10 | t; new state (P + d, t // 10).
Accept at (S, 0) (stop there). At P = S with x != 0: dead. First digit must be nonzero.
The search is a plain tree search with fuel; reports nodes visited, max depth, whether an
interior state (P, 0) with 0 < P < S is ever reached (that would make zeros loop), and the
accepted words. Usage: python experiments/oeis-A391636/claude/search_size.py
"""
import sys
sys.setrecursionlimit(100000)

def run(S):
    stats = {"nodes": 0, "maxdepth": 0, "interior0": 0, "maxabs": 0}
    words = []
    def go(P, x, depth, word):
        stats["nodes"] += 1
        stats["maxdepth"] = max(stats["maxdepth"], depth)
        stats["maxabs"] = max(stats["maxabs"], abs(x))
        if P == S:
            if x == 0:
                words.append(word)
            return
        if x == 0 and P > 0:
            stats["interior0"] += 1
            return  # would loop on zeros
        lo = 1 if (P == 0 and x == 0) else 0
        for d in range(lo, min(9, S - P) + 1):
            t = x + d * (10 - P - 10 * (S - P - d))
            if t % 10 == 0:
                go(P + d, t // 10, depth + 1, word + [d])
    go(0, 0, 0, [])
    return stats, words

tot = 0
for S in range(1, 20):
    st, w = run(S)
    tot += st["nodes"]
    print(S, st, w)
print("total nodes", tot)
