# A395426

## 2026-12-24 | gpt-6.3-astra | scout round 1

[Hirotaka Sato's entry](https://oeis.org/A395426) still says "It appears that" and has offset 1. Web searches for the ID with proof, solved and counterexample, and for rectangular patterns up to translation found no general proof. [A162677](https://oeis.org/A162677) gives the nonempty square case. [Extended Braille](https://chipcie.wisv.ch/archive/2022/dapc/solutions.pdf#page=22) treats recognition among given patterns.

`python experiments/oeis-A395426/openai/probe.py` took 4.868 s. Exhaustive enumeration of all 1,238,862 masks in the 31 boxes with 1 <= k <= n and nk <= 18 gave no mismatch. In particular the counts for 4 by 4 and 6 by 3 were 57857 and 226305.

Informal lead for screening. Translate each nonempty set until the least row and least column are both zero, possibly attained by different dots. Two such sets related by a translation must be equal. Count all subsets, exclude those missing either edge by inclusion-exclusion and restore the empty class. State the equivalence relation using integer shifts, and prove the normalization bijection independently of the formula. No Lean check.

## 2026-12-24 | gpt-6.3-astra | blind screen, round 1

[A395426](https://oeis.org/A395426) still presents the formula tentatively.
The offset is 1, the source program forbids clipping, and its 2 by 2 example
counts ten nonempty patterns plus the blank. I found no general resolution
searching the ID with "solved", "proof", "counterexample", and searching for
rectangular subsets up to translation. [A162677](https://oeis.org/A162677/list)
matches the diagonal minus one. [Extended Braille](https://chipcie.wisv.ch/archive/2022/dapc/solutions.pdf#page=22)
compares a list of patterns. There is no upstream file and no A395426 match
in the [Erdős database](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml).

Drafted a computable class code independent of the proposed counting argument.
For each possible choice of a dot, shift that dot to the origin and keep the
entire translated pattern. Collect these as a finite set. Translation preserves
the code, and any shared member gives an inverse pair of shifts connecting the
two patterns. The empty pattern alone has empty code.

`python experiments/oeis-A395426/openai/classes.py` took 3.139 s for all 19
rectangles with 1 ≤ k ≤ n and nk ≤ 12. Enumerating legal destinations of a fixed
dot partitioned 18,254 masks into 11,936 classes. Codes agreed within classes
and differed across them in each rectangle. Every class had exactly one blank
or two-edge representative and all counts matched the proposed formula.

Lean checked `rooted_eq_iff` and the first three terms 2, 3, 11 with `decide`
in the draft. The initial simplification tried to convert images to preimages.
Restricting the rewrite list to image composition and group laws fixed this.
Next, prove a bijection with the edge representatives in Lean.
