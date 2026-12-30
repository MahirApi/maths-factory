"""Trace the record machine A0->1RB, A1->0LA, B0->1RA, B1->1RH on an n-cell ring from
state A, head 0, to find the macro-step pattern behind (n+1)(n+2)/2.

Prints the configuration every time the machine is in state A and reads 0 (the start of a
right-moving phase), with the step count. Tape shown as a string, head marked by [ ].

Usage: python experiments/oeis-A394183/claude/trace.py n tape_bits
  e.g. python experiments/oeis-A394183/claude/trace.py 9 0b11111
"""
import sys

T = {(0, 0): (1, 1, 1), (0, 1): (0, -1, 0), (1, 0): (1, 1, 0), (1, 1): (1, 1, 2)}


def show(tape, pos, n):
    return "".join(("[%d]" if i == pos else " %d ") % ((tape >> i) & 1) for i in range(n))


def main():
    n = int(sys.argv[1])
    tape = int(sys.argv[2], 0)
    state, pos, k = 0, 0, 0
    print("step %4d  %s  %s" % (k, "AB"[state], show(tape, pos, n)))
    while True:
        sym = (tape >> pos) & 1
        w, mv, ns = T[(state, sym)]
        tape = (tape | (1 << pos)) if w else (tape & ~(1 << pos))
        k += 1
        if ns == 2:
            print("halt after %d steps" % k)
            return
        prev = (state, sym)
        state, pos = ns, (pos + mv) % n
        if state == 0 and prev != (0, 1):
            print("step %4d  %s  %s" % (k, "AB"[state], show(tape, pos, n)))
        if k > 10 ** 5:
            print("no halt")
            return


if __name__ == "__main__":
    main()
