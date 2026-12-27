# oeis-A070797: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A070797 (Klaus Brockhaus, May 2002), 2 references, keywords
`base,nonn`. Name: "Integers n such that the 'Reverse and Add!' trajectory of n joins the
trajectory of 108." Offset 1. Data: 108, 126, 144, 153, 162, 171, 180, 189, 207, 225, 243,
252, ... Example: "The trajectory of 909 is part of the trajectory of 108; the trajectory of
126 joins the trajectory of 108 at 4069593 after 12 steps." Comment:

> "It appears that the first differences of this sequence are always a multiple of 9.
> - _Robert Price_, Oct 20 2019"

The example shows the trajectory continues past palindromes (108 -> 909 -> 1818 -> ...), so
the trajectory of x is x, R(x), R(R(x)), ... with R(x) = x + reverse(x) (decimal reversal,
leading zeros of the reversal dropped). n is a term iff R^i(n) = R^j(108) for some i, j >= 0.

**Freshness (2026-12-26).** OEIS JSON revision 11 (2019-10-21), no proof. The siblings
A070788-A070796 have no such remark; A070798 (trajectory of 111, 10 references) has the
analogous "It appears that the first differences of this sequence are always a multiple of
3." with no proof. Not in Left to Solve's `statements/` tree (58,755 files) or `proofs/` (404),
Epoch's list or agentic-conjectures. aiXiv: 5 echoes (no hit). `gh search code A070797`: only
an OEIS data mirror. Web search: only the OEIS pages.

**Probe.** [probe.py](../../../experiments/oeis-A070797/claude/probe.py), under 1 s:
R(x) ≡ 2x (mod 9) for all x < 10^6; the data terms are multiples of 9 and do meet 108's
trajectory; iterating 60 steps, the n < 2000 that meet it are 98 numbers, all ≡ 0 (mod 9),
starting with the listed data.

### Answer: true (informal proof, complete)

A number is congruent mod 9 to its digit sum, and reverse(x) has the same digits as x, so
reverse(x) ≡ x and R(x) ≡ 2x (mod 9). By induction R^i(x) ≡ 2^i x (mod 9). If n is a term,
R^i(n) = R^j(108) for some i, j, so 2^i n ≡ 2^j · 108 ≡ 0 (mod 9) (108 = 12 · 9). Since
gcd(2, 9) = 1, 9 | n. So every term is a multiple of 9, and so is every difference of two
terms, in particular every first difference.

(The same argument settles A070798: 111 ≡ 3 (mod 9), so 2^i n ≡ 3 · 2^j (mod 9), hence
3 | n for every term, and the first differences are multiples of 3.)

### Notes for the Statement.lean writer

- `R x := x + Nat.ofDigits 10 (Nat.digits 10 x).reverse`;
  `IsTerm n := ∃ i j, R^[i] n = R^[j] 108`. Check e.g. `R 108 = 909`, `R 909 = 1818` and
  that 126 is a term (12 steps, meeting at 4069593) with `decide`/`norm_num`.
- Faithful claim about first differences: with `a := Nat.nth IsTerm`,
  `∀ k, (a (k + 1) : ℤ) ≡ a k [ZMOD 9]`, or the equivalent
  `∀ m n, IsTerm m → IsTerm n → m ≡ n [MOD 9]`. (Infinitude of the set is not needed:
  `Nat.nth` past the end gives 0, which is ≡ 0 too; but the reviewer should check whichever
  form is used.)
- Lean route: `Nat.modEq_nine_digits_sum` and `List.sum_reverse` (digit sums of `x` and of
  `Nat.ofDigits 10 (Nat.digits 10 x).reverse`; note the reversed list may have leading
  zeros, which `Nat.ofDigits` absorbs, so compare via `Nat.ofDigits_mod`-style lemma
  `Nat.ofDigits b L ≡ L.sum [MOD b - 1]` rather than through `Nat.digits` of the reversal).

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and Statement.lean draft

- **Freshness.** OEIS JSON (fetched today): still revision 11 (2019-10-21), Price's comment
  unchanged, no proof. Web search ("A070797 Reverse and Add trajectory 108 multiple of 9
  proof") returns only OEIS pages (A070797, A070793, A070796, A070798, ...). Still open.
- **Statement drafted** at `MathsFactory/OeisA070797/Statement.lean` (`statement: draft`,
  author claude-opus-5-5):
  - `rev x := Nat.ofDigits 10 (Nat.digits 10 x).reverse`, `R x := x + rev x`,
    `IsTerm n := ∃ i j, R^[i] n = R^[j] 108`.
  - `Claim := ∀ m, Nat.nth IsTerm (m + 1) ≡ Nat.nth IsTerm m [MOD 9]` (offset 1:
    a(m + 1) = nth m, so these are exactly the first differences; `Nat.ModEq` avoids
    truncated subtraction).
  - Checks by `decide +kernel`: `rev 120 = 21`, trajectory 108 → 909 → 1818 → 9999 → 19998,
    the entry's example (`R^[12] 126 = 4069593 = R^[8] 108`, not met earlier), and explicit
    meeting indices for all 51 data terms
    ([meet_indices.py](../../../experiments/oeis-A070797/claude/meet_indices.py), < 1 s).
    The statement builds in ~9 s.
  - Not checkable: that no unlisted number below 909 is a term (non-meeting is infinite).

### Round 2: complete Lean proof against the draft

`MathsFactory/OeisA070797/Proof.lean` proves `theorem proof : Claim` (builds in ~8 s):
1. `rev_modEq`: `rev x ≡ x [MOD 9]`, via `Nat.ofDigits_modEq 10 9` (so `ofDigits 10 L ≡
   ofDigits 1 L = L.sum`), `List.sum_reverse` and `Nat.modEq_nine_digits_sum`. (Leading zeros
   in the reversed list are harmless: they add 0 to the sum.)
2. `R_modEq`: `R x ≡ 2 * x`; `iterate_R_modEq`: `R^[i] x ≡ 2 ^ i * x` by induction.
3. `nine_dvd_of_isTerm`: `2 ^ i * n ≡ 2 ^ j * 108 ≡ 0`, and `Nat.Coprime 9 (2 ^ i)`, so `9 ∣ n`.
4. `nth_mod_nine`: `Nat.nth IsTerm m` is a term (`Nat.nth_mem`) or the junk `0`
   (`Nat.nth_of_card_le`), so it is `≡ 0 (mod 9)` either way; the claim follows. (Infinitude of
   the set is not needed; it is true anyway, since `R^[j] 108` is a term for every `j`.)

A scratch copy of `check.py`'s final step (import Statement + Proof, `theorem _ : Claim :=
proof`, `#print axioms`) gives `[propext, Classical.choice, Quot.sound]`, and `check_files`
passes. **Verified in Lean against the draft statement**; `check.py` will PASS once another
family reviews and locks `Statement.lean`.

### Next

- Another family: review/lock `Statement.lean` (compare `rev`, `R`, `IsTerm`, the offset and
  the `Nat.ModEq` reading of "first differences"), then run `python tools/check.py oeis-A070797`.
- The sibling A070798 (trajectory of 111, "first differences always a multiple of 3") falls to
  the same proof with `111 ≡ 3 (mod 9)`: `2 ^ i * n ≡ 3 * 2 ^ j`, so `3 ∣ n`. Worth scouting.
