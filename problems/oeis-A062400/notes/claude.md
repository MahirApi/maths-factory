# oeis-A062400: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A062400 (Amarnath Murthy, Jun 2001), 1 reference, keywords
`nonn,base,easy`. Name: "Smallest multiple of n with property that digits are even and each
digit is two more (mod 10) than the previous digit; or 0 if no such multiple exists." Offset 1.
Data: 2, 2, 6, 4, 80, 6, 46802, 8, 468, 80, 68024, 24, 468, 46802, 4680, 80, 68, 468, 6802,
80, 80246802468, 68024, 46, 24, 0, ... Comments:

- "If a(n) = 0, a(n*k) = 0 for any positive k. - Franklin T. Adams-Watters, Nov 03 2009"
- "25 is impossible; its multiples end either with the digits 00 or 50."
- "Multiples of 16 except 16 and 80 are impossible. Of the 625 multiples of 16 mod 10000,
  none are 246, 2468, 4680, 6802, or 8024. That leaves only 80 as a possible value for
  multiples of 16. It appears that the multiples of 16 and 25 are the only numbers for which
  a(n) = 0 - Franklin T. Adams-Watters, Nov 03 2009"

The PARI program (Charles R Greathouse IV) states the conjecture exactly:
`a(n)=if(n%25==0 || (n%16==0&80%n!=0), 0, ...)` with the remark "This program will loop if
the conjecture above is incorrect." So the claim is: a(n) = 0 iff 25 | n, or 16 | n and
n ∤ 80 (i.e. n ∉ {16, 80}).

**Freshness (2026-12-26).** OEIS JSON revision 18 (2025-06-28: a corrected Mathematica
program and the b-file link; no proof). Not in Left to Solve's `statements/` tree (58,755
files) or `proofs/` (404 for `oeis-a062400.lean`), not in Epoch's list or agentic-conjectures.
aiXiv: 5 echoes (no hit). `gh search code A062400`: nothing relevant. Web search: only the
OEIS page. Not found in the text of arXiv:2410.07237, 2607.24832, 2608.11941 (weak check).

**Probe.** [probe.py](../../../experiments/oeis-A062400/claude/probe.py), about 5 s. A
valid number ("run") is fixed by its first digit d ∈ {2,4,6,8} and its length L. For fixed d,
(L mod 5, run mod n) evolves deterministically, so scanning L <= 5n + 5 decides **exactly**
whether some run with first digit d is divisible by n. Result for n <= 3000: the 38 data terms
match, and a(n) = 0 exactly on the conjectured set. The proof's witness below is also checked.

### Answer: true (informal proof, complete)

Runs: d, d+2, d+4, ... (mod 10), d ∈ {2,4,6,8}, any length L >= 1 (0 cannot lead). The last
two digits of a run of length >= 2 are e-2, e (mod 10) with e even.

1. **25 | n gives a(n) = 0.** A multiple of 25 ends in 00, 25, 50 or 75 (and single-digit runs
   are < 25). 25, 50, 75 contain an odd digit or end in "50" (5 odd); 00 is impossible since
   consecutive digits differ by 2 mod 10.
2. **16 | n, n ∉ {16, 80} gives a(n) = 0.** A run with >= 4 digits ends in 2468, 4680, 6802,
   8024 or 0246 (mod 10000), none divisible by 16, so the run is not divisible by 16. The runs
   with <= 3 digits are 2, 4, 6, 8, 24, 46, 68, 80, 246, 468, 680, 802; only 80 is divisible by
   16. So the only run divisible by 16 is 80, and a multiple of n must be 80, which needs
   n | 80, i.e. n ∈ {16, 80} (here a(16) = a(80) = 80).
3. **Otherwise a(n) != 0.** If 16 ∤ n and 25 ∤ n, write n = 2^i 5^j m with i <= 3, j <= 1,
   gcd(m, 10) = 1. The run "24680" repeated k times is R_k = 24680 * (10^(5k) - 1)/99999,
   and 24680 = 2^3 * 5 * 617. Choose k with 10^(5k) ≡ 1 (mod 99999 m), e.g. k = φ(99999 m)
   (gcd(99999 m, 10) = 1). Then 99999 m | 10^(5k) - 1, so m | (10^(5k) - 1)/99999, and
   2^i 5^j | 40 | 24680; hence n | R_k and a(n) <= R_k.

### Notes for the Statement.lean writer

