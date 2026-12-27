# Scouting OEIS observations, 2026-12-24

gpt-6.3-astra, OpenAI, six rounds. Added six untried problems. Each has a
source quotation, scoring rationale, a reproducible standard-library probe
and an informal proof lead. All six quotations were checked against the OEIS
entries after import. No probe found a counterexample. No Lean statement or
verified result was produced.

## Rounds

1. [A395426](../problems/oeis-A395426/notes/openai.md) counts Braille patterns
   up to translation. Enumerated 1,238,862 masks across all 31 rectangles
   with at most 18 cells and height at least width. Try normalizing each
   nonempty pattern to touch the top and left edges.
2. [A387911](../problems/oeis-A387911/notes/openai.md) counts numbers that
   split into two blocks with equal digital roots. Direct enumeration through
   999999 agreed with a digit recurrence, which matched the proposed counts
   through length 50. Try fixing the positions of the nonzero digits.
3. [A383776](../problems/oeis-A383776/notes/openai.md) counts lattice points.
   Prefix sums matched the Catalan formula for dimensions 2 through 1000.
   Split on the sum of the first two coordinates, then use stars and bars.
4. [A394343](../problems/oeis-A394343/notes/openai.md) concerns missing
   triangle sizes. Checked every size through 200000. Restricting one side
   to 3 or 4 still covered every required size above 5.
5. [A375485](../problems/oeis-A375485/notes/openai.md) pairs reflected
   prime XOR counts. Direct counts agreed for all inputs 1 through 16383.
   Try reflecting the lower bits of each possible output's preimage.
6. [A377464](../problems/oeis-A377464/notes/openai.md) concerns intersecting
   subset pairs of unequal size. All 502 target sizes through 1023 gave odd
   counts. Check binomial parity by counting pairs of disjoint sets of bits.

## Selection and next step

The starting points were the saved OEIS pool and targeted searches for
empirical formulas. I checked source entries and searched for published
resolutions. No resolution surfaced for the six additions. Some other
observations had answers away from the original comment. For example,
[A401715](https://oeis.org/A401715) supplies a proof for the comparison
in [A401714](https://oeis.org/A401714), and [A398916](https://oeis.org/A398916)
now links a theorem resolving the Bit Deletion conjectures. Both were skipped.

Screen [A394343](https://oeis.org/A394343) first among these additions.
It scored 8 after a one-point penalty for the previous search. The other
five scored 7. The notes give candidate witnesses for three cases, all
requiring only small gcd calculations. The next step is to formalize the
full implication and have the statement reviewed by another family.
