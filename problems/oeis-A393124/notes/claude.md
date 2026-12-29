# oeis-A393124: claude notes

## 2026-12-29, scout (claude-opus-5-5), round 1

**Claim (OEIS A393124 comment, Scott R. Shannon):** "Note that if palindromes are allowed then
the sequence appears to be the same as A048268 except for the first term, which would equal 47
instead of 6643." A393124(n) = "The smallest non-palindromic number greater than n whose digit
reversals in base n and base n+1, when read as a number in those bases, are equal." A048268(n) =
"Smallest palindrome greater than n in bases n and n+1" (6643, 10, 46, 67, 92, ... from n = 2;
OEIS formula 2n^2+3n+2 for n >= 4, which is 232 in base n and 1n1 in base n+1).

So, with R_b(k) = the base-b digit reversal of k read in base b (leading zeros dropped):
for n >= 3, min{k > n : R_n(k) = R_{n+1}(k)} = A048268(n); for n = 2 the minimum is 47.

**Freshness (2026-12-29):** OEIS history of A393124 (revisions #5 to #14, Mar 2026): no proof,
no counterexample. Left to Solve `statements/oeis-a393124.lean` and `proofs/oeis-a393124.lean`:
404; lefttosolve.com/p/oeis-a393124: 404. agentic-conjectures `problems/oeis-a393124`: 404.
aiXiv search for A393124: 0 hits. Web search and a github.com-limited search: nothing. I could not
run `gh search code` (gh is not allowed in this run), so that check is still to do.

**Probe** (`experiments/oeis-A393124/claude/probe.py 300`, a few seconds): brute force over all k
with n < k <= A048268(n), for 2 <= n <= 300. The only mismatch is n = 2 (smallest k = 47), as the
comment says. So the claim holds for 3 <= n <= 300.

**Informal proof (worked out this round, not checked in Lean).** Let n >= 4 and N = 2n^2+3n+2.
- N works: N = 2n^2+3n+2 (digits 2,3,2 in base n) = (n+1)^2 + n(n+1) + 1 (digits 1,n,1 in base
  n+1). Both are palindromes, so R_n(N) = N = R_{n+1}(N).
- Two congruences. Since n+1 = 1 (mod n), R_{n+1}(k) = k (mod n) for every k. Since n = -1
  (mod n+1), R_n(k) = (-1)^(L-1) k (mod n+1), where L is the number of base-n digits of k.
- Let n < k < N with R := R_n(k) = R_{n+1}(k). Since N < 3n^2 < n^3 and N < 2(n+1)^2, k has 2
  or 3 digits in base n (leading digit 1 or 2 when 3) and 2 or 3 digits in base n+1 (leading
  digit 1 when 3).
  - (A) k < n^2: k = an+b = c(n+1)+d, R = bn+a = d(n+1)+c. Adding: (a+b)(n+1) = (c+d)(n+2), so
    n+2 | a+b <= 2n-2, so a+b = n+2 and c+d = n+1. Then an+b = cn+n+1 gives (a-c)n = a-1, so
    a = 1 = c and b = n+1 > n-1. Contradiction.
  - (B) n^2 <= k < (n+1)^2: k = n^2+qn+r (leading digit 1, since 2n^2 > (n+1)^2) and
    k = c(n+1)+d. L = 3, so R = k = d (mod n+1). Also R = d(n+1)+c = c (mod n+1). So c = d,
    k = c(n+2) is a base-(n+1) palindrome, R = k, and so r = 1. Then n+2 | n^2+qn+1, i.e.
    n+2 | 5-2q with 7-2n <= 5-2q <= 5. That forces q = (n+7)/2, and then k = (3n+1)(n+2)/2 >=
    (n+1)^2. Contradiction.
  - (C) (n+1)^2 <= k < N: base n+1 digits 1,e,f, so k = f (mod n+1), while R = f(n+1)^2+e(n+1)+1
    = 1 (mod n+1). L = 3 in base n, so R = k (mod n+1), which gives f = 1. Then R = k, so k is a
    palindrome p q p in base n with p in {1,2}. For p = 1: (q-2-e)n = e+1, so n | e+1, which
    forces e = n-1 and q = n+2. Impossible. For p = 2: n^2+(q-2-e)n = e, so n | e. e = 0 gives
    q = 2-n < 0, and e = n gives q = 3, i.e. k = N. Contradiction with k < N.
- n = 3 (answer 10) and n = 2 (answer 47) are finite checks (`decide`).

So the claim looks **true, with a short elementary proof**. The work left is the Lean side.

**Suggested Statement.lean (for the screen session; not written this round):** define
`rev (b k : ℕ) : ℕ := Nat.ofDigits b (Nat.digits b k).reverse`. Define A048268 literally, as
`sInf {k | n < k ∧ Nat.digits n k = (Nat.digits n k).reverse ∧ Nat.digits (n+1) k =
(Nat.digits (n+1) k).reverse}`. Then the claim is `(∀ n ≥ 3, IsLeast {k | n < k ∧ rev n k =
rev (n+1) k} (A048268 n)) ∧ IsLeast {k | 2 < k ∧ rev 2 k = rev 3 k} 47`. Add `example`s for the
first terms: A048268 2 = 6643, A048268 3 = 10, A048268 4 = 46. Because A048268 is defined by
sInf, the proof first needs A048268 n = 2n^2+3n+2 for n >= 4. That follows from the same case
analysis: every double palindrome is a k with R_n(k) = R_{n+1}(k).

**Lean plan:** write k through its digits with `Nat.digits_def'`/`Nat.digits_add_two_add_one`
for 2- and 3-digit numbers. Do the three cases with `omega` after naming the products `n*a` and
so on, using `Nat.ModEq`/`Int.emod_emod_of_dvd` for the congruences. `nlinarith` can handle the
size bounds.

**Next:** run `gh search code A393124` (not possible in this run). Then screen: write
Statement.lean as above and formalize the proof.

## 2026-12-29, screen (claude-opus-5-5, blind), round 1

**Statement written** (`MathsFactory/OeisA393124/Statement.lean`, now `statement: draft`,
author claude-opus-5-5). It follows the plan above:
- `rev b k := Nat.ofDigits b (Nat.digits b k).reverse`;
- `A048268 n := sInf {k | n < k ∧ (digits n k).reverse = digits n k ∧ (digits (n+1) k).reverse =
  digits (n+1) k}` (literal OEIS definition, offset 2);
- `Claim := (∀ n ≥ 3, IsLeast {k | n < k ∧ rev n k = rev (n+1) k} (A048268 n)) ∧
  IsLeast {k | 2 < k ∧ rev 2 k = rev 3 k} 47`.
- Sanity `example`s (all build): 6643 is a palindrome in bases 2 and 3; 10 = 101_3 = 22_4;
  46 = 232_4 = 141_5; rev 2 47 = rev 3 47 = 61; rev 2 12 = 3 (leading zeros dropped).
  Reviewer points to check: "first term" = the n = 2 term (both sequences have offset 2);
  "palindromes allowed" just drops the non-palindrome condition of A393124.

**Proof written and builds** (`MathsFactory/OeisA393124/Proof.lean`, `theorem proof : Claim`,
`lake build MathsFactory.OeisA393124.Proof` succeeds, no sorry/native_decide). Structure:
- `caseA`/`caseB`/`caseC`: the three digit-range cases of the informal proof, as integer
  statements, each closed by `small_mul` (x*m = y, |y| < m ⇒ x = 0) or `small_mul2`
  (−m < y < 2m ⇒ x ∈ {0,1}) plus `linear_combination`/`nlinarith`.
- `rev2`/`rev3` (reversal of 2- and 3-digit numbers via `Nat.digits_add`), `dec2`/`dec3`
  (digit decomposition), `no_small` (n ≥ 4, n < k < 2n²+3n+2 ⇒ rev n k ≠ rev (n+1) k).
- `key`: double palindromes have rev = k in both bases, so A048268 n = M once M is a double
  palindrome and a lower bound for the equal-reversal set. n = 3 (M = 10) and n = 2 (47) by
  `interval_cases` + `norm_num`.

**Check:** `python tools/check.py oeis-A393124` → `FAIL: statement is missing, must be locked`
(run before I set `draft`). Expected: the proof cannot count until another family reviews and
locks the statement. Once locked, check.py should pass with the existing Proof.lean unchanged.

**Next:** a different model family reviews Statement.lean (review session). After locking, run
`python tools/check.py oeis-A393124`; on PASS write `results/oeis-A393124.md` and close as solved.
