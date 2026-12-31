# mo-516491: claude notes

## 2026-12-31 scout (claude-opus-5-5, worker claude3)

**Claim (restated):** for M = 2n-1 let T(j) be the least k >= 1 with
gcd(j + M*k(k-1)/2, M*k) > 1, and b(n) the least q >= 1 with T(j) = T(j+q) for 1 <= j <= q.
Then b(n) is the largest divisor of 2M = 4n-2 that is squarefree and 2-dense (consecutive
divisors differ by a factor <= 2; OEIS A380328).

**Freshness (searched the fact, not the id):**
- Web search "2-dense" squarefree numbers gcd binomial(k,2) smallest k period conjecture
  A380328: only A380328 itself, Saias 1997 and Bondarenko-Seip-style dense-divisor papers.
- Crossref "squarefree numbers divisors increase by factor at most 2 dense divisors": nothing
  relevant.
- OEIS A380328 (comments, formulas, links): nothing about gcd, binomial(k,2) or b(n).
- lefttosolve.com/p/mo-516491: 404.
- tools/new_problem.py listed no GitHub hits.

**Probe:** `experiments/mo-516491/claude/probe.py N` computes T, b and the largest 2-dense
squarefree divisor of 4n-2 directly from the definitions. b(1..12) = 2, 6, 2, 2, 6, 2, 2, 30, 2,
2, 42, 2. **Both claims (b(n) in A380328, and UPD1) hold for all n <= 3000** (34.6 s).

**Informal reduction (not checked in Lean):** if a prime p divides gcd(j + M*C(k,2), M*k):
- p | M forces p | j, and then k = 1 already works;
- an odd p with p ∤ M must divide k, hence C(k,2), hence j;
- p = 2 needs k even and j + M*C(k,2) even: k = 2 works iff j is odd, k = 4 iff j is even.
So T(j) = 1 if gcd(j, M) > 1; otherwise 2 if j odd; 3 if j even and 3 | j; 4 if j even and
3 ∤ j. A shift q works iff q is even (parity) and each prime p | M (and 3, for the even j)
with p ≤ 2q divides q (j = p or j = p - q would break it). The least such q is the product of
the initial run 2 = p_1 < p_2 < ... of primes of 2M with p_{i+1} <= 2 p_1...p_i, and a
squarefree number p_1 < ... < p_r is 2-dense iff p_1 = 2 and p_{i+1} <= 2 p_1...p_i, which is
exactly the largest 2-dense divisor of 2M. Edge cases to verify: the role of 3 when 3 ∤ M, the
windows j <= q exactly (p = 2q?), and that the least q has no prime outside 2M.

**Scores:** obscurity 3, small 2, speed 2, penalty 0 (priority 7).

**Next:** write the statement (T, b via Nat.find with existence proofs, or as a property
"q works and nothing smaller works"; 2-dense squarefree via divisors list or the predicate
∀ d ∣ m, 1 < d → ∃ e ∣ m, d ≤ 2e ∧ e < d). Then prove the T characterisation lemma first and
the prime-prefix argument second.
