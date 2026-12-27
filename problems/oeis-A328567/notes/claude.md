# oeis-A328567: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A328567 (Rémy Sigrist, Oct 2019), 2 references, keywords
`nonn,base`. Name: "a(n) is the smallest positive integer divisible by n such that it is
possible to strike out a digit from its binary expansion (apart from trailing zeros) so that
the resulting number is nonzero and divisible by n." Offset 1. Data: 3, 6, 21, 12, 75, 42,
105, 24, 279, 150, 341, 84, ... Comments: "This sequence is a binary variant of A309631." and
a proof that a(n) exists (concatenate n, "0", n). Formula:

> "Apparently, a(n)/n = 2^(1+A070940(n)) - 1."

A070940(n): "Number of digits that must be counted from left to right to reach the last 1 in
the binary representation of n" = the bit length of the odd part of n. The worked example on
the page (n = 3) lists, for 9 = 1001b, the results 1, 100, 101: striking the leading 1 leaves
001 = 1 (so leading zeros are simply dropped), striking either middle 0 gives 101, striking
the last 1 gives 100. So inner zeros may be struck; only trailing zeros may not.

**Freshness (2026-12-26).** The OEIS JSON (revision 11, last changed 2019-10-21) has the
"Apparently" line with no proof. Not in Left to Solve's `statements/` tree (full listing,
58,738 files), Epoch's LeanOpenProblems OEIS list, agentic-conjectures, or the (truncated)
TrureTuring tree. aiXiv search: only the 5 echoes (no hit). Not in the A-number lists of
arXiv:2410.07237, arXiv:2607.24832 or arXiv:2608.11941. Web searches (general and
github.com) found only the OEIS page.

**Probe.** [probe.py](../../../experiments/oeis-A328567/claude/probe.py), about 6 s.
Brute force over multiples for n <= 1000: the first 47 terms match the data and
a(n) = n(2^(1+A070940(n)) - 1) for every n <= 1000.

### Answer: true (informal proof, complete)

**Encoding.** Striking digit i of x (i < bitlength(x)) means writing
x = A*2^(i+1) + b*2^i + B with b in {0, 1}, 0 <= B < 2^i, and keeping y = A*2^i + B.
Digit i is a trailing zero iff b = 0 and B = 0. Note x - y = 2^i (A + b). Call x *good for n*
if n | x and some non-trailing digit gives y != 0 with n | y. Let L = A070940(n), and m the
odd part of n, so L = bitlength(m) and 2^(L-1) <= m < 2^L.

**Step 1 (reduce to odd x).** Let x = 2^f w be good for n, w odd, struck digit i. Digits
below f are trailing zeros, so i >= f.
- If i > f: the low part B keeps bit f, so y = 2^f y' with y' obtained from w by striking
  digit i - f (not a trailing zero; w is odd). m | x and m | y give m | w and m | y'
  (m odd), and y' != 0. So w is good for m.
- If i = f: b = 1, B = 0, y = 2^f A with A = (w - 1)/2. Then m | A and m | w = 2A + 1, so
  m = 1.

**Step 2 (odd n = m > 1, odd x good for m).** x odd, so i >= 1 (i = 0 gives y = A with m | A
and m | 2A + 1). From x - y = 2^i (A + b): m | A + b. From y == 0: B == b*2^i (mod m).
A + b > 0, since A = b = 0 would mean digit i is above the leading 1.
- b = 0: A >= m. B == 0 (mod m), and B is odd (it holds bit 0 of x), so B >= m, so
  2^i > m and i >= L. Then x >= A*2^(i+1) >= m*2^(L+1).
- b = 1: A + 1 = s*m with s >= 1. B == 2^i (mod m) with B < 2^i, so 2^i - B = t*m with
  t >= 1, and 2^i > m, i >= L. Then x = (A+1)*2^(i+1) - t*m, so
  x/m = s*2^(i+1) - t with t <= 2^i/m < 2^(i-L+1). For i = L: t <= 1, x/m >= 2^(L+1) - 1.
  For i > L: x/m > 2^(i+1) - 2^(i-L+1) = 2^(i-L+1)(2^L - 1) >= 2^(L+2) - 4 >= 2^(L+1) - 1.
