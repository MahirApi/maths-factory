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

## 2026-12-31 screen round 1 (claude-opus-5-5, worker claude2, blind)

**Freshness.** No automated search for this source. A separate paper-search call (briefing)
reported verdict not-found: the only pages stating this claim treat it as open:
github.com/kxu9423-droid/mo516491-a380328-lean4 (partial Lean work; README says "Full
resolution for arbitrary odd squarefree u with omega(u) >= 4 remains open"; I did not open or
build it) and the-omega-institute/trureturing issue #23772 (unresolved attempt). MathOverflow
itself could not be fetched. Any later result must be compared with and credit the kxu9423 repo.

**Statement drafted.** `MathsFactory/Mo516491/Statement.lean` (builds, 736 s first build).
T and b use `sInf` over `{k | 1 ≤ k ∧ 1 < gcd(...)}` and `{q | 1 ≤ q ∧ ∀ j, 1 ≤ j → j ≤ q → ...}`
(both sets nonempty for n ≥ 1, so sInf is the true minimum). A380328 membership `InA d`:
`1 ≤ d`, squarefree, and every divisor e < d has a divisor e' with e < e' ≤ 2e. Claim:
`∀ n ≥ 1, IsGreatest {d | d ∣ 4n-2 ∧ InA d} (b n)`. `decide` examples: 30 passes the divisor
test, 10 fails, and the first two gcd tests of T(1,1). problem.md set to `statement: draft`.

**Reduction (informal, not in Lean).** M = 2n-1, S = primes of M. Colours as in the scout note.
- q works ⇒ q even (j = 1: colour 2 needs 1+q odd).
- 3 ∤ M: q = 2 works and the largest 2-dense squarefree divisor D of 2M is 2. Done.
- 3 | M: colour of j ∈ U(M) is fixed by parity, so (q even) "q works" ⟺ for j ∈ [1,q],
  gcd(j,M)>1 ⟺ gcd(j+q,M)>1.
- D = 2·p_2⋯p_r, the initial run of primes of 2M with p_{i+1} ≤ 2p_1⋯p_i (this is the largest
  squarefree 2-dense divisor: any 2-dense subset of primes lies in the run, by induction on the
  first element outside it). D works: run primes divide D, all other primes of M are > 2D ≥ j+D.
- Minimality ⇐ **Lemma L**: if q (even) works for S then every p ∈ S with p ≤ 2q divides q.
  (Induction: p_1⋯p_i | q ⇒ p_{i+1} ≤ 2q ⇒ p_{i+1} | q, so D | q.)

