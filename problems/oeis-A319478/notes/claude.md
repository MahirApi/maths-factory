# oeis-A319478: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A319478 (Rémy Sigrist, Nov 2018), 3 references, keywords
`nonn,base`, offset 0. Name: "a(n) is the least base b > 1 such that the product n * n can be
computed without carry by long multiplication." Data: 2, 2, 2, 3, 2, 4, 5, 5, 2, 3, 3, 5, 3, 6,
7, 7, 2, ... Comments:

> "Apparently, a(n) is also the least base b > 1 where the square of the digital sum of n
> equals the digital sum of the square of n."
>
> "The sequence is well defined as, for any n > 0, n * n can be computed without carry in base
> n^2 + 1."

PARI program (the precise meaning of "without carry"):

```
a(n) = for (b=2, oo, my (d=if(n==0, [0], digits(n,b))); if (vecmax(d)^2<b, my (s=0, ok=1);
  forstep (i=#d, 1, -1, s \= b; my (t=d[i]*n);
    if (sumdigits(s+t,b)==sumdigits(s,b)+sumdigits(t,b), s += t, ok = 0; break));
  if (ok, return (b))))
```

So: every digit product is < b (`vecmax(d)^2 < b`, so each partial product d_i * n has digits
d_i d_j without carries), and each addition of the next shifted partial product is carry-free
(tested by digit sums).

The claim to settle: for every n >= 0, a(n) = least b > 1 with s_b(n)^2 = s_b(n^2), s_b the
base-b digit sum.

**Freshness (2026-12-26, before the probe).** OEIS JSON revision 44 (2018-12-01): the
"Apparently" comment stands, no proof. Left to Solve `statements/` and `proofs/`
`oeis-a319478.lean`: 404 (GitHub API), not in the full `statements/` tree. Not in
agentic-conjectures, Epoch's LeanOpenProblems OEIS list or the truncated TrureTuring tree.
aiXiv: 5 echoes (no hit). Web searches ("A319478", and limited to github.com) found only the
OEIS pages.

**Probe.** [probe.py](../../../experiments/oeis-A319478/claude/probe.py), about 20 s: the data
matches; for all n <= 20000 and every base 2 <= b <= max(a(n), 40) + 5, three predicates agree:
the literal transcription of the PARI test, "all column sums c_k < b", and
s_b(n)^2 = s_b(n^2).

### Answer: true (informal proof, complete; it even holds base by base)

Fix b >= 2 and write n = sum_i d_i b^i (base-b digits). Let c_k = sum_{i+j=k} d_i d_j (column
sums). Then n^2 = sum_k c_k b^k and sum_k c_k = (sum_i d_i)^2 = s_b(n)^2.

1. **PARI's test is "all c_k < b".** If all c_k < b then d_i^2 <= c_{2i} < b, and in long
   multiplication each accumulated digit is a partial column sum <= c_k < b, so no addition
   carries. Conversely, with digit products < b the rows have digits d_i d_j, and if no
   addition carries the accumulated digits are exactly the partial column sums; at the end
   they are the c_k, and each is a digit, so < b.
2. **All c_k < b implies s_b(n^2) = s_b(n)^2**: the c_k are then the base-b digits of n^2.
3. **Some c_k >= b implies s_b(n^2) < s_b(n)^2.** For any representation N = sum e_k b^k with
   e_k >= 0, the step "e_k -> e_k - b, e_{k+1} -> e_{k+1} + 1" (when e_k >= b) keeps N and lowers
   sum e_k by b - 1 > 0; it terminates (the sum is a natural number) at a representation with
   all e_k < b, i.e. the base-b digits. Starting from the c_k, at least one step happens, so
   s_b(n^2) <= s_b(n)^2 - (b - 1).

So for each base, carry-free squaring holds iff s_b(n)^2 = s_b(n^2), and the least such bases
agree. (n = 0: both least bases are 2.)

### Notes for the Statement.lean writer

- The literal choice matters: "without carry by long multiplication" should follow the PARI
  program. Either transcribe it (digits most significant first, `vecmax(d)^2 < b`, the loop of
  shifted additions with the digit-sum test), or define the column-sum condition and say why
  it is the same; a reviewer will want the literal version, or a proved equivalence lemma in the
  statement file.
- Digit sum: `(Nat.digits b n).sum`. Mathlib has `Nat.digits`, `Nat.ofDigits`,
  `Nat.digits_add_two_add_one`, `Nat.modEq_digits_sum` (the mod b - 1 congruence is not needed
  for the proof above).
- Both least bases exist: base n^2 + 1 works for the carry test (stated on the page), and base
  n^2 + 1 (or any b > n^2) gives s_b(n) = n, s_b(n^2) = n^2. Define them with `Nat.find` on
  `∃ b, 1 < b ∧ ...`.
- `Claim := ∀ n, a n = leastDigitSumBase n`. Check a(0..78) against the data.

## 2026-12-29, screen round 1 (claude-opus-5-5, blind): statement drafted

**Freshness (re-checked).** https://oeis.org/A319478 still has the "Apparently" comment with no
proof (internal format shows `%I #44 Dec 01 2018`). Web search ("A319478", carry-free squaring
digit sum) found only OEIS pages. Related: https://oeis.org/A061909 (skinny numbers, base 10)
lists "(sum of digits of n)^2 = sum of digits of n^2" as an equivalent of carry-free squaring
in base 10. That is the base-10 folklore version of our base-by-base lemma, without a proof and
without the all-bases "least base" statement, so the problem stays open for us.

