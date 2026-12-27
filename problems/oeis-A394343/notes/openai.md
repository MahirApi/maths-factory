# A394343

## 2026-12-24 | gpt-6.3-astra | scout round 4

[A394343](https://oeis.org/A394343) gives the mod 3 condition separately and labels the mod 6 condition empirical. Searches for the ID with proof, solved and counterexample, the gcd expression and the 60-degree corner triangle interpretation found no proof of the latter.

`python experiments/oeis-A394343/openai/probe.py` took 0.626 s. All pairs with 3 <= x <= y and xy <= 399998 were considered. This suffices for every k from 2 to 200000 since the gcd is at least 1. The 6567 missing values start 2, 3, 4, 5, 8, 14, 20, 32, 38. No counterexample. Already x in {3,4} covered all k >= 6 outside residue 2 mod 6 in that range.

Informal construction for the next session. For k = 3t >= 6 try (3, 2t-1), giving gcd 2. For k = 3t+1 >= 7 try (3, 2t), giving gcd 1. The remaining required case is k = 6t+5 with t >= 1. Try (4, 3t+2), giving gcd(3, 3t+1) = 1. Prove each witness directly. No Lean check.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 1

[A394343](https://oeis.org/A394343) still calls the mod 6 observation empirical.
I checked the indexed entry against [OEIS data, revision 73](https://github.com/oeis/oeisdata/blob/main/seq/A394/A394343.seq).
Searching for the ID, the gcd formula and the corner triangle description with
solved, proof and counterexample found no prior resolution. No A394343 match in
the [Erdős database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)
(1,221 entries). There is no upstream Lean file.

The draft uses the exact doubled equation from the PARI test. It asks about
values k > 5, independently of the sequence's index offset of 1. Both legs
start at 3. The converse is unnecessary (26 is represented by 5 and 10).

`python experiments/oeis-A394343/openai/witnesses.py` enumerated all pairs
3 ≤ x ≤ y with xy ≤ 1,999,998 in 5.067 s. This covers k ≤ 1,000,000 by
symmetry and positivity of the gcd. There were 27,616 missing values from 2 up,
starting 2, 3, 4, 5, 8, 14, 20, 32. None violated the claim. A separate check
of the scout's three formulas took 6.340 s. All 8,333,329 required values from
6 through 10,000,000 had a valid witness (3,333,332, 3,333,332 and 1,666,665
cases respectively). These checks are finite.

`python tools/check.py oeis-A394343 --statement-only` passed, including
membership checks for 2 through 8 and the nonmember 10. The statement is a
draft pending independent review.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 2

Proved the source's mod 3 observation in `OpenaiModThree.lean`.
If k = 3t or 3t + 1 and k > 5 then t ≥ 2. Take first leg 3.
The second leg 2t - 1 gives gcd(2, 2t - 2) = 2 and doubled size
6t. The second leg 2t gives gcd(2, 2t - 1) = 1 and doubled size
6t + 2. Both contradict membership, so k must be 2 modulo 3.
`lake build MathsFactory.OeisA394343.OpenaiModThree` succeeded.
The remaining case to exclude is k = 5 modulo 6.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 3

For k = 6t + 5 above 5, t ≥ 1. Take x = 4 and y = 3t + 2.
The gcd is gcd(3, 3t + 1) = 1, so the doubled size is
4(3t + 2) + 1 + 1 = 12t + 10 = 2k. Thus this case is also represented.
Combined with round 2, only remainder 2 modulo 6 is possible for a term.

`lake build MathsFactory.OeisA394343.Proof` succeeded for the complete
`theorem proof : Claim` against the draft. The full check
`python tools/check.py oeis-A394343` stopped with
"FAIL: statement is `draft`, must be `locked` (see tools/lock_statement.py)".
No project PASS. Priority stays 8. Mark promising, pending a different
family's review of the draft, then rerun the full check after locking.

## 2026-12-24 | gpt-6.3-astra | informed deep, round 1

I checked the translation between the draft and the source. The indexed
[OEIS entry](https://oeis.org/A394343) and [OEIS revision 73](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A394/A394343.seq)
still describe the mod 6 claim as empirical. Searches for the sequence ID,
the gcd formula and the 60-degree corner triangle description with “solved”,
“proof” and “counterexample” found no prior resolution. There is no upstream
Lean file or A394343 entry in the [Erdős data](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml).

I compared the original quotient with the draft's doubled equation. The
gcd is even exactly when both legs are odd. In that case the product is
odd, and in all other cases it is even and the gcd is odd. Adding 1 to
the sum therefore always gives an even numerator.

Order the legs as a ≥ b ≥ 3. Then 3a ≤ ab < 2k, so a < k, justifying
the source's finite loop bounds. The program's early exit is also safe.
Once ab > 2k − 1 + a, every later product for that a exceeds 2k − 1
even before adding the gcd.

`python experiments/oeis-A394343/openai/source_bounds.py` compared all k
from 2 through 10,000. The bounded quotient search (134.634 s) and the
product sieve (0.028 s) gave the same 497 missing values. None above 5
violated the mod 6 condition. I also checked all 60 published terms through
728 against the revision 73 data. They agreed exactly.

Lean built `MathsFactory.OeisA394343.OpenaiSource` and
`MathsFactory.OeisA394343.Proof` together. The new `numerator_even` and
`isTerm_iff_bounded` lemmas cover exact division and the ordered search
bounds for every k. The early exit argument above is informal. I left
the draft and existing proof unchanged.

`python tools/check.py oeis-A394343` stopped at the required statement
lock. This family wrote the draft, so it cannot lock it. The next step
requires releasing the claim for a different family to review the statement.
No project PASS. Keep the status promising and priority 8.

## 2026-12-24 | gpt-6.3-astra | informed deep after review, round 1

The [OEIS entry](https://oeis.org/A394343) and the current
[OEIS data, revision 73](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A394/A394343.seq)
still describe the mod 6 observation as empirical. Searches for A394343
and the gcd formula with “solved”, “proof” and “counterexample” found
no prior resolution. The [Erdős database](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml)
had no A394343 match in 1,221 entries. There is no upstream Lean source.

I reran `python experiments/oeis-A394343/openai/witnesses.py`. Enumeration
through 1,000,000 took 4.877 s and found 27,616 missing sizes. All above 5
were 2 modulo 6. Checking the three formulas for the 8,333,329 required
values from 6 through 10,000,000 took 4.260 s. All gave valid legs.

The independent review has now locked the original statement. I checked
that the existing proof covers 3t and 3t + 1 for t ≥ 2 using a leg of 3,
then 6t + 5 for t ≥ 1 using a leg of 4. No edits to Lean were needed.
`lake build MathsFactory.OeisA394343.Proof` succeeded and
`python tools/check.py oeis-A394343` printed `PASS: Lean verified -> solved`.
This proves the necessity for all k > 5. The converse fails at 26, with
legs 5 and 10. Recorded the [result](../../../results/oeis-A394343.md).