**New reformulation of Lemma L (informal).** Adding to S odd primes dividing q keeps "q works",
so WLOG S ⊇ odd primes of q. Let w = odd part of q, U = {x : gcd(x,w)=1}, B = primes of S not
dividing q, h(x) = [x has a prime in B]. Since h(2x) = h(x) on U, the condition at level q
implies it at level q/2 (h(i) = h(2i) = h(2i+q) = h(i+q/2)), down to level w. Together these
give: **"q works" ⟺ h is w-periodic on U ∩ [1, 2q]** (2q = 2^{e+1}w ≥ 4w). So h induces H on
(Z/w)^*, H(1) = 0, H(2c) = H(c), and Lemma L says: no nonempty B with this property among primes
≤ 2q.
- Least B-prime p must be < w (else p mod w < p is B-free in p's class).
- With r = ⌈w/p⌉p - w ∈ (0,p): if gcd(r,w) = 1 then ⌈w/p⌉p ∈ U ∩ [1,2q] is hit but its class
  contains r < p (B-free): contradiction. Same with r_t = (-tw mod p), t = 2, 3 (room since
  2q ≥ 4w). **So Lemma L holds when w = 1 or w is prime** (then gcd(r,w)=1 automatically).
  The general case fails exactly where all r_t share primes with w: this is a
  Jacobsthal / least-character-non-residue problem for composite w.
- **Character family of potential counterexamples:** if some nontrivial character χ mod w has
  χ(2) = 1 and χ(p) = 1 for all primes p ≤ √(2q) not dividing w, then B = {p ≤ 2q : χ(p) ≠ 1}
  breaks Lemma L (each x ≤ 2q has at most one B-prime). Equivalently: 2 and the primes ≤ √(2q)
  coprime to w generate a proper subgroup of (Z/w)^*.

**Computation.**
- `char_family.py 30000`: for every odd w ≤ 30000, 2 and the primes ≤ ⌊2√w⌋ coprime to w generate
  all of (Z/w)^* (case e = 1, the weakest). No character-family counterexample. 888 s.
- `lemma_search.py Q`: for each even q ≤ Q, all nonempty B (odd primes ≤ 2q, coprime to q), by
  unit propagation from the never-hit powers of 2 plus exhaustive backtracking. **Lemma L holds
  for every even q ≤ 10000** (1179 s; q ≤ 4000 in 36.6 s), and propagation alone eliminated
  every candidate prime (max residual 0). A run to 20000 was killed by the 30-min limit.
- Consequence (informal + computation): if b(n) < D(n) then b(n) is an even q < D breaking
  Lemma L, so q > 10000. Hence **UPD1 holds for every n with D(n) ≤ 10002, however large n is**
  (D(n) = largest squarefree 2-dense divisor of 4n-2), extending the scout's n ≤ 3000.

**Lean (verified).** `MathsFactory/Mo516491/ClaudeBasic.lean` builds: `T_set_nonempty` and
`T_spec` (for m ≥ 1, T j m ≤ 4, T j m ≥ 1 and T j m satisfies the gcd condition).

**Assessment.** Easy parts (T formula, D works, q even, 3 ∤ M) are short. The whole difficulty is
Lemma L for composite odd part w of q, which is a least-non-residue / covering statement. The
propagation data suggest a proof by "chains from powers of 2", but I have no general argument.

**Next.** (1) Try to prove Lemma L in general from w-periodicity on [1, 2^{e+1}w] using more
B-free numbers than [1,p): e.g. classes 2^a·y and products of small B-free numbers, and the fact
that propagation starts from powers of 2. (2) In Lean, the cheap parts first: T characterisation
(T ∈ {1,2,3,4}), q even, the 3 ∤ M case (b = 2), and "D works", each as Claude*.lean lemmas.

## 2026-12-31 screen round 2 (claude-opus-5-5, worker claude2, blind)

**Goal:** decide whether Lemma L has an elementary proof. **Result: no, UPD1 contains a
least-prime-character-nonresidue problem for composite moduli** (informal argument, not in Lean).

**Proposition (informal, UPD1 ⇒ C_w).** Let w be odd, squarefree, 3 | w, with 2w 2-dense
(primes 3 = r_1 < r_2 < … of w satisfy r_{i+1} ≤ 2·2r_1⋯r_i). Suppose the primes ℓ ≤ 2√w with
ℓ ∤ w generate a PROPER subgroup G of (Z/w)^*. Put B = {primes ℓ ≤ 4w, ℓ ∤ w, [ℓ] ∉ G},
M = w·∏B, n = (M+1)/2. Then UPD1 fails at n. Proof sketch:
- B ≠ ∅ and its least element p < w: some class ∉ G has a representative < w, and one of its
  prime factors lies outside G. All B-primes are > 2√w (primes ≤ 2√w are in G).
- q = 2w works: for j ≤ 2w, w-primes divide j iff they divide j+2w. For j coprime to w with
  j ≤ 4w: if [j] ∉ G then j has a prime factor outside G, which is ≤ 4w, so in B; if [j] ∈ G and
  j had a B-prime factor b, then j/b would also have one (class ∉ G), and two B-primes multiply
  to > 4w: impossible. So "j is hit" = "[j] ∉ G", which is 2w-periodic. Colours of units match
  (q even, 3 | M so even units always have colour 4).
- D(n) > 2w: the chain 2, r_1, r_2, … reaches p (if r is the least w-prime above p, then
  p < r ≤ 4∏(w-primes < p); if none, p < w = ∏), so 2·w·p divides a squarefree 2-dense divisor
  of 2M. Hence b(n) ≤ 2w < D(n).
So UPD1 implies **C_w: for every such w, the primes ℓ ≤ 2√w, ℓ ∤ w, generate (Z/w)^***, i.e.
every nonprincipal character mod w has a prime ℓ ≤ 2√w with χ(ℓ) ≠ 0, 1. This is a
least-character-nonresidue bound for composite moduli. For prime moduli the √w+1 trick works
(that is why round 1 got w prime), but for composite w no elementary √w bound is known to me;
the literature (Norton, via Pollack arXiv 1508.05035; explicit Burgess for composite moduli,
arXiv 2010.09530) gives n_χ ≪ w^{1/(4√e)+ε}, so C_w holds for large w, but an explicit proof for
all w would need explicit constants plus a large computation. And C_w is only the coset case of
Lemma L; the general (non-coset) H is harder still. This matches the outside kxu9423-droid
project, which proves the case u = q/2 with ≤ 3 prime factors and calls ω(u) ≥ 4 open.

**Computation.** `threshold.py W`: for each special w ≤ W (odd, squarefree, 3 | w, 2w 2-dense),
l*(w) = least X such that primes ≤ X not dividing w generate (Z/w)^*. **C_w holds for all 2755
special w ≤ 200000** (76.7 s). Margin is tightest at small w: w = 15 needs 7 (ratio
l*/√w = 1.807 vs the allowed 2; ⟨2⟩ has index 2 mod 15), w = 165 needs 19 (1.479), w = 105
needs 13 (1.269); for w > 435 every ratio is < 0.70. A run to W = 2·10^6 did not finish in the
30-minute limit (no output).

**Re-scored:** small 0, speed 0 (priority 4 → 2).

**Assessment.** No elementary or Lean-scale proof in sight: the claim needs analytic-number-theory
input (character nonresidues for composite moduli) and more. Recommend `too-hard`. Verified in
Lean so far: only `T_spec` (ClaudeBasic.lean). Checked by computation: UPD1 for n ≤ 3000 and for
every n with D(n) ≤ 10002; C_w for special w ≤ 200000.

**Next (if anyone returns).** (1) Find out whether an explicit theorem gives n_χ ≤ 2√w for all
nonprincipal χ mod squarefree w above some bound (look at the explicit composite-modulus Burgess
papers); together with threshold.py that would settle C_w, though not Lemma L. (2) Look for a
non-coset counterexample to Lemma L (H not a union of cosets), where the margin may be smaller.
