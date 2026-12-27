# oeis-A303548: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A303548 (Rémy Sigrist, Apr 26 2018), 0 references, keywords
`nonn,base,look`. Name: "For any n > 0 and h > 0, let d_h(n) be the distance from n to the
nearest number with Hamming weight at most h; a(n) = Sum_{i > 0} d_i(n)." Offset 1. Data:
0, 0, 1, 0, 1, 2, 2, 0, 1, 2, 4, 4, 4, 4, 3, 0, ... Comment: "For any n > 0 and
h >= A000120(n), d_h(n) = 0, hence the series in the name contains only finitely many nonzero
terms and is well defined." Formula lines:

> "a(n) = 0 iff n is a power of 2."
> "Apparently, a(2 * n) = 2 * a(n)."
> "a(n) >= A053646(n) (as d_1 = A053646)."

Worked example on the page: a(42) = d_1 + d_2 = |42 - 32| + |42 - 40| = 12.

**Freshness (2026-12-26, before the probe).** The OEIS JSON fetched today (revision 26, last
edited 2026-02-10) still says "Apparently" and gives no proof or link. Not in Left to Solve's
`statements/` tree, `proofs/oeis-a303548.lean` is 404; not in TrureTuring (code search),
agentic-conjectures (404), Epoch's list, or the file trees of dvgyl/oeis-proofs,
dongxuelian2/oeis-papers, Gustavoeix/math, kolinhuang0427/open-math-results,
Foundation-0/math0 and twelve other AI-proof repositories. aiXiv: only the echoed query. A
GitHub code search finds only a PARI program listing. A web search found no proof. (The
related A292895 lists a(2n) = 2a(n) as a plain formula; it is a different sequence.)

**Probe.** [probe.py](../../../experiments/oeis-A303548/claude/probe.py), 89 s.
d_h(n) = min(n - lo, hi - n), where lo keeps the top h one-bits of n and hi comes from
repeatedly adding the lowest set bit; this matches a brute-force search for n <= 2000. Then
a(1..78) match the data, and d_h(2n) = 2 d_h(n) holds for every h and every n <= 10^6, so in
particular a(2n) = 2a(n).

### Answer: true (informal proof, complete)

Fix h >= 1 and n >= 1. Write wt for the Hamming weight. The candidates m range over all
m >= 0 (0 has weight 0, so the set is nonempty).

1. d_h(2n) <= 2 d_h(n): if wt(m) <= h then wt(2m) = wt(m) <= h, and |2n - 2m| = 2|n - m|.
2. d_h(2n) >= 2 d_h(n): let m be a witness for 2n at distance d = |2n - m| = d_h(2n). If m is
   odd: when m < 2n, then m + 1 <= 2n and wt(m+1) <= wt(m) (adding 1 to an odd number turns
   its trailing block of t >= 1 ones into zeros and sets one bit: weight changes by 1 - t
   <= 0), and |2n - (m+1)| = d - 1; when m > 2n, then m - 1 >= 2n, wt(m-1) = wt(m) - 1, and
   |2n - (m-1)| = d - 1. Both contradict minimality, so m is even, m = 2m', wt(m') = wt(m) <= h
   and d = 2|n - m'| >= 2 d_h(n).

So d_h(2n) = 2 d_h(n) for all h >= 1. Since wt(2n) = wt(n), both sums run over the same h
(the terms with h >= wt(n) are 0), and a(2n) = 2a(n).

### Notes for the Statement.lean writer

- Hamming weight: `(Nat.digits 2 n).sum` is a literal choice (A000120); check a few values.
- d_h(n): the least d such that some m with weight <= h has `Nat.dist n m = d` (or
  `Int.natAbs (n - m) = d`); define with `Nat.find` (witness m = 0, d = n) or `sInf`.
- a(n): the page's "Sum_{i > 0} d_i(n)" is a finite sum because d_i(n) = 0 for
  i >= A000120(n). A faithful finite form is `∑ i ∈ Finset.Icc 1 n, d i n` (A000120(n) <= n),
  or `∑ i ∈ Finset.Ico 1 (wt n), d i n`; the reviewer should see why the cut-off loses nothing.
  `decide`-check a(1..16) and a(42) = 12 if the definitions allow it.
