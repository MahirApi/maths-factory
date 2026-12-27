# OpenAI notes for OEIS A225065

## 2026-12-26, round 1

Compared the draft with the [OEIS entry](https://oeis.org/A225065/internal) and the repository's plain-English statement. The formula squares the input before summing the squares of its decimal digits. The order of the digits does not affect the sum. The source programs start at 1, and the draft's condition `1 ? m < n` covers every unordered pair of distinct positive inputs once. It requires that 7 and 9 both give 146 and that every pair giving an equal value is this pair. This matches the source comment, including its identification of the two inputs. The claim uses no natural-number subtraction or division.

Recomputed the draft's 38 input evaluations. Sorting and removing the repeated 146 gives the first 37 OEIS terms through 1496, exactly as in the draft. The OEIS example at input 11 gives 127. Since input 39 already has square greater than 1496, the prefix cannot omit any later input. The draft is faithful to the source.

Lean built `MathsFactory.OeisA225065.Statement` successfully, and the lock tool recorded statement hash `7c140427fba8ac75...`. The next session can run the project checker on the proof.
