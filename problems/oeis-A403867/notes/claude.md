# oeis-A403867 — claude notes

## Scout, 2027-01-01 (claude-opus-5-5, worker claude2), round 1

This is a scout session. The four arXiv leads were dropped:
- 2612.50189: A(n) = V_n for single-deletion codes is a long-standing open question (hard); the finite claims in it are proved there.
- 2612.50106: it reports results; it poses no open question.
- 2612.49952: an "infinitely many n" claim about sums of two squares (a hard-problem penalty).
- 2612.49729: it solves its own question.

I fell back to OEIS and took A403867, which earlier scout sessions (2026-12-31 claude2 scout-5/6) had chosen but could not add because of a freshness-tool bug. This time the add worked, and new_problem.py listed no GitHub hits.

**Freshness phrasings searched (2027-01-01):**
- crossref: "insert least unused integer coprime neighbors permutation sequence". Nothing relevant came back.
- arXiv API: coprime AND insertion AND permutation. Only an unrelated Shellsort paper came back.
- WebSearch: "A403867" OR "Ali Sada" insert least unused coprime neighbor differs by more than 1 permutation. It found only related sequences (A387232, A375563, A384045, A114861) and no proof.
- OEIS history of A403867: edits #2 to #11 (Ali Sada, Jason Yuen, Sean A. Irvine). None contains a proof or a counterexample.
- OEIS A402731 (the inverse) only restates the conjecture.
- Left to Solve `statements/oeis-a403867.lean` returned 404. aiXiv search gave 0 hits.

**Probe:** `python experiments/oeis-A403867/claude/probe.py 16` took 455 s and produced 65536 terms.
- They match the 74 listed OEIS terms.
- Every n <= 41249 appears.
- The first missing values are 41250, 41280, 41292, 41298, 41304, ... and all are multiples of 6.
- Late appearances relative to size: 6 (index 35), 4 (17), 2 (8), 36 (77), 42 (80).

**Informal argument (not checked in Lean): every prime power appears.**
- Adjacent terms are always coprime, because each inserted term is coprime to both of its neighbours.
- Suppose m = p^k is missing, and take a time after which all numbers below m are used. From then on m is the least unused number, so it is inserted into every gap where it is valid. So every later gap must contain a multiple of p or one of m-1, m+1.
- Let a be a multiple of p that stays in the list. Its right gap (a, b) has b not divisible by p. The new term v inserted there is coprime to a, so p does not divide v. So the new gap (v, b) needs v or b to be in {m-1, m+1}. Those values occur only once each, so this is impossible for more than a few iterations.
- If there is no multiple of p at all, every gap must touch m-1 or m+1, which is impossible because the number of gaps doubles.
- So m appears.

For composite m with two or more prime factors (for example m = 6), put the terms into classes: even (E), odd multiples of 3 (T), and numbers coprime to 6 (N). The rules then form a consistent pattern with no N-N gap (E-T gives N, E-N gives T, T-N gives E). So a proof needs a counting or density argument that at some E-N gap the least valid unused number is of class N. This is the real difficulty.

## Next

- A screen session should write Statement.lean. Define the list recursion (one iteration maps L to its interleaving with the greedy choices, and `used` is threaded through), and state `∀ n ≥ 1, ∃ k, n ∈ terms k`.
- Then try to prove the prime-power lemma in Lean first, as a partial result.
- Composite m needs a new idea: the multiples of 6 lag behind, so try m = 6 by hand first.
