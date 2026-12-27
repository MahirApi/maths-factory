# OpenAI notes for OEIS A070797

## 2026-12-26 — Statement review, round 1

Compared the Lean draft with the [OEIS A070797 entry](https://oeis.org/A070797) and the problem description. Decimal digit reversal and one addition match the source rule. Both iteration counts start at zero, so the initial values are included, as in the source's example of 909. Independent iteration counts encode a meeting anywhere in the two trajectories. The initial 108 trajectory stays positive, so allowing 0 in the ambient type adds no term.

The increasing orbit of 108 supplies infinitely many terms. With the source's offset of 1, `Nat.nth IsTerm m` is term `m + 1`, and the claim compares it to the following term for every natural `m`. Congruence modulo 9 is equivalent to divisibility of the positive difference. All 51 listed values match the entry, and the draft's checked example reproduces the meeting at 4069593 after 12 steps from 126. The statement built and was locked without edits. The proof remains for a separate verification session.
