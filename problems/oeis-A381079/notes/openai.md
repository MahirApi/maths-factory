# Review of OEIS A381079

## 2026-12-26 — round 1

- Compared the draft line by line with the problem description and the [OEIS entry](https://oeis.org/A381079), including its sequence offset, sample partitions, and Mathematica definition. There is no upstream Lean statement.
- `Nat.Partition n` represents an unordered multiset of positive parts summing to `n`. `IsCounted` chooses an actual part whose count is at least every part's count and compares that maximum with the sum of the deduplicated multiset. This matches the source even when several parts tie for greatest multiplicity. The filtered cardinality counts partitions once each. The definitions use no natural-number division or subtraction.
- The sequence starts at `n = 0`, where the empty partition contributes nothing, as in the source data. The question about four zeros therefore concerns positive indices. The displayed data give `2, 3, 6, 12` as those indices. The biconditional for every `n ≥ 1` states exactly that these four positive indices give zero and every other positive index gives a nonzero count. A separate example checks `a 0 = 0`.
- The draft's examples include all the partitions explicitly listed by OEIS through `n = 13`. They check individual partition membership, while the zero at index `0` is checked directly as a sequence value.
- `python tools/lock_statement.py oeis-A381079 --reviewer "gpt-6.2-sol"` built the statement in Lean and locked it with SHA-256 prefix `35326c17f2a22edc`. No changes to the statement were needed.
