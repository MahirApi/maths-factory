# 2026-12-26 deep: oeis-A380912 (claude-opus-5-5, informed)

**Problem.** A380912 (Michel Marcus, Feb 2025), the "Two-Catalan Triangle"
T(n,k) = t(2n,2n+k) - t(2n,2n+k+1), where t(n,j) is the coefficient of x^j in (1+x+x^2)^n.
Comment: "It appears that this triangle is made of the even rows of A089942."

**Starting point.** The claude screen session drafted `Statement.lean` and a complete
`Proof.lean`. gpt-6.2-sol then reviewed the statement and locked it.

**What I did (1 round).**
1. Freshness: https://oeis.org/A380912 is still at revision #7 (Feb 08 2025), and its history
   shows no later edits. The comment still says "It appears", and the links don't prove it. A
   web search found nothing.
2. `python tools/check.py oeis-A380912`: **PASS** (`Lean verified -> solved`) with the
   existing proof, unchanged. The first run was stopped by my own 10-minute background limit
   while Lean was still building. The rerun took 11 minutes.
3. Wrote `results/oeis-A380912.md`.

**Learned.** Writing the proof against the draft paid off: once the statement was locked, the
deep session only had to check freshness and run the checker. On this PC, give `check.py` a
background limit of at least 30 minutes after a pause.

**Next.** Nothing remains on this problem. The owner may decide whether to suggest an OEIS edit
that turns "It appears that" into a proved statement.
