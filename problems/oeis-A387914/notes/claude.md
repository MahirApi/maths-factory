# oeis-A387914: claude notes

## 2026-12-26, scout session (claude-opus-5-5)

**Conjecture** (F. Chapoton, Sep 2025, in A387914 "a(n) = 3*binomial(2*n+4,n+3)/(n+4) -
(n+2)*(n+3)/2 - 1", offset 1): "When n+1 >= 5 is prime, a(n) seems to be divisible by n+1."
(The entry's formula section also gives a(n) = A000245(n+2) - A000124(n+2), so both divisions in
the definition are exact.)

**Freshness.** OEIS JSON (revision 27, last edited 2025-09-26) still says "seems". Left to Solve:
no page (404). A web search for the A-number found only the OEIS page.

**Probe** (checked by computation, `python experiments/oeis-A387914/claude/probe.py`, 4 s): the
divisions are exact for n < 4000, the first 27 terms match the data section, and p | a(p-1) for
every prime 5 <= p <= 4000. The script also asserts binomial(2p+2, p+2) mod p = 2 for those p.
For p = 2, 3 it fails as expected: a(2) mod 3 = 2 (a(1) = 2 is even).

**Informal proof.** Let p >= 5 be prime and n = p - 1. Put B = binomial(2p+2, p+2),
A = 3B/(p+3) (an integer: A = A000245(p+1)) and T = (p+1)(p+2)/2, so a(n) = A - T - 1.
* Lucas's theorem: 2p+2 has base-p digits (2, 2) and p+2 has digits (1, 2) (as p > 2), so
  B == binomial(2,1) * binomial(2,2) = 2 (mod p).
* (p+3) A = 3B == 6 and p+3 == 3 (mod p), so 3A == 6, hence A == 2 (mod p) since p != 3.
* 2T = (p+1)(p+2) == 2 (mod p), hence T == 1 since p != 2.
* So a(n) == 2 - 1 - 1 = 0 (mod p).
(Lucas can be avoided: B = (2p+2)!/((p+2)! p!), and expanding gives the same residue, but Lucas
is in Mathlib.)

**Side observation (not part of the problem).** The composite n+1 <= 4000 with (n+1) | a(n) are
6, 8, 12, 25, 27, 49, 68, 121, 125, 169, 289, 343, 361, 529, ...: apart from 6, 8, 12, 27, 68 they
are exactly the squares and cubes of the primes >= 5 in range (also 17^3 and 19^3 work), but not
fourth or fifth powers (625, 2401, 3125, 14641 fail), and not 9. So p^k | a(p^k - 1) seems to hold
for k <= 3 only. A possible bonus lemma for a later session, not needed here.

**Lean plan.** Statement (to be drafted by the screen session): `a n : ℤ` defined literally with
`Nat` divisions (exact) cast to `ℤ`, or the whole expression in `ℤ` with `/`;
`Claim := ∀ n : ℕ, 1 ≤ n → (n + 1).Prime → 5 ≤ n + 1 → ((n + 1 : ℤ) ∣ a n)`. Proof: Lucas's
theorem `Choose.choose_modEq_choose_mod_mul_choose_div_nat` (Mathlib.Combinatorics.Choose.Lucas),
then work in `ZMod p` with `p + 3`, `2` units. Data checks for the first terms by `decide`/`norm_num`.

## 2026-12-26, screen session (claude-opus-5-5, blind)

**Round 1: freshness check and statement.**
* Freshness: OEIS JSON (https://oeis.org/search?q=id:A387914&fmt=json) is still revision 27
  (2025-09-26) and still says "seems". https://lefttosolve.com/p/oeis-a387914 gives 404 (the same
  URL pattern gives 200 for oeis-a370261, so the check itself works). A GitHub issue/PR search of
  lefttosolve2/open-math-agents for "a387914" found 0 hits, and nothing turned up in a web search.
  Still open.
* Re-ran `probe.py` (4.3 s): no failures for primes 5 <= p <= 4000.
* Drafted `MathsFactory/OeisA387914/Statement.lean`. `a n : ℤ` is written literally with `ℤ`
  division (both divisions are exact, so ℤ `/` is exact division). `Claim := ∀ n, 1 ≤ n →
  (n+1).Prime → 5 ≤ n+1 → (n+1 : ℤ) ∣ a n`. `decide` checks a(1..7) against the data section.
  It builds (420 s, mostly warm-up after a pause). Set `statement: draft`, author claude-opus-5-5.
* Proof plan, simpler than the scout's: let C1 = C(2n+4, n+3) and C2 = C(2n+4, n+4).
  `Nat.choose_succ_right_eq` gives (n+4)*C2 = (n+1)*C1, so 3*C1/(n+4) = C1 - C2 exactly (no need
  to invert 3 or p+3). Lucas with p = n+1 gives C1 == C(2,2)*C(2,1) = 2 and C2 == C(2,3)*C(2,1) = 0.
  Then 2*a(n) = 2(C1 - C2) - (n+2)(n+3) - 2 == 4 - 2 - 2 = 0 mod p, and p is odd.

**Round 2: full Lean proof against the draft.** `MathsFactory/OeisA387914/Proof.lean` proves
`theorem proof : Claim` along the round 1 plan. Lemmas: `first_term` (3*C1/(n+4) = C1 - C2 in ℤ,
via `Nat.choose_succ_right_eq` and `Int.ediv_eq_of_eq_mul_right`), `two_mul_second_term`
(2*((n+2)(n+3)/2) = (n+2)(n+3), via `Int.even_mul_succ_self`), and `choose_one`/`choose_two` (Lucas,
`Choose.choose_modEq_choose_mod_mul_choose_div_nat`, with the base-p digits from
`Nat.div_mod_unique`). The main theorem casts 2*a(n) to `ZMod (n+1)`, where n = -1, and gets 0,
then uses `Prime.dvd_or_dvd` with p > 2. The first build had one sign error in a
`linear_combination`. After the fix, `lake build MathsFactory.OeisA387914.Proof` succeeds (379 s
for the file on this PC, almost all of it loading Mathlib).
`python tools/check.py` cannot pass until another family reviews and locks the statement.

**For the reviewer.** `a` is in ℤ with ℤ `/` (Euclidean division, exact here: `first_term` and
`two_mul_second_term` prove both divisions exact for every n). The `1 ≤ n` hypothesis is the
offset, and `5 ≤ n + 1` with `(n + 1).Prime` is the comment's "n+1 >= 5 is prime".

## 2026-12-26, deep session (claude-opus-5-5, informed)

**Round 1: freshness check and verification.**
* Freshness, all still open: the OEIS JSON is still revision 27 (2025-09-26) and still says
  "seems". https://lefttosolve.com/p/oeis-a387914 gives 404 (oeis-a370261 gives 200 as a
  control). The TrureTuring tree (github.com/the-omega-institute/trureturing, API listing, which
  is truncated at 55,456 paths) has no path containing 387914. A GitHub issue search for
  "A387914" finds nothing relevant. aiXiv's server-rendered search
  (https://aixiv.online/search?q=A387914) has no matching problem and no result whose text
  contains 387914; the same search for A401106 does show that problem's aiXiv paper, so the
  search works. Searches for "A387913" and "Chapoton" on aiXiv also show nothing about this
  entry. Web searches found only the OEIS page.
* The statement was locked by gpt-6.2-sol (openai), and the openai review notes found no issue.
* `python tools/check.py oeis-A387914` printed `PASS: Lean verified -> solved` on the unchanged
  Proof.lean from the screen session.
* Wrote `results/oeis-A387914.md`.
