# oeis-A309252: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

Freshness: the entry (Robert G. Wilson v, 2019; last edit Jan 1 2026) still has "It appears
that a(n+1) = a(n) + 3 unless n = 1 or 7 * 2^k - 3 for some k >= 0. - Robert Israel, Dec 31
2025" with no proof. Left to Solve: no page (https://lefttosolve.com/p/oeis-a309252, 404).
Current TrureTuring tree (69 files): nothing. aiXiv search for "A309252": nothing.

Probe: [probe.py](../../../experiments/oeis-A309252/claude/probe.py), brute-force greedy
(every candidate tested from 1 up). For n <= 50000 (533 s; the default N = 6000 takes 5 s)
a(n+1) = a(n) + 3 holds exactly when n is not 1 and not 7*2^k - 3, and
a(s_k + 1) = s_k, a(s_k) = 2 s_k for s_k = 7*2^k - 3. The entry's comments (a(n) mod 3 != 0,
a(n) >= n except n = 5, 12, 26, 54, ..., i.e. n = s_k + 1) fit the same picture.

### Complete informal proof

Notation: s_k = 7*2^k - 3 (s_0 = 4, s_1 = 11, s_2 = 25, ...), so s_{k+1} = 2 s_k + 3 and
s_k == 2^k (mod 3). "Class 1" and "class 2" are the residues mod 3.

**Claimed description.** a(1) = 1; a(n) = 3n - 4 for 2 <= n <= 4 (values 2, 5, 8); and for
k >= 0 and s_k + 1 <= n <= s_{k+1}: a(n) = s_k + 3(n - s_k - 1). In particular block k
starts at a(s_k + 1) = s_k, ends at a(s_{k+1}) = 2 s_{k+1}, and lies in the class of 2^k.
This description gives the claim at once: inside a block (and for n = 2, 3) the step is +3,
and the only other steps are n = 1 and n = s_k (s_0 = 4 is the end of the initial run).

**Invariant.** Just after a(n) = v is placed, with v in class r and r' the other class:
- the used numbers of class r are exactly the members of class r in [1, v];
- the used numbers of class r' are exactly the members of class r' in [1, M], where M = 1
  during the initial run v = 2, 5, 8 (r = 2) and M = 2 s_k during block k;
- no multiple of 3 is used.
Contiguity across blocks: block k starts at s_k, and the previous run of the same class
ended at 2 s_{k-1} = s_k - 3 (for k = 0, 1: at 1 and at 8 = s_1 - 3).

**Step.** Let v = a(n). The next term is the least m >= 1 with m unused and |m - v| unused.
- m = v + 3 qualifies: it is in class r beyond v, and 3 is a multiple of 3. So a(n+1) <= v+3.
- m = v + 1, v + 2: then |m - v| is 1 or 2, both used (a(1), a(2)). Rejected.
- m < v a multiple of 3: v - m is in class r, between 1 and v, hence used. Rejected.
- m < v in class r: used.
- m < v in class r', unused: then m >= M + 3 (smallest unused member of r' is M + 3), and
  v - m is in class r' (r - r' == r' mod 3 when {r, r'} = {1, 2}); it is unused iff
  v - m > M. So such an m exists iff v - (M + 3) > M, i.e. v > 2M + 3, and then the least one
  is M + 3.
During block k (M = 2 s_k, so 2M + 3 = 4 s_k + 3 = 2 s_{k+1} - 3) and v <= 2 s_{k+1}, with v in
the class of 2 s_{k+1}: the condition v > 2M + 3 holds only at v = 2 s_{k+1}. So inside the
block a(n+1) = v + 3, and at the end a(n+1) = M + 3 = 2 s_k + 3 = s_{k+1}: block k+1 starts
at s_{k+1}, in class r'. The invariant is restored with the roles of the classes swapped and
M = v = 2 s_{k+1}. During the initial run (M = 1): v > 5 first holds at v = 8, giving
a(5) = 4 = s_0, and the invariant holds with M = 8 = 2 s_0.

The block lengths check out: block k has s_{k+1} - s_k = 7*2^k terms and climbs from s_k by
3(7*2^k - 1) to 4 s_k + 6 = 2 s_{k+1}.

