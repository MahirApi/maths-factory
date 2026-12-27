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
