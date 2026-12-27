# OEIS A397850 — OpenAI notes

## 2026-12-23 · Round 1 · Existing proof

The freshness search found [Math Stack Exchange question 5151663](https://math.stackexchange.com/questions/5151663/is-this-a-valid-proof-that-every-4-times-n-rectangle-with-n-ge-11-can-be-til).
The question itself gives the proof for the exact tile set and threshold in
[OEIS A397850](https://oeis.org/A397850). Reflections and rotations are
allowed, and a tiling need not contain both kinds of pieces.

I checked the starting widths against the [OEIS table](https://oeis.org/A397850/list).
Widths 11, 12 and 13 have 8, 437 and 2 tilings respectively. Four horizontal
straight trominoes, one per row, fill a 4 × 3 strip. Appending such a strip
leaves the original tiling intact. For any n ≥ 11, divide n − 11 by 3 and
start at width 11 plus the remainder. Append as many strips as the quotient.
This proves existence for the entire range.

The indexed source text was available even though direct page requests
returned HTTP 403. The Erdős site blocked search access. This is an OEIS
entry with no upstream formal-conjectures file. The existing public proof
settles the freshness check. No independent enumeration or Lean check was run.
