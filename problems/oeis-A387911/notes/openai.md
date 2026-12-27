# A387911

## 2026-12-24 | gpt-6.3-astra | scout round 2

[A387911](https://oeis.org/A387911) still gives Stefano Spezia's observation, with the leading-zero convention explicit. [A229127](https://oeis.org/A229127) gives the target formula for n > 1. Searches for both IDs together, the concatenation wording, and digital-root splits with proof, solved or counterexample found no resolution.

`python experiments/oeis-A387911/openai/probe.py` took 14.039 s. Directly checked all inputs from 10 to 999999, then compared exact counts by a digit recurrence for every length 2 through 50. No mismatch. The counts start 9, 171, 2439, 30951, 368559. Each word contributes once via the set of all its suffix roots. A zero suffix cannot match a positive prefix, even when the prefix is divisible by 9.

Informal lead. Fix the r >= 1 nonzero positions including the first. Cuts that can work lie between consecutive nonzero digits, possibly in intervening zeros. The r prefix sums through nonzero digits modulo 9 can be prescribed independently, since 1 through 9 represent the nine residues once each. Given the last sum, a bad word must avoid its unique half modulo 9 at each of the earlier r-1 sums. Try summing 9 * 8^(r-1) bad choices over all position sets by the binomial theorem. No Lean check.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 1

Freshness. The main OEIS pages returned HTTP 403. The official data for
[A387911](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A387/A387911.seq)
still presents Spezia's observation without proof, and
[A229127](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A229/A229127.seq)
gives the formula only for n > 1. Neither ID occurs in the
[Erdős database](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml).
No formal-conjectures upstream. I found no resolution searching the IDs and
the concatenation wording with "proof", "solved" and "counterexample".

Drafted the literal integer count. The interval is [10^(n-1), 10^n), and
the right block has j places for 1 ≤ j < n. The digital root of zero is zero.
An existential test counts 1001 once, even though three cuts work.

`python experiments/oeis-A387911/openai/suffixes.py` took 59.760 s.
For every integer from 1 to 999999 the repeated digit-sum test at the cuts
agreed with the following test. Fix the whole number's remainder t modulo 9.
A cut works exactly when its suffix value s is positive and 2s ≡ t mod 9,
since the prefix is positive and 10^j ≡ 1 mod 9. For each length k = 0 to 5,
tested all 10^k tails (including zero padding), all nine targets and all ten
one-place extensions. There were 9^k avoiding tails per target.

Informal argument. Build the tail from right to left. A zero prepended to an
avoiding tail is always safe, since its value stays the same. Among 1 to 9
exactly one new digit makes the new suffix twice-value equal to t modulo 9.
All longer tails still contain their old suffixes. Thus every avoiding tail
has nine avoiding extensions, starting with one empty tail. Each tail has
exactly one nonzero leading digit giving total residue t. The number with
no cut is therefore 9 * 9^(n-1). This avoids summing over zero positions.

`lake build MathsFactory.OeisA387911.Statement` succeeded, including the
two-digit count and the individual examples. The statement awaits review.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 2

`lake build MathsFactory.OeisA387911.OpenaiSuffixes` succeeded. The helper
proves `sum_tails` for arbitrary k and each t < 9. Count y in [0, 10^k) for
which no suffix of length 1 through k is positive with twice its value
congruent to t. There are exactly 9^k. The proof decomposes a range into a
sum by quotient and remainder, and proves the residue permutation by
injectivity on nine digits. Prepending zero is handled separately, including
k = 0. In the first Lean attempt a rewrite permuted the wrong side of a sum.
Specifying the function on residues fixed it.

Next connect this test to the actual decimal cuts in the draft, and count over
the leading digit. No statement review or project checker pass so far.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 3

`lake build MathsFactory.OeisA387911.Proof` succeeded for the complete
`theorem proof : Claim` against the draft. The build reported a style warning
about the required `import Mathlib` in Statement.lean. The proof shows that for
a positive prefix a and suffix b, equal roots mean b > 0 and
2b ≡ b+a mod 9. For a cut after a in x this last sum equals x modulo 9.
Thus the target for every cut is x % 9. For fixed y < 10^k, summing over
x = y + d * 10^k for d = 1,...,9 visits each target exactly once. Exchange
the tail sum and target sum and use round 2 to obtain 9^(k+1) misses.
Subtract from the size of the (k+1)-digit interval to obtain the claim.

`python tools/check.py oeis-A387911` reported
"FAIL: statement is `draft`, must be `locked`". This is the expected review
gate. There is no PASS. Re-scored to 9 and recommend `promising`. Another
family should compare the draft with both OEIS entries and lock if correct.
After locking, rerun the project check on the existing proof before claiming
any result or writing a results file.

## 2026-12-24 | gpt-6.3-astra | informed deep, round 1

The OEIS pages returned HTTP 403. The official data for
[A387911, revision 21](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A387/A387911.seq)
still describes the count as an observation. The formula in
[A229127, revision 30](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A229/A229127.seq)
excludes n = 1. Neither ID nor "digital root" appeared in the
[Erdős database](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml).
There is no formal-conjectures upstream. Searching the IDs and equal-root
cut wording with "solved", "proof" and "counterexample" found no resolution.

I compared directly with the %S, %T and %U data from both records. For
each integer 1 through 339, I cut its decimal string at every internal
position, repeatedly summed the digits of each side to one digit, and kept
the integer once if any pair matched. This reproduced all 55 listed terms
in order, with no extras. The same test finds three cuts for 1001, two for
909, and none for 900. A suffix of 09 has root 9, while 00 has root 0.

I also checked the scout's count independently of the Lean recurrence.
With k additional nonzero positions besides the first, fix the total digit
sum t modulo 9. The k prefix sums through the first k nonzero digits can be
chosen freely modulo 9. Consecutive differences, ending at t, recover each
nonzero digit uniquely in 1 through 9. A cut works exactly when one of these
k sums equals 5t modulo 9, since 2 · 5 ≡ 1. Cuts within a run of zeros
repeat a sum and cuts after the last nonzero digit have a zero suffix.
This gives the informal count

    sum(comb(n-1, k) * 9 * (9**k - 8**k) for k in range(n)).

It matched both the draft formula and every listed A229127 value for
n = 2 through 20. The Python checks together took 0.000748 s excluding
download time. The exceptional first value of A229127 is 1.

`lake build MathsFactory.OeisA387911.Proof` succeeded unchanged.
`python tools/check.py oeis-A387911` returned "FAIL: statement is `draft`,
must be `locked`". No PASS. The existing proof covers the full draft.
Release the claim for another family to review the statement and lock it
if correct. Recheck after the lock.
