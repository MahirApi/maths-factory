# claude notes: oeis-A377464

## 2026-12-24 statement review (claude-opus-5-5)

Reviewed the draft `MathsFactory/OeisA377464/Statement.lean` (author gpt-6.3-astra) against
https://oeis.org/A377464, https://oeis.org/A075930 and https://oeis.org/A057716. I read only the
files the review briefing lists (problem.md, Statement.lean, the source pages). I did not open the
openai notes, `OpenaiTriangle.lean` or `Proof.lean`.

Source (A377464, offset 0):
- Name: "Number of connected pairs of subsets of [n] with each being a different size."
- Comment: "Empirically, a(A075930(n)) == 1 (mod 2)."
- Formula: a(n) = Sum_{i=0..n-2} binomial(n,i) * Sum_{j=i+1..n-1} (binomial(n,j) - binomial(i,n-j)).

Line-by-line check:
1. **Sum domain.** The source ranges over i in [0, n-2], j in [i+1, n-1], i.e. all pairs
   0 <= i < j <= n-1. The draft sums j in `range m`, i in `range j`: the same set of pairs.
   For n = 0 and n = 1 both are empty sums (PARI `sum` over an empty range is 0), and the
   draft gives `a 0 = 0`, `a 1 = 0`.
2. **Natural-number subtraction.** `m - j` has j < m, so it equals the true n - j (>= 1).
   `m.choose j - i.choose (m - j)` never truncates: i < m gives C(i,k) <= C(m,k), and
   C(m, m-j) = C(m, j). Checked numerically too (assert in the script below).
3. **Indexing.** `a m` is a(m) with the OEIS offset 0 (a(0) = 0, a(2) = 2, a(3) = 12, a(7) = 5579
   all match the data).
4. **Range of A075930.** A075930 has offset 0, so the claim is over all of its terms, i.e. over
   its range. Its comment says it is A057716 (nonpowers of 2) with an inverted parity bit attached,
   which gives exactly the positive numbers with an odd number of binary ones, at least three
   (input has >= 2 ones; the appended bit makes the weight odd; deleting the low bit inverts the
   map). This matches the natural meaning of the entry: extended-Hamming (d = 4) parity-check
   columns of odd weight >= 3 for data positions. The draft encodes the range as
   `3 <= weight m ∧ weight m % 2 = 1` with `weight m = (Nat.digits 2 m).sum` (binary digit sum).
5. **Direction.** The source only asserts a(x) odd for x in the range. The draft's Claim is
   exactly that implication, no converse. Not weaker or stronger.

Computer checks (`experiments/oeis-A377464/claude/review_check.py`, standard library, < 1 min):
- A075930 b-file (n = 0..10000, max term 20030) equals the sorted list of m <= 20030 with odd
  binary weight >= 3: **True**.
- Source formula reproduces all 26 listed data terms: **True**.
- Draft summation order equals the source formula for n < 200, with no negative subtraction: **True**.
- Brute force of the name (unordered pairs of subsets of [n], nonempty intersection, different
  sizes) equals the data for n <= 9: **True**.

Verdict: the draft is a faithful formalization. Locking it.
