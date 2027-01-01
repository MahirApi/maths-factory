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

## Screen, 2027-01-01 (claude-opus-5-5, worker claude2), round 1: Statement.lean drafted

**Freshness:** the briefing's paper search gave not-found, and the orchestrator's GitHub code search found no hits. I re-read https://oeis.org/A403867 on 2027-01-01. The name, the example (1,5,3,7, then 1,8,5,11,3,10,7,2) and the comment "Conjecture: The sequence is a permutation of the positive integers." are unchanged, and there is no proof or counterexample.

**Statement.lean** (`MathsFactory/OeisA403867/Statement.lean`, builds; `statement: draft`, author claude-opus-5-5):
- `Valid used nbrs v`: `0 < v`, `v ∉ used`, and for each neighbour `a`, `Nat.Coprime v a` and `1 < |(v:ℤ) - a|`.
- `least used nbrs`: classical `Nat.find` of the least valid `v`, or `0` if none exists. `exists_valid` proves that a valid `v` always exists for positive neighbours, so the `0` branch never happens.
- `pass used L`: goes left to right. It inserts `least used [x,y]` between adjacent `x, y` and appends `least used [x]` after the last term. Each new value is appended to `used` at once, so later insertions in the same pass see it as used. This matches the entry's data.
- `state 0 = ([1],[1])` and `state (k+1) = pass (state k).2 (state k).1`, so `(state k).2` is the first 2^k terms of A403867 in order.
- Sanity theorems: `state_one`, `state_two` and `state_three` are proved. They give lists 1,3 / 1,5,3,7 / 1,8,5,11,3,10,7,2 and terms 1,3,5,7,8,11,10,2, as in the entry's example.
- `Claim := ∀ n, 0 < n → ∃ k, n ∈ (state k).2`. The terms are distinct by construction, because each one is unused when it is chosen.
- The build took about 28 minutes, mostly a cold worktree cache.

**Math thoughts this round (informal, not checked):**
- The head of the list always looks like `1, y_t, y_{t-1}, …`. Its left gap is (1, y_t), and it is filled first in each pass, before anything else in that pass is used. So the head satisfies y_{t+1} = the least unused v ≥ 3 with gcd(v, y_t) = 1 and |v − y_t| > 1. The tail x_t satisfies the same recursion, filled last in each pass.
- Let m be the least number that never appears. Every element b coprime to m (for example 1) forces each of its later neighbours to share a prime with m. So the head chain y_t (t ≥ T) consists of numbers sharing a prime with m, and consecutive ones are coprime.
- This is exactly the E/T alternation for m = 6. A proof for composite m probably needs an EKG-style argument about the head chain alone. Bound y_t from above by the least unused numbers, and show that the chain eventually hits a value coprime to m. For example, it would be enough to show that y_{t+1} is eventually the least unused even or odd number, so that a large prime arrives. That needs control of which numbers remain unused, and I have not done it.

## Next

- Another family reviews the draft Statement.lean.
- Round 2 probe: track the head chain y_t and the tail chain x_t. Find what the least unused numbers look like when they are chosen, how far y_{t+1} sits above the least unused number, and which primes of 6 they carry.
- The old plan, kept for reference: a screen session should write Statement.lean. Define the list recursion (one iteration maps L to its interleaving with the greedy choices, and `used` is threaded through), and state `∀ n ≥ 1, ∃ k, n ∈ terms k`.
- Then try to prove the prime-power lemma in Lean first, as a partial result.
- Composite m needs a new idea: the multiples of 6 lag behind, so try m = 6 by hand first.
