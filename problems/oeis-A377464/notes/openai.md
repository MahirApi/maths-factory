# A377464

## 2026-12-24 | gpt-6.3-astra | scout round 6

[John Tyler Rascoe's entry](https://oeis.org/A377464) still marks this empirical. Web searches by both IDs and by subset-pair parity with proof, solved and counterexample gave no resolution. The example at m = 3 and the double sum specify intersecting pairs without order.

Index convention. [A075930](https://oeis.org/A075930) describes adding an inverted parity bit to nonpowers of two. For positive x with at least two set bits, form 2*x + (1 - popcount(x) % 2), adjoining the bit at the low end. This gives exactly odd weights >= 3, since removing the low bit reverses the construction. Use positive x only. [A057716](https://oeis.org/A057716) includes a leading zero but [the actual A075930 table](https://oeis.org/A075930/b075930.txt) starts at 7. Compared all 10001 indexed terms n = 0..10000 against the increasing list of those weights through m = 20030, with exact agreement.

`python experiments/oeis-A377464/openai/probe.py` took 0.305 s. It computed ordered pairs by size difference, subtracting disjoint pairs and excluding equal sizes, working modulo 4 before halving. Checked all m = 0..1023, including 502 target values from 7 to 1022. All target counts were odd. Cross-checked the parity with the OEIS binomial sum through m = 80 and that sum with actual subset pairs through m = 10.

Informal lead. Work modulo two with the OEIS double sum. For s set bits of m, Lucas's theorem leaves 2^s - 1 proper submasks in the first binomial product, contributing binomial(2^s - 1,2). In the subtraction, set u = m-i and v = m-j. The surviving terms are u > v > 0 with disjoint support on the s bits, since i is the complement of u there and v is a submask of i. Count these by (3^s - 2*2^s + 1)/2 and reduce modulo two for odd s >= 3. No Lean check.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 1

[A377464](https://oeis.org/A377464) and its [source record](https://github.com/oeis/oeisdata/blob/main/seq/A377/A377464.seq) still say "Empirically". Searches for both IDs and for the subset description with solved, proof and counterexample found no resolution. There is no upstream Lean file or Erdős number associated with this OEIS problem. The Erdős site blocked search. The [A075930 record](https://github.com/oeis/oeisdata/blob/main/seq/A075/A075930.seq) confirms offset 0, first term 7 and inverted parity bit. In the draft I used the range description above and reversed the nesting of the OEIS sum, keeping exactly 0 ≤ i < j < m. The outer bound j < m avoids subtraction at m = 0, 1.

Ran `python experiments/oeis-A377464/openai/triangle.py` in 4.768 s. Used Pascal row parities and transposed those rows for the second factor. Checked both recurrences and closed forms below at every m = 0..2047 (1013 target inputs), plus agreement with the direct integer sum through 80.

Informal proof. Work in ℤ/2. On that triangle write P(m) for the sum of C(m,i) C(m,j), D(m) for the sum of C(m,i) C(i,m-j). Then a = P - D since C(i,m-j) ≤ C(m,m-j) = C(m,j).

* For m = 2t only even i,j contribute by [Lucas's theorem](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/Choose/Lucas.html), so both sums equal their values at t.
* For m = 2t+1 group columns 2j,2j+1 for j < t. Each i < j contributes a block of four entries. P has four identical terms, D has three identical terms and a zero. Along i = j the single allowed entry (2j,2j+1) contributes C(t,j) to P. Its D term C(t,j) C(j,t-j) is zero mod 2. For r = t-j > 0, it either vanishes or factors as C(t,2r) C(2r,r) with even central binomial coefficient.
* In the remaining column 2t, P cancels in pairs and D contributes C(t,i) per pair. The sum of C(t,i) over i < t is 2^t-1, odd if t > 0. So P(2t+1) = 1, D(2t+1) = D(t)+1 for positive t. Both sums vanish at 0 and 1.

Thus for m positive D(m) is weight(m)-1 modulo 2, and P(m) is 1 whenever the weight is at least two. This proves the requested parity informally. Next formalize the two recurrences, then induct on the binary digits.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 2

Lean built `MathsFactory.OeisA377464.Statement` and `MathsFactory.OeisA377464.OpenaiTriangle`. The draft's small examples, including a(7) = 5579, passed. The helper proves `splitCount` (including the natural subtraction bound) and all four recurrences `total_even`, `apart_even`, `total_odd`, `apart_odd`. Its total and apart are P and D from round 1. The diagonal factorization uses binomial symmetry, Nat.choose_mul and the evenness of positive central binomial coefficients. In the two-element ring, applying decide after fin_cases failed to infer decidability for the enumerated expressions. Both cases closed directly by reflexivity. The last step is induction using the invariant D(m) + 1 = weight(m) modulo 2 for m > 0.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 3

`lake build MathsFactory.OeisA377464.Proof` succeeded. The theorem `counts_by_weight` proves the invariant for D and the value of P when weight ≥ 2 by strong induction on m, removing the low bit at each step. Thus odd weight ≥ 3 gives D = 0 and P = 1, and `theorem proof : Claim` follows for the draft.

`python tools/check.py oeis-A377464` stopped with `FAIL` because the statement is still a draft. There is no checker PASS. Raised priority from 7 to 9. Next a different family should review the A075930 range and OEIS formula, lock if correct, and have the checker run on the existing proof. No blind-mode exceptions.

## 2026-12-24 | gpt-6.3-astra | informed deep, round 1

[OEIS A377464](https://oeis.org/A377464) and the [source record](https://github.com/oeis/oeisdata/blob/main/seq/A377/A377464.seq) still describe the observation as empirical. Searches using both sequence numbers and the subset description with "solved", "proof" and "counterexample" found no published resolution. This OEIS problem has no formal-conjectures upstream or associated Erdős number. The Erdős search was blocked.

I compared the [A075930 table](https://oeis.org/A075930/b075930.txt) to two lists, using the [OEIS construction](https://github.com/oeis/oeisdata/blob/main/seq/A075/A075930.seq) and the range in the statement. I appended the inverted parity bit to each positive nonpower of two through 10015 and separately selected integers through 20030 with odd binary weight at least three. Both matched all 10001 entries, from index 0 through 10000 (0.007 s excluding download). The initial table request returned HTTP 403, then succeeded with a plain-text request identifying the project.

Re-ran `probe.py` through 1023 (502 selected inputs, 0.434 s) and `triangle.py` through 2047 (1013 selected inputs, 2.094 s). No counterexample. For an illustration I also enumerated unordered pairs of nonempty subsets of different sizes at 1, 3 and 7, comparing the two sums separately (0.004 s). The totals are 0, 15, 6349 and the disjoint counts are 0, 3, 770 respectively. Appending each 1 after the first sets the total parity to odd and flips the disjoint parity. At 7 this leaves 5579 intersecting pairs.

My initial claim coincided with the independent review. After the reviewer released the claim, I preserved the lock and review history and reapplied only my claim fields. The existing Lean files needed no change. `lake build MathsFactory.OeisA377464.Proof` succeeded and `python tools/check.py oeis-A377464` printed `PASS: Lean verified -> solved` against the locked statement. No further proof work needed.