So every odd x good for m has x >= m(2^(L+1) - 1).

**Step 3 (witness).** x = m(2^(L+1) - 1) = (m-1)*2^(L+1) + 1*2^L + (2^L - m): A = m - 1,
b = 1, i = L, B = 2^L - m (0 < B < 2^L for m > 1). Striking gives
y = (m-1)*2^L + 2^L - m = m(2^L - 1), a nonzero multiple of m. For m = 1: x = 3 = 11b, strike
the leading 1, y = 1. So a(m) = m(2^(L+1) - 1) for odd m (m = 1 also: 1 and 2 = 10b are not
good, 3 is).

**Step 4 (general n = 2^e m).** Witness: x = 2^e a(m) (append e zeros; strike the same digit,
y gets multiplied by 2^e, so n | y). Lower bound: if x is good for n, write x = 2^f w; by
Step 1 either w is good for m, so w >= a(m) (w is odd, Steps 2-3 for m > 1; for m = 1 a good
w is >= 3 = a(1)), and x >= 2^e w >= 2^e a(m); or m = 1 and y = 2^f (w-1)/2 != 0, so w >= 3
and x >= 3*2^f >= 3*2^e. Hence a(n) = 2^e a(m) = n(2^(L+1) - 1).

### Notes for the Statement.lean writer

- Encode "strike digit i" arithmetically as above: `strike x i = x / 2^(i+1) * 2^i + x % 2^i`;
  the digit is `x / 2^i % 2`; it lies in the binary expansion iff `i < Nat.log 2 x + 1`
  (or `x / 2^i ≠ 0`, i.e. `2^i ≤ x`); it is a trailing zero iff `x / 2^i % 2 = 0 ∧ x % 2^i = 0`.
  Equivalently with `Nat.digits 2 x` and `List.eraseIdx`, closer to the wording; the
  reviewer should check that either encoding matches the page's example for n = 3
  (9 -> {1, 100, 101}, 18 -> {10, 1000, 1010}, 21 -> {101, 1001, 1010, 1011, 1101}).
