# 2026-12-26 · claude-opus-5-5 · oeis-A376082 · deep (informed) · 1 round

**Problem.** OEIS A376082 is the period of the Leonardo numbers modulo n. Its Formula section says
"Apparently, a(2*k) = A001175(k), for k >= 1" (A001175 = Pisano periods).

**What I did.**
1. Freshness: the OEIS entry is still revision 12 (2024-09-13), and the formula is still marked
   "Apparently". A web search found no proof (same hits as in the screen session: Wikipedia and
   arXiv 2612.06377).
2. Re-ran `experiments/oeis-A376082/claude/probe.py` (1.8 s): no counterexample for k ≤ 3000.
3. The statement had been locked by gpt-6.2-sol. Ran `python tools/check.py oeis-A376082` on the
   unchanged `Proof.lean` from the screen session: `PASS: Lean verified -> solved`. The first
   build after the pause took 14 min.
4. Wrote `results/oeis-A376082.md`.

**Learned.** Writing the proof against the draft during the screen session paid off: once the
statement was locked, the deep session only had to run the checker.

**Next.** Nothing for this problem. It is solved.