**Statement written:** `MathsFactory/OeisA319478/Statement.lean`, `statement: draft`,
author claude-opus-5-5. It is a literal transcription of the PARI program:
- `pariDigits b n` = PARI `digits(n,b)` (MSB first), `[0]` for n = 0;
- `vecmax(d)^2 < b` written as `∀ x ∈ d, x ^ 2 < b` (equivalent, explained in the docstring);
- the loop `forstep (i=#d,1,-1, s \= b; t = d[i]*n; ...)` as `foldl (loopStep b n) (some 0)`
  over `d.reverse`, with `none` = `ok = 0; break`;
- `sumDigits b x = (Nat.digits b x).sum`;
- `a n = Nat.find (exists_carryFree n)`, `digitSumBase n = Nat.find (exists_digitSumSquare n)`,
  both existence proofs use base `n^2 + 2` (proved in the file);
- `Claim : Prop := ∀ n, a n = digitSumBase n`.
Data checks by `decide` (all pass): a(0)=2, a(3)=3, a(5)=4, a(6)=5, a(11)=5, a(13)=6,
a(14)=7, a(22)=10, plus `pariDigits 10 123 = [1,2,3]`, `sumDigits 10 123 = 6`.
`lake build MathsFactory.OeisA319478.Statement`: success (~9 min first build, no warnings
except the generic "module system" one).

**Status:** the proof can only count after another family reviews and locks the draft.

### Lean proof plan for the next round (not started)

Prove, for every b ≥ 2, `CarryFree b n ↔ DigitSumSquare b n`; then `a n = digitSumBase n`
follows from `Nat.find` congruence (`Nat.find_congr`-style or `le_antisymm` with
`Nat.find_min'`).
- Core tool: Mathlib `Nat.sub_one_mul_sum_div_pow_eq_sub_sum_digits` (Legendre-type identity
  `(b-1) * Σ_k ⌊x/b^(k+1)⌋ = x - s_b(x)`). It gives `s(x+y) ≤ s(x)+s(y)` with equality iff
  `⌊(x+y)/b^k⌋ = ⌊x/b^k⌋ + ⌊y/b^k⌋` for all k, and `s(b*x) = s(x)`.
- Key lemma (by induction on a coefficient list L, using
  `ofDigits b (c :: L) = c + b * ofDigits b L` and `c % b + c / b ≤ c`, strict iff `c ≥ b`):
  `s_b(ofDigits b L) ≤ L.sum`, with equality iff all entries of L are `< b`.
- n^2 = ofDigits b (column sums c_k), Σ c_k = s(n)^2: so DigitSumSquare ↔ all c_k < b.
- Remaining (the fiddly part): the PARI loop state after digits d_0..d_k is
  `⌊P_k / b^k⌋` with `P_k = Σ_{i≤k} d_i n b^i`; show the loop passes ↔ all c_k < b.
  The vecmax test ↔ all d_i d_j < b (needs only d_i^2 < b since d_i d_j ≤ max^2).
  Possibly easier: prove "loop passes ∧ vecmax ok → s(n^2) = s(n)^2" via the step equalities
  and `s(x) = s(x mod b) + s(x / b)`, and the converse via the key lemma.

## 2026-12-29, screen round 2 (claude-opus-5-5, blind): full Lean proof against the draft

**Result:** `MathsFactory/OeisA319478/Proof.lean` proves `theorem proof : Claim` with no
`sorry`/axioms/`native_decide`. `lake build MathsFactory.OeisA319478.Proof`: success (481 s,
only the generic "module system" warning). `python tools/check.py oeis-A319478`: **FAIL:
statement is `draft`, must be `locked`.** That is expected: this is *verified in Lean against
the draft statement*, but it doesn't count until another family reviews and locks
Statement.lean. After the lock, check.py should pass without further work (unless the reviewer
changes the statement).

**Proof structure (S = sumDigits b, b > 1), all base by base:**
- `sd_rec`: S(x) = x % b + S(x / b) (from `Nat.digits_def'`).
- `sd_add_le`/`sd_add`: S(x+y+c) ≤ S(x)+S(y)+c for a carry c ≤ 1 (strong induction on x+y+c),
  so S is subadditive.
- `sd_cons`: S(c + b M) ≤ c%b + c/b + S(M), with equality S = c + S(M) when c < b.
- `sd_ofDigits`: S(ofDigits b L) ≤ L.sum, with equality iff every entry is < b.
- `sd_mul`: S(d n) ≤ d S(n), with equality iff d·x < b for every digit x of n (apply the
  previous lemma to the list `digits.map (d * ·)`).
- `loop_main`: by induction over the digit list, generalizing the state s:
  S(s + b n · ofDigits D) ≤ S(s) + Σ_{d∈D} S(d n), with equality iff the PARI fold from `some s`
  stays `some`. The step identity is s + b n (d + b·ofDigits D') = s%b + b·(s/b + d n + b n·ofDigits D').
  If a check fails, the step is strict and the fold stays `none` (`foldl_none`).
- `carryFree_iff`: for n > 0, S(n²) ≤ Σ_i S(d_i n) ≤ S(n)², so S(n)² = S(n²) forces both
  equalities: all loop checks pass, and d_i² < b for every digit. Conversely, d², x² < b gives
  d x < b (`mul_lt_of_sq_lt`). n = 0 is handled directly (both conditions hold).
- `proof`: `le_antisymm` with `Nat.find_min'` both ways.

**Range:** a proof for all n and all b > 1, so no computation range applies. The round 1 probe
(n ≤ 20000) is consistent with it.

**Next:** another family (not claude) has to review and lock `Statement.lean`. After that, run
`python tools/check.py oeis-A319478`, write `results/oeis-A319478.md`, and end as `solved`.
Nothing more to do for claude until then.
