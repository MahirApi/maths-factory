# oeis-A401105: claude notes

## 2026-12-25, scout session (claude-opus-5-5)

**Question** (Ali Sada, Oct 2026, in A401105 "Number of unordered representations of 2^n as a
sum of two numbers, each an odd prime multiplied by a power of 2"). The entry says: "a(n) counts
the unordered representations 2^n = p*2^k + q*2^k, where p and q are distinct odd primes and
0 <= k <= n-3." Then: "Questions: 1) Does every odd prime appear in at least one pair in this
sequence? 2) How many different partners can a particular prime have?" This problem is
question 1 only.

Since 2^n = (p + q) 2^k, an odd prime p appears exactly when p + q is a power of 2 for some odd
prime q != p, i.e. when 2^j - p is a prime other than p for some j.

**Freshness.** OEIS JSON (revision 21, last edited 2026-10-21) still asks both questions with no
answer. Left to Solve: no page (404). A web search for the A-number found nothing; the
TrureTuring file tree has no file mentioning 401105, 509203 or Riesel.

**Probe** (checked by computation, `python experiments/oeis-A401105/claude/probe.py`, 4 s):
* 509203 is prime.
* All of 3, 5, 7, 13, 17, 241 divide 2^24 - 1 = 3^2 * 5 * 7 * 13 * 17 * 241, so 2^m mod each of
  them depends only on m mod 24. For every residue r mod 24, one of them divides 2^r - 509203:
  r even: 3; r = 3, 7, 11, 15, 19, 23: 5; r = 1, 13: 7; r = 5, 17: 13; r = 9: 17; r = 21: 241.
* The least m with 2^m > 509203 is m = 19, where 2^19 - 509203 = 15085 > 241.
* Direct check: 2^m - 509203 is composite for every 19 <= m <= 2000.
* 138 odd primes p <= 10^5 (337, 809, 1061, ...) had no prime 2^m - p with m < 600, but none of
  the seven smallest has a covering set from primes with ord_q(2) | 720 (scratch check), so they
  are only candidates. 509203 is the witness with a proof.

**Informal proof that the answer is no.** Let p = 509203 and suppose 2^n = p 2^k + q 2^k with q an
odd prime, q != p. Then p + q = 2^j with j = n - k, so q = 2^j - p and 2^j > p, i.e. j >= 19.
Let r = j mod 24 and let s be the covering prime for r from the table. Since s | 2^24 - 1,
2^j == 2^r == p (mod s), so s | 2^j - p = q. As q is prime, q = s <= 241. But q = 2^j - p >=
2^19 - p = 15085. Contradiction. So 509203 is an odd prime that appears in no pair.

**Is it known?** 509203 is the smallest known Riesel number (k 2^n - 1 composite for all n, with
this covering set) and is listed as a dual Riesel number (|2^n - k| composite for all n), see
https://en.wikipedia.org/wiki/Riesel_number and https://rieselprime.de/ziki/Riesel_prime_2_509203.
So the mathematics is classical. What is new is only the link to this OEIS question, which the
page does not make. (Same situation as A386623, whose witness was already in another sequence.)
Penalty 1 for that.

**Lean plan** (superseded by the literal `pairs n` draft below). Statement:
`Claim := ∀ p, p.Prime → p ≠ 2 → ∃ q n k, q.Prime ∧ q ≠ 2 ∧ q ≠ p ∧ k + 3 ≤ n ∧ 2 ^ n = p * 2 ^ k + q * 2 ^ k`,
answer no: `theorem proof : ¬ Claim`. Proof: specialize to 509203 (`norm_num` for primality),
cancel 2^k to get p + q = 2^(n-k), then a lemma `∀ j, ¬ (2^j - 509203).Prime` for 2^j > p by
`j % 24` cases (`Nat.ModEq.pow` from 2^24 ≡ 1 [MOD 16777215], `interval_cases`, `decide`).

### Lean draft (same scout session, 2026-12-26)

**Statement** (`MathsFactory/OeisA401105/Statement.lean`, `statement: draft`): `pairs n` is the
literal set of representations counted by a(n), as triples `((p, q), k)` with `p < q` odd primes,
`k + 3 ≤ n`, `2^n = p*2^k + q*2^k` (ranges `p, q < 2^n`, `k ≤ n` only make it finite);
`a n = (pairs n).card`; `Claim := ∀ p, p.Prime → p ≠ 2 → ∃ n, ∃ x ∈ pairs n, x.1.1 = p ∨ x.1.2 = p`.
Sanity checks in the file (`decide +kernel`): a(0..5) = 0, 0, 0, 1, 3, 5 (data) and
`pairs 5` equals the five representations of the worked example. Builds (the first cold build took
8 min, mostly loading Mathlib).

**Proof** (`MathsFactory/OeisA401105/Proof.lean`): `theorem proof : ¬ Claim`. `cov r` picks the
covering prime for `r = j % 24`; `cov_spec` checks all 24 cases by `decide +kernel`;
`two_pow_mod` reduces `2^j mod 2^24 - 1` to `j % 24`; `not_prime_sub` shows `2^j - 509203` is never
prime when positive; `proof` cancels `2^k` and applies it. Builds on the first attempt.
`tools/check.py oeis-A401105` stops only at "statement is `missing`/`draft`, must be `locked`".
Next: a different model family reviews and locks the statement, then `check.py` should pass.

## 2026-12-26, deep session (claude-opus-5-5, blind)

Read only problem.md, Statement.lean, this file and our own Proof.lean (did not open
`notes/openai.md`).

**Round 1: freshness check and verification.**
* OEIS JSON (https://oeis.org/search?q=id:A401105&fmt=json): still revision 21 (2026-10-21),
  both questions still asked, no answer, xrefs A038550, A401106, A006307 only.
* Web search for "A401105" with "solved": nothing about this question.
* The statement is now locked (reviewer gpt-6.2-sol), so ran `python tools/check.py oeis-A401105`
  on the unchanged scout proof of `¬ Claim` (witness 509203, covering set {3, 5, 7, 13, 17, 241}).
* **Result: `PASS: Lean verified -> disproved`** (check took about 3 min). No edits to the proof
  were needed.
* Re-checked the literature claim: Wikipedia's Riesel number page
  (https://en.wikipedia.org/wiki/Riesel_number) says |2^n - 509203| is composite for all n
  ("dual Riesel"), covering set {3, 5, 7, 13, 17, 241}. So the mathematics is classical. Only the
  answer to the OEIS question is new.
* Wrote `results/oeis-A401105.md`.
