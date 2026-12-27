# OpenAI review notes

## 2026-12-27, round 1

Compared the Lean draft and `problem.md` with the OEIS sources. [A332011](https://oeis.org/A332011) starts at index zero, so `Claim` quantifies over every natural `n` and preserves both directions of the zero-term characterization, including `n = 0`. [A331985](https://oeis.org/A331985) confirms the least-positive-`k` rule. `Nat.find` gives that least `k`, and natural division by positive `k` gives the required floor. The witness `n + 1` also works at index zero.

Membership in [A112714](https://oeis.org/A112714) uses the values of the sequence, whose listing starts at index one. The draft keeps the strict bound `k < 2 ^ m` and the oddness condition. Odd `k` is positive, so `k * 2 ^ m - 1` represents ordinary subtraction, and the strict bound rules out `m = 0`. Compared the examples in the draft with the 78 terms listed for A332011 and the A112714 entries below 64. The statement matches the sources.

The lock command built `MathsFactory.OeisA332011.Statement` and recorded the statement hash. The problem remains `promising` pending a full proof check in a separate session.