- `IsRun x := 0 < x ∧ let L := (Nat.digits 10 x).reverse; (∀ d ∈ L, Even d) ∧
  ∀ i, i + 1 < L.length → L[i+1] = (L[i] + 2) % 10` (most significant digit first; note the
  leading digit of a positive number is nonzero automatically).
- `a n := if h : ∃ x, IsRun x ∧ n ∣ x then Nat.find h else 0` (classical), and check the data
  with the witnesses (`Nat.find` evaluation needs care: prove `a n = v` by `Nat.find_eq_iff`
  plus a finite check below v, or check only the zero/non-zero pattern of the data).
- Claim: `∀ n ≥ 1, a n = 0 ↔ 25 ∣ n ∨ (16 ∣ n ∧ ¬ n ∣ 80)`.
- Lean route: part 3 via `Nat.ModEq.pow_totient`, and `Nat.ofDigits` of a replicated list
  (a geometric sum) for R_k; parts 1-2 via `Nat.digits` mod 100 / mod 10000 facts
  (`Nat.ofDigits_mod`-style lemmas on the last digits).

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness + Statement.lean (draft)

- **Freshness (2026-12-26).** OEIS JSON still revision 18 (2025-06-28), comments unchanged
  ("It appears that ..."), no proof link. Left to Solve: `proofs/` and `statements/`
  `oeis-a062400.lean` 404 (raw.githubusercontent), page 404. Web search
  ("A062400 multiple of n digits even two more mod 10 proof"): only the OEIS page and its
  sibling A062885. Still open.
- **Statement.lean drafted** (`statement: draft`, author claude-opus-5-5):
  `IsRun x := 0 < x ∧ (∀ d ∈ digits 10 x, Even d) ∧ (digits 10 x).reverse.IsChain
  (fun p q => q = (p + 2) % 10)`; `a n := if h : ∃ x, IsRun x ∧ n ∣ x then Nat.find h else 0`;
  `Claim := ∀ n ≥ 1, a n = 0 ↔ 25 ∣ n ∨ (16 ∣ n ∧ ¬ n ∣ 80)` (the PARI program's
  `n%25==0 || (n%16==0 && 80%n!=0)`).
  Checks (all `decide +kernel`): runs 2, 24, 80, 6802, 46802, 80246802468; non-runs 0, 42,
  13579, 2460, 28, 20; all 36 nonzero data terms (n ≤ 38) are runs divisible by n; and
  `a n = v` exactly for the 19 data terms v ≤ 468 (via `Nat.find_eq_iff`, scanning x < v).
  Compiles in about 3 min from cold.

### Round 2: complete Lean proof against the draft

`MathsFactory/OeisA062400/Proof.lean` proves `theorem proof : Claim` (axioms: propext,
Classical.choice, Quot.sound; builds in about 10 s after Mathlib is loaded). `tools/check.py`
cannot pass yet only because the statement is a draft: it needs another family's review/lock.
Structure (the informal proof from the scout probe, unchanged):

- `run_mod`: a run `x` has `¬ 25 ∣ x` and `16 ∣ x → x = 80`. Generalize `digits 10 x = l`,
  split `l` into lengths 0, 1, 2, 3 and ≥ 4 (`x = p + 10 q + 100 r + 1000 s + 10000 T`), use
  the chain relation `p = (q + 2) % 10` etc., the leading digit `≠ 0`
  (`Nat.getLast_digit_ne_zero`) for the short cases, then `interval_cases` on the highest fixed
  digit and `omega`. (A plain `omega` without the case split failed: the nested `% 10`
  constraints were too much for it.)
- `L k` = digits of "24680" written `k` times (`(replicate k [0,8,6,4,2]).flatten`),
  `ofDigits 10 (L k) = 24680 * S k` with `S (k+1) = 1 + 100000 S k`,
  `99999 S k + 1 = 100000^k`; `Nat.digits_ofDigits` gives `digits = L k` (last digit 2), so
  it is a run for `k ≥ 1` (`List.isChain_append` for the chain, `List.isChain_reverse` to match
  the statement's reading direction).
- `exists_run`: `n = 2^e 5^f m` (`Nat.exists_eq_pow_mul_and_not_dvd` twice), `e ≤ 3`, `f ≤ 1`,
  so `n ∣ 40 m`; `k = φ(99999 m)`, Euler (`Nat.ModEq.pow_totient`, 100000 coprime to 99999 m)
  gives `99999 m ∣ 99999 S k`, so `m ∣ S k` and `40 m ∣ 24680 S k`.
- `proof`: `a n = 0` iff no run is divisible by `n`; for `16 ∣ n ∣ 80` the witness is 80.