- `Good n x := n ∣ x ∧ ∃ i, 2^i ≤ x ∧ ¬(x / 2^i % 2 = 0 ∧ x % 2^i = 0) ∧ strike x i ≠ 0 ∧
  n ∣ strike x i`; `a n := Nat.find (exists good positive x)`, or state the claim as "x is
  the least": `∀ n ≥ 1, Good n (n * (2^(1+L n) - 1)) ∧ ∀ x, 0 < x → Good n x →
  n * (2^(1+L n) - 1) ≤ x`.
- A070940: `L n = Nat.log 2 (n / 2^(padicValNat 2 n)) + 1` (bit length of the odd part), or
  literally "position of the last 1 counted from the left": `Nat.log 2 n + 1 - padicValNat 2 n`.
  Check against A070940's data 1, 1, 2, 1, 3, 2, 3, 1, 4, ... by `decide`.
- Check a(1..20) against the data by `decide` (the search space is small: a(n) <= 4n^2).

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness re-check, Statement.lean drafted

- Freshness (2026-12-26): OEIS JSON still revision 11 (2019-10-21), formula still
  "Apparently"; Left to Solve `proofs/oeis-a328567.lean` and `statements/...` both 404; web
  searches ("A328567", "A328567 binary strike out digit multiple proof") find only the OEIS
  page. Still open.
- Wrote `MathsFactory/OeisA328567/Statement.lean` (`statement: draft`). Encoding, kept literal:
  - `strike x i = Nat.ofDigits 2 ((Nat.digits 2 x).eraseIdx i)` (strike the digit at index `i`
    of the least-significant-first expansion, read the rest back; leading zeros vanish);
  - `IsTrailingZero x i := ∀ d ∈ (Nat.digits 2 x).take (i + 1), d = 0`;
  - `Good n x := 0 < x ∧ n ∣ x ∧ ∃ i < (Nat.digits 2 x).length, ¬ IsTrailingZero x i ∧
    strike x i ≠ 0 ∧ n ∣ strike x i`, `a n := sInf {x | Good n x}`;
  - `A070940 n := ((Nat.digits 2 n).dropWhile (· = 0)).length` (digits from the left up to the
    last 1). I avoided `padicValNat`: in this Mathlib it is being replaced by `multiplicity`
    and is not kernel-computable, so the data check would not run.
  - `Claim : ∀ n, 1 ≤ n → a n = n * (2 ^ (1 + A070940 n) - 1)`.
- Checks in the file (all `decide +kernel`, the file builds in ~10 s): the entry's n = 3 example
  (strike-outs of 9 and 18, trailing zero of 18, 6 and 12 not good, 21 good), a(1..16) equal to
  the data (via `a_eq_of`: good value, nothing smaller good), A070940's first 24 terms, and the
  formula reproducing all 50 data terms.

### Round 2: complete Lean proof against the draft statement

`MathsFactory/OeisA328567/Proof.lean` (356 lines) proves `theorem proof : Claim`. It builds
(`lake build MathsFactory.OeisA328567.Proof`, ~21 s) and `#print axioms` shows only `propext`,
`Classical.choice`, `Quot.sound`. `tools/check.py` stops at "statement is `draft`", as it should:
the proof counts only after another family reviews and locks the statement.

Structure (the informal proof above, reorganized for Lean):
1. **Arithmetic form** (`good_iff`): `strike x i = x / 2^(i+1) * 2^i + x % 2^i` (induction on
   `i` with `Nat.digits_def'`, true for every `i`, even past the length), "trailing zero" iff
   `x % 2^(i+1) = 0` (`take_zero_iff`, induction on the prefix length), and
   `i < (digits 2 x).length ↔ 2^i ≤ x` (Mathlib's `Nat.lt_digits_length_iff`).
2. **Doubling/halving**: `s (2u) (i+1) = 2 s(u, i)`. So `x` good for `k` gives `2x` good for `2k`;
   `2u` good for `n` forces the struck index to be ≥ 1 (index 0 of an even number is a trailing
   zero), giving `u` good for `k` when `n = 2k`, and `u` good for `m` when `m` is odd.
3. **Core** (`core`): odd `m`, odd `x`, struck index `i`, `Q = 2^i`, `P = 2^L` with
   `m < P ≤ 2m` (`Nat.lt_base_pow_length_digits`, `Nat.base_pow_length_digits_le`).
   `x = 2QA + B + Qb`, `y = AQ + B`, `m ∣ Q(A + b)` so `m ∣ A + b`. `i = 0` forces `m = 1`;
   for `i ≥ 1`, `B` is odd; `b = 0` gives `m ≤ A`, `m ≤ B < Q`; `b = 1` gives `m ∣ Q - B`;
   then `P ≤ Q` and either `Q = P` (then `Q - B = m` exactly) or `2P ≤ Q`; `nlinarith`
   finishes each case.
4. **Witness** (`witness`): index `L` of `m(2P - 1) = (2P - m) + (m - 1)·2P`; the strike gives
   `m(P - 1)`.
5. **Assembly**: strong induction on `x` (odd `m`: halve even `x`) and on `n` (halve even `n`,
   `A070940 (2k) = A070940 k`, `F (2k) = 2 F k`); `a n = F n` by `Nat.sInf_le` / `le_csInf`.

**Next step:** a reviewer from another family compares `Statement.lean` with
https://oeis.org/A328567 and locks it; then `python tools/check.py oeis-A328567` should PASS
with no change to the proof.
