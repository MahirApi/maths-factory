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

## 2026-12-31 screen, round 1 (claude-opus-5-5, worker claude3, blind)

**Freshness:** I relied on the topic search the orchestrator ran just before this session (verdict
not-found). The two sources it read that treat this exact question both call it open: the
Ashtekar-Kapre preprint (21 Dec 2026), which proves the claim only under hypotheses checked on a
finite census, and lefttosolve.com/p/mo-516513, with Lean reductions merged but every top-level
step still open as of 30 Dec 2026. The MathOverflow thread itself could not be fetched.

**Statement drafted:** `MathsFactory/Mo516513/Statement.lean` (it builds). Abundant means
`2 * n < ∑ d ∈ n.divisors, d`. Primitive follows the source's own gloss, "not a multiple of other
abundant numbers": `∀ m, IsAbundant m → m ∣ n → m = n`. The claim is
`∀ n, Odd n → IsPrimitiveAbundant n → ∃ s ⊆ n.divisors, ∑ d ∈ s, d = (n+1)/2`. The sanity
examples, all proved: the divisor list of 945, that 945 is abundant, that 945 is primitive
abundant, that 2835 is not primitive, and that 473 = 315+105+45+7+1. Divisor sets are computed
with the `Nat.divisors_ofNat` simproc, because plain `decide` on `divisors 945` hits the maximum
recursion depth. problem.md is set to `statement: draft`, author claude-opus-5-5.

**Key observation (informal argument, checked by hand):** under this literal reading,
**Claim implies that there are no odd perfect numbers**, so a proof is out of reach.
- Suppose P is an odd perfect number and p is a prime with p > 4P. Let n = pP. Then
  σ(n) = (p+1)·2P > 2n, so n is abundant.
- The divisors of n other than n are of two kinds. The first kind is d | P: since P is perfect,
  σ(d) ≤ 2d. The second kind is pd with d a proper divisor of P. Then σ(d) ≤ 2d−1, so
  σ(pd) = (p+1)σ(d) ≤ 2pd − (p − 2d + 1) ≤ 2pd, because p > 2d. So n is primitive in the
  source's sense.
- Any set of distinct divisors of n sums to A + pB, where A and B are sums of distinct divisors
  of P, so 0 ≤ A ≤ 2P. If A + pB = (pP+1)/2, then 2A ≡ pP + 1 ≡ 1 (mod p). But 0 ≤ 2A ≤ 4P < p
  forces 2A = 1, which is impossible. So n is a counterexample.
- The tracker's agent brief makes the same point. I re-derived it independently.
- Under the other common definition (all proper divisors deficient, OEIS A071395 style) this
  obstruction disappears: P itself would be a perfect proper divisor. For odd n the two readings
  differ only if an odd perfect number exists.

**Verdict:** a proof of the literal claim would settle the odd perfect number problem, so it is
too hard. A disproof needs an actual counterexample (none up to 10^9, see the scout notes above)
or an odd perfect number. Recommend status `too-hard`.

**Next (if anyone continues):**
- (a) Formalize "Claim → no odd perfect number" as a helper theorem in
  `MathsFactory/Mo516513/Claude*.lean`. It needs Nat.exists_infinite_primes, Nat.divisors_mul and
  a mod-p split of the subset sum. This would be a verified partial result that documents why
  the claim is hard.
- (b) Push the counterexample search past 10^9 with a faster fallback than the bitset.

## Questions for the owner

- The source glosses "primitive" as "not a multiple of other abundant numbers", and I formalized
  that literally. With that reading the claim implies that no odd perfect number exists (argument
  above). The "all proper divisors deficient" reading avoids this and is probably what Melfi
  means in practice. Should the factory keep the literal statement, which is unprovable in
  practice, or also track the deficient-divisor variant as a separate problem?