- Claim: `∀ n, 1 ≤ n → a (2 * n) = 2 * a n`.
- Proof: prove `d h (2 * n) = 2 * d h n` for all h, n by the parity argument, then sum
  (`Finset.mul_sum`; with the `Icc 1 n` form, the extra terms for n < i <= 2n are zero since
  i >= wt(2n)).

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness re-check, Statement.lean drafted

**Freshness (2026-12-26).** The OEIS JSON (https://oeis.org/search?q=id:A303548&fmt=json)
is still revision 26 (2026-02-10) and still says "Apparently, a(2 * n) = 2 * a(n)." with no
proof or link. A web search ("A303548 Hamming weight distance a(2n) = 2a(n) proof") found only
the OEIS page itself and unrelated sequences. Still open as far as we can tell.

**Statement.** Wrote [Statement.lean](../../../MathsFactory/OeisA303548/Statement.lean)
(`statement: draft`, author claude-opus-5-5):
- `A000120 n := (Nat.digits 2 n).sum`.
- `d h n := sInf (Nat.dist n '' {m | A000120 m ≤ h})`, the literal "distance to the nearest
  number with weight at most h". The candidates include `m = 0`, which never matters for
  `h, n > 0` (the largest power of 2 below `n` is strictly closer), as the docstring explains.
- `a n := ∑ i ∈ Finset.Icc 1 n, d i n`. The terms with `i > n` vanish because
  `A000120 n ≤ n` and `d i n = 0` for `i ≥ A000120 n` (proved in the file as
  `d_eq_zero_of_le`).
- `Claim := ∀ n, 1 ≤ n → a (2 * n) = 2 * a n`.
- First try: `d` via `Nat.find` got stuck in kernel reduction (it uses `WellFounded.fix`).
  So the file proves `d_eq_search` (`d` equals a `List.findIdx` search over `k ≤ n` for `n - k`
  or `n + k` with weight `≤ h`) and uses it only for the data checks: A000120(0..15), all 78
  data terms of A303548, and the worked example d_1(42) = 10, d_2(42) = 2, d_3(42) = 0,
  a(42) = 12, all by `decide +kernel`. `python tools/check.py oeis-A303548 --statement-only`
  passes.

### Round 2: complete Lean proof against the draft statement

Wrote [Proof.lean](../../../MathsFactory/OeisA303548/Proof.lean), `theorem proof : Claim`.
`lake build MathsFactory.OeisA303548.Proof` succeeds; `#print axioms` gives only
`propext, Classical.choice, Quot.sound`. It formalizes the scout's parity argument, with
one simplification (no contradiction step needed):
- `A000120 (2m) = A000120 m`, `A000120 (2m+1) = A000120 m + 1` (via `Nat.digits_def'`),
  and `A000120 (m+1) ≤ A000120 m + 1` (strong induction on `m`, splitting on parity).
- `d_two_mul : d h (2n) = 2 d h n`. Upper bound: double a nearest witness. Lower bound: take a
  nearest witness `m` for `2n`; if `m = 2j`, `|2n - m| = 2|n - j|`; if `m = 2j+1 < 2n`, use
  `j+1` (weight `≤ wt m`), `|2n - m| = 2(n - j - 1) + 1`; if `m = 2j+1 > 2n`, use `j` (weight
  `wt m - 1`), `|2n - m| = 2(j - n) + 1`. Each case closes by `omega` after unfolding
  `Nat.dist`.
- `proof`: rewrite each term of `a (2n)` with `d_two_mul`, pull out the 2, and drop the terms
  `n < i ≤ 2n` with `Finset.sum_subset` and `d_eq_zero_of_le` (`Nat.digit_sum_le`).

Status: the proof is complete, but it only counts after a different family reviews and locks
the statement; then `python tools/check.py oeis-A303548` should pass with no further work.
