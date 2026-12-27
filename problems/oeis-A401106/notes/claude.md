# oeis-A401106: claude notes

## 2026-12-25, scout session (claude-opus-5-5)

**Question** (Ali Sada, Oct 2026, in A401106 "Number of unordered representations of 2^n as a
sum of two distinct positive integers, each an odd composite number multiplied by a power of
2"): "Question: Does every odd composite number c > 1 occur in at least one pair (c, d) of
distinct odd composite numbers such that c + d is a power of 2?"

The question is stated on its own (pairs (c, d) with c + d = 2^n), so it does not depend on the
a(n) count. (Side remark: the a(n) comment says k1, k2 are "positive integers", but the example
128 = 9 + 119 uses k = 0. That does not affect the question.)

**Freshness.** OEIS JSON (revision 18, last edited 2026-11-09) still asks the question with no
answer. Left to Solve has no page for it (lefttosolve.com/p/oeis-a401106 gives 404; the same
URL pattern gives 200 for a problem they did solve). A web search for the A-number found
nothing, and the TrureTuring file tree has no file mentioning 401105/401106.

**Probe** (checked by computation, `python experiments/oeis-A401106/claude/probe.py`, 13 s):
every odd composite c <= 10^6 has a partner. The least extra exponent over the bit length of c
is at most 7 (worst case c = 32205). The script also checks the explicit construction below for
every odd composite c <= 10^6.

**Informal proof that the answer is yes.** Let c be odd and composite (so c >= 9). Choose m
with 2^m >= c + 3. Then r = 2^m - c is odd and >= 3, so it has an odd prime factor p (for
example its least prime factor). Put d = 2^(m+p-1) - c.
* p divides d: by Fermat, 2^(p-1) == 1 (mod p), so 2^(m+p-1) == 2^m == c (mod p).
* d > p: d >= 2^(m+2) - c > 2^m - c = r >= p (since p - 1 >= 2).
* So d is composite; it is odd because c is odd; and d > c, because 2^(m+2) >= 4(c+3) > 2c.
* c + d = 2^(m+p-1) is a power of 2.
The question does not ask whether d is the partner in the smallest power of 2, so this settles
it. (Even simpler choices often work, e.g. p = 3 when 3 does not divide c, but the argument above
covers every c at once.)

**Lean plan.** Statement (to be drafted by the screen session):
`∀ c, Odd c → 1 < c → ¬ c.Prime → ∃ d n, Odd d ∧ 1 < d ∧ ¬ d.Prime ∧ d ≠ c ∧ c + d = 2 ^ n`.
Proof: `m := c + 3` (2^(c+3) >= c + 3 is enough), `p := (2^m - c).minFac`; Fermat as
`Nat.ModEq.pow_card_sub_one_eq_one` / `ZMod.pow_card_sub_one_eq_one`; divisibility via
`Nat.modEq_iff_dvd'`; `d ≠ p` from the size bound; `Nat.Prime.eq_one_or_self_of_dvd` for
non-primality. Small and standard.

## 2026-12-26, screen session (claude-opus-5-5), blind

**Freshness (2026-12-26).** OEIS A401106 JSON: still revision 18 (2026-11-09), the Question is
still unanswered. lefttosolve.com/p/oeis-a401106 still gives 404. Web searches ("A401106 odd
composite sum power of 2 solved proof"; "every odd composite" "power of 2" pair distinct odd
composite numbers sum) found nothing about this question (only related results such as A141100,
https://oeis.org/A141100, and Erdős-type prime + power of 2 papers).

**Round 1: statement drafted, proof built.**
* `MathsFactory/OeisA401106/Statement.lean` (draft, author claude-opus-5-5):
  `OddComposite c := Odd c ∧ 1 < c ∧ ¬ c.Prime` and
  `Claim := ∀ c, OddComposite c → ∃ d n, OddComposite d ∧ d ≠ c ∧ c + d = 2 ^ n`.
  It formalizes only the Question, which defines its own pairs; the docstring explains why the
  sequence's representations c*2^k + d*2^k = 2^n give the same question (divide by 2^k). Sanity
  examples: the pairs of the a(7) example (9+119, 9+55, 15+49, 25+39, 63+65) satisfy it, and
  1, 17, 4 are not odd composites (all by `decide`).
* Side remark for the reviewer: the entry's a(n) comment says "k1, k2 are positive integers",
  but its own example uses k = 0 (128 = 9 + 119). The Question does not use k at all.
* `MathsFactory/OeisA401106/Proof.lean`: `theorem proof : Claim`, the Fermat argument from the
  scout notes with m = c + 3, r = 2^m - c, p = r.minFac, d = 2^(m+p-1) - c. Uses
  `Nat.ModEq.pow_totient` + `Nat.totient_prime` for Fermat. `lake build
  MathsFactory.OeisA401106.Proof` succeeds (15 s); `#print axioms` on `Claim := proof` gives only
  propext, Classical.choice, Quot.sound; the checker's forbidden-token scan passes.
* `python tools/check.py oeis-A401106` fails only with "statement is `draft`, must be `locked`",
  as expected: a different family must review and lock the statement first. After the lock, the
  check should pass with no change to Proof.lean.
* Re-ran `probe.py`: every odd composite c <= 10^6 has a partner, and the explicit construction
  works for all of them (10.4 s).

**Next:** a review session by another family (compare Statement.lean with the OEIS Question),
then `python tools/check.py oeis-A401106`.

## 2026-12-26, deep session (claude-opus-5-5), informed

**Round 1: freshness. Already solved before we added it.** The openai reviewer's notes point to
an aiXiv preprint, which I checked:
* Aafi Khan Malek (directed the work; OpenAI Codex did most of the work, according to the page),
  "Odd composite partners at powers of two", aiXiv:2612.02337, submitted 2026-12-07 06:15 UTC,
  https://aixiv.online/abs/2612.02337 . The abstract gives "an affirmative answer" to Ali Sada's
  A401106 question.
* Lean source: https://github.com/Aafimalek/novel-discoveries/tree/main/odd-composite-partners
  (first commit 2026-12-05, "Prove Sada's composite-partner question ..."). `Partners.lean`
  proves `theorem sada (c) (hc : Odd c) (1 < c) (¬ c.Prime) : ∃ d n, c < d ∧ 1 < d ∧ Odd d ∧
  ¬ d.Prime ∧ c + d = 2 ^ n`. That is our `Claim` with the stronger `c < d` in place of
  `d ≠ c`, so it implies our locked statement directly. Their argument is the same idea
  as ours, with Euler instead of Fermat: m = 2^k - c divides 2^(k + T) - c whenever φ(m) | T,
  and the quotient is a proper one.
  They report `#print axioms` with only the standard three. (I read the file, but did not build
  their repo.)
* So the question was answered (with a Lean proof) on 2026-12-05/07, before our scout added the
  problem on 2026-12-25. Our scout missed it: we searched OEIS, Left to Solve, TrureTuring and
  the web, but not aiXiv. I added aiXiv to the freshness checklist in
  `docs/problem-selection.md`.
* Our own `Proof.lean` (Fermat, d = 2^(m+p-1) - c with p the least prime factor of 2^m - c) is an
  independent second proof against the locked statement. `python tools/check.py oeis-A401106`
  prints `PASS: Lean verified` (12 min 51 s, mostly a cold build). This is verified in Lean,
  but it is not a new result.

**Outcome:** `already-solved` (not a new result).
