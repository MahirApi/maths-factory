"""Find concrete (machine, tape) witnesses for small n, for the `example` checks in
Statement.lean, and time the record machine on its record tapes by direct simulation.
Uses decode/machine_max from probe.py (same conventions: move +1 = R; bit i = cell i).

Usage: python experiments/oeis-A394183/claude/examples.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe import decode, machine_max, OEIS  # noqa: E402


def show(T):
    out = []
    for i, (w, mv, ns) in enumerate(T):
        st, sym = divmod(i, 2)
        out.append("%s%d->%d%s%s" % ("AB"[st], sym, w, "R" if mv == 1 else "L", "ABH"[ns]))
    return " ".join(out)


def simulate(T, n, tape, limit):
    """Direct simulation from state A, head 0. Returns halting step count or None."""
    state, pos = 0, 0
    for k in range(1, limit + 1):
        sym = (tape >> pos) & 1
        w, mv, ns = T[2 * state + sym]
        tape = (tape | (1 << pos)) if w else (tape & ~(1 << pos))
        if ns == 2:
            return k
        state, pos = ns, (pos + mv) % n
    return None


def main():
    for n in (1, 2, 3):
        for m in range(12 ** 4):
            T = decode(m)
            s, tape = machine_max(T, n)
            if s == OEIS[n - 1]:
                print("n=%d a=%d machine %d: %s tape bits %s" % (n, s, m, show(T), bin(tape)))
                break
    T = decode(19447)
    print("record machine 19447:", show(T))
    for n in range(5, 62, 2):
        k = (n + 1) // 2
        s = simulate(T, n, (1 << k) - 1, 10 ** 6)
        print("odd n=%d, %d ones: steps=%s formula=%d" % (n, k, s, (n + 1) * (n + 2) // 2))
    for n in range(14, 62, 2):
        h = n // 2
        tape = ((1 << h) - 1) | (1 << (h + 1))
        s = simulate(T, n, tape, 10 ** 6)
        print("even n=%d, tape %s: steps=%s formula=%d"
              % (n, bin(tape), s, (n * n - 3 * n + 8) // 2))


if __name__ == "__main__":
    main()