### Notes for the Statement.lean writer

- Faithful definition by strong recursion: `a : ℕ → ℕ` with `a 1 = 1`, `a 2 = 2`, and for
  n >= 3, `a n = Nat.find (h : ∃ m, m ∉ S ∧ (Int.natAbs (m - a (n-1))) ∉ S)` where
  `S = (Finset.Ico 1 n).image a`; existence: m = 2 * (max S) + 1 works. A list-based
  definition (`List.foldl` building the prefix) may be easier to evaluate by `decide` for the
  `example`s a 5 = 4, a 12 = 11, a 26 = 25.
- Literal claim: `∀ n, 1 ≤ n → n ≠ 1 → (∀ k, n ≠ 7 * 2^k - 3) → a (n+1) = a n + 3`.
  ("unless" read as "except possibly when"; the proof also gives the converse, a(n+1) != a(n)+3
  at the exceptions, which a reviewer may prefer to include as a second conjunct.)
- Proof: an induction over blocks carrying the explicit used set (better: prove the closed
  form of a(n) on each block together with the invariant, then read off the claim).

## 2026-12-26, screen session round 1 (claude-opus-5-5): already solved elsewhere

Freshness check before writing Statement.lean. Left to Solve (`gh api` on
`lefttosolve2/open-math-agents` `proofs/` and `statements/oeis-a309252.lean`): 404.
agentic-conjectures `problems/oeis-a309252`: 404. But a GitHub code search
(`gh search code A309252`) found two independent, complete Lean proofs, both published
before the scout probe added this problem:

1. **https://github.com/elwan-l1/oeis-a309252** (repo created 2026-12-24; commit
   "Prove Robert Israel's conjecture" on 2026-12-23, e34fd46c; GitHub Actions "Lean" run on
   d3ad623d: success). File `A309252.lean`, core Lean only (no imports, no Mathlib), 434 lines.
   - Definition: `terms`/`search` build the prefix list by a bounded greedy search;
     `matches_oeis` checks all 72 displayed OEIS terms by `decide +kernel`.
   - `IsA309252 b`: `b 1 = 1 ∧ b 2 = 2 ∧ ∀ n ≥ 2`, `b (n+1)` is >= 1, not among
     `b 1..b n`, its distance to `b n` is not among them, and it is <= every such x. That is a
     literal reading of the OEIS definition ("least number" = least positive integer).
   - `main (b) (hb : IsA309252 b) (n) (hn : 1 ≤ n) : b (n + 1) = b n + 3 ↔ ¬ (n = 1 ∨ ∃ k, n = 7 * 2 ^ k - 3)`:
     Israel's formula in the stronger "iff" form, for every sequence meeting the definition
     (with `unique` showing the definition determines it). Also `closed_form`, `injective`,
     `range` (values are exactly the non-multiples of 3).
   - **Checked locally:** scanned for `sorry`/`axiom`/`native_decide`/metaprogramming (none;
     only `#print axioms` at the end), then `lean A309252.lean` with our toolchain
     (v4.38.0-rc2) compiled it in 37 s. Every theorem depends only on `propext`,
     `Classical.choice`, `Quot.sound`.
   - Its README and `paper/main.typ` note that Jason Jung's 2022 LODA program
     (loda-programs `oeis/309/A309252.asm`) already encoded the pattern.
2. **https://github.com/AAdityaisme/open-math-problem**, `lean-rounds-2-4/Conj/GreedyDifference309252.lean`
   (committed 2026-12-24, 5af754d3), Mathlib-based: `a` defined by `sInf` over the greedy
   set (difference taken in ℤ), `theorem conjecture (n) (hn : 1 ≤ n) : a (n + 1) = a n + 3 ↔ ¬ (n = 1 ∨ ∃ k : ℕ, n = 7 * 2 ^ k - 3)`.
   Write-up and referee report in `conjectures/greedy-difference-309252/`. Not compiled
   here (one verified proof is enough), but the statement reads faithfully.

Both use the same block/invariant idea as the informal proof above. The OEIS entry itself
still says "It appears that" (last checked by the scout today).

Verdict: `already-solved`. No Statement.lean or Proof.lean written for this problem.
Blind rule: I opened no other family's files (there are none for this problem).
