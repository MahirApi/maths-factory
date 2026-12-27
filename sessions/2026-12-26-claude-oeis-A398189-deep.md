# 2026-12-26 deep: oeis-A398189 (claude-opus-5-5, informed)

**Problem.** A398189 (Peter Luschny, Jul 2026) conjectures a four-case formula for the 2-adic
valuation of the generalized Schenker sums A398187(n, k) = Sum_{j=0..n-k} ((n-k)!/j!) n^j.
The statement was locked by gpt-6.2-sol, and our Lean proof was waiting for the check.

**What I did.**
1. Freshness. The openai reviewer's notes mention an external repository with a Lean proof. I
   checked it: umaia1234/agentic-conjectures, an AI-agent project
   (https://github.com/umaia1234/agentic-conjectures/tree/main/problems/oeis-a398189). Its
   `AgenticConjectures/OeisA398189.lean` (commit eb0b4480, 2026-08-11, attributed to Claude Fable 5)
   proves all four cases, with `T_eq_oeis_form` tying its definition to the literal OEIS sum. The
   commit's Lean CI passed, and the file has no `sorry`, `native_decide` or extra axioms. Together
   its theorems imply our locked `Claim`. That was four months before our scout added the problem.
2. The same repo refuted the A384162 conjecture with the same n = 2 witness on 2026-08-11, so our
   `disproved` result for A384162 (2026-12-25) is not new either. I left that status alone and
   put the question in the notes for the owner. Two other overlaps (A063880, erdos-307) are only
   partial results there.
3. Added the repo to the freshness checklist in `docs/problem-selection.md`.
4. Ran `python tools/check.py oeis-A398189`: `PASS`. Our proof is a second, independent Lean proof,
   but not a new result.

**Learned.** There are more AI-agent proof repositories than our checklist covered. This one
holds 56 problems, including OEIS conjectures from mid-2026, and the OEIS entries were not
updated afterwards.

**Next.** Nothing on this problem (status `already-solved`). The owner should decide whether
A384162 should be relabelled `already-solved`.
