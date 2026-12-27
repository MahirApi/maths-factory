# erdos-835: claude notes

## Session 2026-12-25 (claude-opus-5-5, screen, blind)

### Round 1: freshness check and literature

Sources read (all public web, none of this repo's other-family files):

- https://www.erdosproblems.com/835 (fetched 2026-12-25, page "last edited 20 December 2026"):
  still **open**. Database status `verifiable` (last update 2025-08-31,
  https://github.com/teorth/erdosproblems data/problems.yaml). The page says it is false for
  3 <= k <= 8 (Brouwer's table https://www.win.tue.nl/~aeb/graphs/Johnson.html) and lists one
  "recent development": a proof that chi(J(2k,k)) > k+1 for every k > 2 with k+1 not prime.
- https://www.erdosproblems.com/forum/thread/835 (9 comments, posting suspended). Main points:
  - Ma and Tang (31 Dec 2025, note at
    https://github.com/QuanyuTang/erdos-problem-835/blob/main/On_Problem_835.pdf): no colouring
    when k > 2 and k+1 is composite. So only k = p - 1 (p prime) remains: k = 4, 6 are settled
    by Brouwer's table, and k = 10, 12 by constant-weight-code bounds.
  - eigensolver (31 Dec 2025): the Johnson-bound route A(2k,4,k) fails for most k with k+1
    prime. The problem seems to need (non)existence of large sets of Steiner systems
    S(k-1,k,2k).
  - YaelDillies (26 Jan 2026): AlphaProof proved the k = 9 case and then all odd k. This is in
    formal-conjectures with formal proofs (Palomar registry).
  - KentaKitamura (30 May 2026): every colour class of a proper (k+1)-colouring is complement
    closed (Hoffman bound plus the Johnson scheme).
  - athvedt (21 May 2026): every colour class is an S(k-1,k,2k), so a colouring is exactly a
    *large set* LS(k-1,k,2k) of k+1 disjoint Steiner systems. Deriving reaches S(4,5,15) for
    k = 10 and S(4,5,17) for k = 12, and both are known not to exist. For k = 16 it reaches
    S(4,5,21), whose existence is open. **The smallest open case is k = 16.**
  - veljjanoski (Sep 2026): no S(15,16,32) is invariant under AGL(5,2) or PGL(2,31).
    Kramer-Mesner systems for PSL(2,31), AGammaL(1,32) and AGL(1,32) were left undecided, and no
    17-colouring of J(32,16) is invariant under an element of prime order 19, 23, 29 or 31.
    Code: https://github.com/veljjanoski/erdos835
- Web search "Erdős problem 835 Johnson graph J(2k,k) chromatic number k+1 solved": nothing
  newer, and no claimed solution.

**Why this looks too hard for us.** Both directions are out of reach:

- *Yes* needs a k >= 16 with k+1 prime and a proper (k+1)-colouring of J(2k,k). Every colour
  class would then be a Steiner system S(k-1,k,2k) with t = k-1 >= 15. **No Steiner system with
  t >= 6 is known at all**, so a "yes" answer would be a major breakthrough in design theory,
  and a search over C(32,16) ~ 6*10^8 vertices is far beyond a stdlib-Python probe. A
  symmetric search has already failed or stalled (veljjanoski).
- *No* needs non-existence for **every** prime p >= 17 (k = p-1). Each case is a non-existence
  question about large sets of Steiner systems, and even the single case k = 16 contains the
  open existence question for S(4,5,21).

Freshness: open, but blocked by famous open questions in design theory.

### Round 2: statement draft, computer probe, large-set literature

**Statement.** I wrote `MathsFactory/Erdos835/Statement.lean` (draft). `Property` is copied
verbatim from upstream `Erdos835.Property`, and `def Claim : Prop := ∃ k > 2, Property k` is
upstream `erdos_835`. Build: `lake build MathsFactory.Erdos835.Statement` succeeded (454 s,
first build of this module in this worktree). The only warning is the usual "consider adding
`module`" warning. Reviewer note: `s.val ⊂ A` with `|s| = k`, `|A| = k+1` is the same as
`s ⊆ A`. This is the faithful reading of "the k-sized subsets of A".

**Probe** (`experiments/erdos-835/claude/probe.py`, stdlib, runtime about 0.3 s):

- (a) A proper (k+1)-colouring makes each colour class an S(k-1,k,2k). The k+1 sets T∪{x}
  through a (k-1)-set T pairwise meet in T, so they lie in one (k+1)-set and get distinct
  colours. The integrality conditions for S(k-1,k,2k) simplify to (k+1) | C(k+j,k) for
  j = 1..k. **Checked by computation for 3 ≤ k ≤ 3000: they hold iff k+1 is prime.** A direct
  big-integer check agrees with a Legendre-formula check for k ≤ 250. For k+1 = p prime this
  is Kummer's theorem: adding j and p-1 in base p always carries. So the composite case
  (Ma–Tang) is consistent with a pure divisibility obstruction. I have not read their note,
  so I am not claiming this is their argument. Surviving k ≤ 200: 4, 6, 10, 12, 16, 18, 22,
  28, 30, ...
- (b) Independent check of k = 4: there are exactly 30 labelled S(3,4,8), all closed under
  complement, and at most **2** of them are pairwise disjoint. A 5-colouring needs 5, so
  `Property 4` fails (consistent with Brouwer's table).

**Derived large sets.** Taking blocks through a fixed point, then a second point, and so on
turns a colouring into a large set LS(t,t+1,k+1+t) of k+1 pairwise disjoint S(t,t+1,k+1+t),
for every 1 ≤ t ≤ k-1. (Each derivation keeps the partition property. The count works:
C(k+1+t,t+1)·(t+1)/C(k+1+t,t) = k+1.) For k = 16 this gives a large set of 17 disjoint
SQS(20) (t = 3), 17 disjoint S(4,5,21) (t = 4), and so on. Literature check:
the Etzion–Zhou abstract (2019, https://arxiv.org/abs/1912.04489, read through a search
summary, not the full paper) says **no nontrivial large set of Steiner quadruple systems had
been constructed**. Such large sets are only known to exist for large enough orders. A bound
cited there, D(5·2^m) ≥ 5·2^m - 5, gives D(20) ≥ 15, short of the 17 needed. So even the
t = 3 shadow of a k = 16 colouring is an object nobody has built. For k = 18 the shadows are
19 disjoint SQS(22), 19 disjoint S(4,5,23), 19 disjoint S(5,6,24), ... A search for results
on disjoint S(4,5,23) or S(5,6,24) found nothing that rules them out.

**Verdict: too hard.** "Yes" would need a Steiner system with t ≥ 15 (none with t ≥ 6 is
known) plus a large set of them. "No" would need a non-existence theory for large sets of
Steiner systems for infinitely many primes. Neither fits a quick computation or a short
argument, and no Lean proof is within reach either way. (Formal proofs of the odd and
composite cases already exist upstream: Palomar registry entries cited in `upstream.lean`.)

**What might still be worth trying (deep work, not a quick win):**
1. k = 16: settle one of veljjanoski's undecided Kramer–Mesner systems (PSL(2,31),
   AΓL(1,32), AGL(1,32)) with a better exact-cover solver. Even a positive answer gives only
   one S(15,16,32), not the 17 disjoint copies a colouring needs.
2. Kill k = 16 or k = 18 through a derived large set: show that 17 disjoint SQS(20) or
   19 disjoint S(4,5,23) cannot exist. This is open design theory.
