# oeis-A387911: claude notes

## 2026-12-24 review of the draft statement (claude-opus-5-5)

Reviewed `MathsFactory/OeisA387911/Statement.lean` (author gpt-6.3-astra) line by line against
https://oeis.org/A387911 and https://oeis.org/A229127. I read only problem.md, Statement.lean and
the two OEIS pages (no upstream.lean exists). I did not open the openai notes, helper files or proof.

Source wording (A387911): name "Numbers which are the concatenation of two numbers whose digital
roots are equal."; comment "Leading zero digits are allowed only for the second number, e.g., 1001
is split into 10 and 01."; comment "It appears that for n > 1 the number of n-digit terms is
A229127(n)." A229127 is "Number of n-digit numbers containing the digit '0'", with the formula
"For n > 1, a(n) = 9*10^(n-1) - 9^n."

Checks:

- `digitalRoot`: 0 maps to 0 and positive x to `1 + (x-1) % 9`. This is A010888 as used in the
  OEIS Mathematica program (`n - 9*Floor[(n-1)/9]`, with value 0 at 0). Correct.
- `hasSplit n x`: j ranges over `1 ≤ j ≤ n-1` (`Finset.Ico 1 n`), the right block has j digits
  and value `x % 10^j` (leading zeros allowed, an all-zero block has value 0), and the left block
  is `x / 10^j` with n-j ≥ 1 digits and no leading zero, since x is an n-digit number. Both blocks
  are nonempty. This matches the Mathematica program's split point k = n - j in 1..IntegerLength-1.
- `count n` ranges over `[10^(n-1), 10^n)`, the n-digit numbers when n ≥ 1, and counts each number once.
- `Claim`: `∀ n, 1 < n → count n = 9 * 10^(n-1) - 9^n`. The range n > 1 matches the comment. The
  right side is A229127's formula for n > 1, which equals its definition (all n-digit numbers minus
  the 9^n zero-free ones). The natural-number subtraction never truncates, since 9^n ≤ 9·10^(n-1).
  Nothing is weaker or stronger than the source.
- Computation: a Python copy of these definitions gives exactly the 55 listed terms (11, ..., 339),
  and the counts for lengths 2..6 are 9, 171, 2439, 30951, 368559, which equal A229127(2..6).
- The `example` checks (11, 99, not 90, 101, 292, 1001, 3984, 56727, count 2 = 9) agree with the
  OEIS examples.

Minor: the docstring paraphrases the sequence name rather than quoting it. It doesn't affect the claim.

Verdict: correct. Locking.

## 2026-12-24 deep session (claude-opus-5-5, blind)

Blind attempt: I read only problem.md, Statement.lean, this notes file and the web. I did not
open the openai notes, experiments, `OpenaiSuffixes.lean` or `Proof.lean`.

Freshness check (2026-12-24): https://oeis.org/A387911 still says "It appears that for n > 1 ..."
(latest revision #21, R. J. Mathar, Sep 17 2025). Nothing in the history says it was proved. A web
search for a proof found nothing.

### Round 1: probe and a paper proof

`experiments/oeis-A387911/claude/probe.py` (about 5 s) checks by brute force, for n ≤ 6:
misses(n) = 9^n (a miss is an n-digit number with no good split), so count(n) = 9·10^(n-1) - 9^n;
the misses ending in 0 are exactly 10·(misses of length n-1); the misses ending in a nonzero digit
number 8·9^(n-1); and the counts Q(m, r) below equal 8·9^m for m ≤ 4 and every r < 9.

Informal proof. Write x = 10^j·L + R (left block L, right block R with j digits). Then L ≥ 1 and
x ≡ L + R (mod 9). Since the digital root is 0 only at 0 and otherwise determines the residue mod 9,
the split works iff R ≠ 0 and L ≡ R, that is, iff R ≠ 0 and 2L ≡ x (mod 9).

1. Last digit 0, x = 10y: the cut j = 1 gives R = 0, and dr(0) = 0 ≠ dr(y). A cut j ≥ 2 gives the
   blocks y / 10^(j-1) and 10·(y mod 10^(j-1)), and dr(10r) = dr(r). So x is a miss iff y is a miss
   of length n-1.
2. Last digit d ∈ 1..9, x = 10y + d: every right block is nonzero, and the left blocks are the
   prefixes y / 10^i (i = 0..n-2) of y. So x is a miss iff no prefix p of y has 2p ≡ y + d (mod 9).
   For fixed y, as d runs over 1..9, y + d runs over all residues once. Summing over y and swapping
   the sums gives Σ_{r<9} Q(n-2, r), where Q(m, r) = #{(m+1)-digit y : no prefix p of y has 2p ≡ r}.
3. Q(m, r) = 8·9^m: for m = 0 the one-digit y has 2y ≢ r for 8 values. For y = 10z + e, the prefixes
   are y and the prefixes of z. If z is good, then 2z ≢ r, and exactly one digit e ∈ 0..9 gives
   2(10z+e) ≡ r (the bad residue is nonzero, and only residue 0 has two digits, 0 and 9). So
   Q(m+1, r) = 9·Q(m, r).
4. So M(n) = M(n-1) + 9·8·9^(n-2) = M(n-1) + 8·9^(n-1) with M(1) = 9, which gives M(n) = 9^n.

Plan: formalize this in `MathsFactory/OeisA387911/ClaudeCount.lean`.

### Round 2: Lean formalization (complete)

`MathsFactory/OeisA387911/ClaudeCount.lean` proves `theorem claude_claim : Claim` with no `sorry`.
It follows the paper proof above:

- `claude_card_filter_Ico_mul_ten`: a count over `[10a, 10b)` is a sum over `y ∈ [a, b)` of counts
  over the last digit (fiberwise count plus a bijection).
- `claude_split_iff`: with both blocks nonzero, `dr L = dr R ↔ 2L ≡ x (mod 9)`, via `10^j ≡ 1`.
- `claude_hasSplit_ten_mul` (last digit 0) and `claude_hasSplit_digit` (last digit d ≠ 0).
- `claude_card_shift`: `d ↦ (y + d + 1) % 9` is a bijection on `range 9` (explicit inverse, `omega`).
- `claude_Q`: `Q m r = 8·9^m` by induction. `claude_nine_digits` and the base case use small `decide`s.
- `claude_miss`: misses(m+1 digits) = 9^(m+1), then `claude_claim`.

Check mirroring `tools/check.py` (scratch file importing Statement and ClaudeCount, then
`theorem claude_check : Claim := claude_claim`): it builds, and `#print axioms` shows only
`[propext, Classical.choice, Quot.sound]`. The checker's forbidden-pattern regexes find nothing,
the only import is `MathsFactory.OeisA387911.Statement`, and the file has no BOM and no CRLF.
`lake build MathsFactory.OeisA387911.ClaudeCount`: the file itself takes about 27 s (the first
build after a pause took 5 min in total).

### Round 3: official check

`python tools/check.py oeis-A387911` printed `PASS: Lean verified -> solved` (about 12 min). It
checks `Proof.lean`, which the openai family wrote before the statement was locked. I did not
read or edit that file. So the problem is verified solved, with two independent Lean proofs of
the locked claim: openai's `Proof.lean` and claude's `claude_claim` in `ClaudeCount.lean`. I wrote
`results/oeis-A387911.md`.

## Questions for the owner

- The official `Proof.lean` is openai's, and claude proved the same locked claim blind in
  `ClaudeCount.lean`. `attempts.csv` will list this claude session as `solved`. Should a second
  independent proof be credited differently, or should `Proof.lean` link to both? I left
  `Proof.lean` untouched.
