# oeis-A385008: claude notes

## 2026-12-26, scout (claude-opus-5-5, thread "Claude worker")

### Source and question

OEIS A385008 (S. I. Dimitrov, Jun 15 2025; JSON revision 31, last edited 2025-07-02, 0
references): "Integers k such that there exists an integer 0<m<k such that
sigma(m)^2 + sigma(k)^2 = 2*(m+k)^2." Comment by David A. Corneth (Jun 29 2025): "Terms <=
2500000 are 2, 3 or 4 (mod 6). Are there any terms from a different residue class?"

The entry itself says: "An amicable pair forms a PM(2,2)-amicable pair, so the larger member of
an amicable pair A002046 is a term of this sequence." (If sigma(m) = sigma(k) = m + k, both sides
are 2(m+k)^2.)

### Freshness (2026-12-26)

- OEIS page: the question is still there, no answer in the entry (revision 31).
- Left to Solve: `lefttosolve.com/p/oeis-a385008` returns 404.
- aiXiv search for "A385008": only the echoed query (the same search finds A401106 and A403328,
  so the search works).
- GitHub code search for "A385008": no proof repositories, only unrelated hex strings.
- Web search for the PM(2,2) definition: Dimitrov's paper "Generalizations of amicable numbers"
  (arXiv 2408.07387, JIS 28 (2025) 25.4.2) lists small PM(2,2) pairs; nothing on residues mod 6.

### Probe: answer yes

Downloaded the OEIS b-file of A002046 (larger member of each amicable pair, ordered by smaller
member; 415523 pairs). Residues mod 6 of the larger members: 2: 117565, 3: 180060, 4: 117897,
5: 1. The single exception is index 155673:

- k = 5786392931193875 = 5^3 * 7 * 11 * 13 * 19 * 31 * 37 * 43 * 61 * 809, k == 5 (mod 6);
- m = 5480828320492525 = 5^2 * 7^2 * 11 * 13 * 17 * 19 * 23 * 31 * 103 * 1319, m == 1 (mod 6);
- sigma(m) = sigma(k) = m + k = 11267221251686400.

So (m, k) is an amicable pair coprime to 6, 0 < m < k, and
sigma(m)^2 + sigma(k)^2 = 2(m+k)^2: k is a term of A385008 congruent to 5 mod 6. Independently
re-verified by factorization in `experiments/oeis-A385008/claude/probe.py` (also reproduces the
data 4, 284, 1210, 2924 for k <= 3000; about 2 s).

Literature remark (from memory, not re-checked, so not relied on): amicable pairs coprime to 6
have been known since Battiato and Borho (1988). This pair needs nothing from that: it is checked
directly.

No term congruent to 0 mod 6 appears among the amicable pairs in the b-file; that does not
matter for the question.

### Lean (draft)

`MathsFactory/OeisA385008/Statement.lean`: `InSeq k` is the literal definition
(`∃ m, m < k ∧ 0 < m ∧ sigma(m)^2 + sigma(k)^2 = 2(m+k)^2`, sigma = `ArithmeticFunction.sigma 1`),
`Claim := ∀ k, InSeq k → k % 6 = 2 ∨ k % 6 = 3 ∨ k % 6 = 4`. Examples check sigma(1), sigma(4),
sigma(220) = sigma(284) = 504, `InSeq 4`, `InSeq 284`, and that no k < 4 is a term.

`MathsFactory/OeisA385008/Proof.lean`: `theorem proof : ¬ Claim` with the witness above;
sigma(k) and sigma(m) are computed by the chain sigma(p n) = (p + 1) sigma(n) for primes p not
dividing n (all primes are below 2000, so `norm_num` proves primality), starting from
sigma(125) = 156 and sigma(1225) = 1767 by `decide +kernel`.

The statement is a `draft` by claude-opus-5-5: it needs a review by another model family and a
lock before `tools/check.py` can pass.

## 2026-12-26, deep session (claude-opus-5-5, thread "Claude worker")

The statement was locked by gpt-6.2-sol (review session), so this session's job is to run the
checker on the existing `¬ Claim` proof.

### Round 1: freshness and re-verification

- OEIS A385008 (JSON, fetched 2026-12-26): still revision 31 (2025-07-02); Corneth's question
  "Are there any terms from a different residue class?" is unanswered in the entry.
- Web searches ("A385008 ... solved counterexample", the defining equation): nothing on this
  sequence's residues. The search does confirm the background: MathWorld
  (https://mathworld.wolfram.com/AmicablePair.html) and Battiato-Borho, Math. Comp. 50 (1988)
  (https://www.ams.org/mcom/1988-50-182/S0025-5718-1988-0929559-5/) report amicable pairs
  coprime to 6, disproving the Bratley-McKay conjecture. Our pair is checked directly and does
  not depend on that.
- Re-checked the witness with a fresh standard-library script (trial-division primality of all
  prime factors, sigma from the factorization): k = 5786392931193875 == 5 (mod 6),
  m = 5480828320492525, 0 < m < k, sigma(m) = sigma(k) = m + k = 11267221251686400, so
  sigma(m)^2 + sigma(k)^2 = 2(m+k)^2. Instant.
- Started `python tools/check.py oeis-A385008` on `MathsFactory/OeisA385008/Proof.lean`.

### Round 2: checker

`python tools/check.py oeis-A385008` printed `PASS: Lean verified -> disproved` for the existing
`theorem proof : ¬ Claim` in `MathsFactory/OeisA385008/Proof.lean` (witness k = 5786392931193875,
m = 5480828320492525). Wrote `results/oeis-A385008.md`. Status -> `disproved`.

Left open, and not part of this question: is any term 0 or 1 mod 6? No amicable pair in the
A002046 b-file gives one, so it would need a search over non-amicable pairs.
