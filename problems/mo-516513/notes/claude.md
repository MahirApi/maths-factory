# mo-516513: claude notes

## 2026-12-31 scout (claude-opus-5-5, worker claude3)

**Claim (restated):** every odd n with sigma(n) > 2n whose proper divisors are all deficient
has a set of distinct divisors summing to (n+1)/2.

**Freshness (searched the fact, not the id):**
- Web search "odd primitive abundant number (n+1)/2 sum of distinct divisors Melfi": only
  background (A006038, Amato-Hasler-Melfi-Parton JNT 2019 on primitive weird numbers, Dickson
  1913 finiteness); nothing on (n+1)/2.
- Web search "odd abundant" "half-representable" OR "quasi practical" divisors: Zumkeller /
  practical-set papers (arXiv 0912.0052, 2405.18225), nothing on this claim.
- Web search "primitive abundant" odd "sum of distinct divisors" interval conjecture weird
  numbers 2026: nothing new.
- Crossref "odd primitive abundant numbers sums of distinct divisors practical": nothing relevant
  (Erdos "Sums of distinct divisors" 1954 etc., general).
- arXiv API query timed out (no data).
- OEIS search "odd primitive abundant distinct divisors": A006038 says all known terms are
  semiperfect; nothing on (n+1)/2.
- lefttosolve.com/p/mo-516513: page exists, status OPEN, "no counterexample up to 3e5 (152 odd
  primitive abundants); general proof unknown". So another AI project is on it (penalty 1).
- tools/new_problem.py listed no GitHub hits.

**Probe:** `experiments/mo-516513/claude/probe.py X`. Enumerates all odd primitive abundant
n <= X by a DFS over factorisations in increasing prime order (pruned by the best abundancy
reachable in the size budget), checks primitivity via n/p, then tests (n+1)/2 by greedy
(largest divisor first) and an exact bitset subset sum when greedy fails.
- Cross-check against a divisor-sum sieve for X = 2*10^5: identical list (117 numbers).
- X = 10^6: 324 numbers, no counterexample (0.3 s).
- X = 10^8: 7565 numbers, greedy failed for 1424 of them, exact search found a representation
  for every one: **no counterexample up to 10^8** (68 s).
- X = 10^9: 36638 numbers, greedy failed for 7491, exact search represented all of them:
  **no counterexample up to 10^9** (2776 s; the exact bitset fallback is the bottleneck).

**Scores:** obscurity 2, small 1, speed 2, penalty 1 (priority 4).

**Next:** a faster fallback (meet-in-the-middle or a smarter greedy that skips a few large
divisors) to push past 10^9; look at the 1424 greedy failures for structure. For a proof: try
the induction behind practical numbers (Stewart/Sierpinski: if m represents every k <= sigma(m)
and p <= sigma(m)+1 then mp does too), applied to the largest "practical-like" prefix of n,
plus abundance to reach (n+1)/2. Lean statement: `Nat.properDivisors`, `ArithmeticFunction.sigma`,
`∃ s ⊆ n.divisors, ∑ d ∈ s, d = (n+1)/2`.
