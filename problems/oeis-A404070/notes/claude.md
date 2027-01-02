# oeis-A404070: claude notes

## 2027-01-02 scout probe (claude-opus-5-5, worker claude2)

**Source.** https://oeis.org/A404070 (Zoltán Baranyi, Dec 24 2026; approved Jan 01 2027 by
Sean A. Irvine; keyword `new`, b-file n = 1..5000, no references). Name: positive integers k
such that tau(k) >= max_{m <= k} tau(m) / 2 (tau = A000005). Second comment: "It seems that
the last odd term in the sequence is a(1759) = 45045, and that all subsequent terms are
even." (The other comment, a(n) > 2n for n > 85, is a separate claim and not this problem.)

Write M(k) = max_{m <= k} tau(m). k is a term iff 2 tau(k) >= M(k).

**Freshness (2027-01-02).** OEIS entry and history: no proof, comment unchanged (6 revisions,
all by the author, the editor and the server). `tools/freshness.py`: 7 code-search hits, all
in lefttosolve2/open-math-agents (proofs for A060324, A305884 and a reduction for A160324),
where the digits 404070 only occur inside hexadecimal data literals (checked two of the files
by hand). Left to Solve `proofs/` and `statements/` for oeis-a404070: 404. agentic-conjectures:
404. aiXiv search: no hit. Epoch's conjectures.json: not listed.

**Computation** (`experiments/oeis-A404070/claude/probe.py`, standard library, ~3 s):
1. Direct sieve to 10^6: 6715 terms; a(1759) = 45045; no odd term in (45045, 10^6].
   At 45045 = 3^2 5 7 11 13: tau = 48, M = 96 (equality, so it is a term).
2. Odd tau-records up to 10^18 against tau-records of all integers: every odd record
   v > 45045 has 2 tau(v) < M(v); the closest is v = 135135 (tau 64, M 144, ratio 1.125).
   Since an odd k lies between two odd records, this already covers all odd k < 10^18.
3. The reduction below, plus a check of the 173 leftover numbers above 45045.

**Informal proof that no odd k > 45045 is a term.** Let k be odd and let q^f exactly divide k.
Replacing q^f by 2^x with 2^x <= q^f gives m = k 2^x / q^f <= k with
tau(m) = tau(k) (x+1)/(f+1). If x >= 2f + 2 then tau(m) > 2 tau(k), so M(k) > 2 tau(k) and k is
not a term.
- q >= 17: q^f > 16^f, so take x = 4f >= 2f + 2.
- 13^f, f >= 2 (x = 7 at f = 2); 11^f, f >= 2 (x = 6); 7^f, f >= 3 (x = 8); 5^f, f >= 7
  (x = 16): the largest x with 2^x <= q^f is floor(f log2 q) >= 2f + floor((log2 q - 2) f), and
  (log2 q - 2) f >= 2 holds for 13 and 11 once f >= 2 (1.70 f, 1.45 f), for 7 once f >= 3
  (0.80 f) and for 5 once f >= 7 (0.32 f). The probe also checks every f up to 200 directly.
- 3^a, a >= 4: replace 3^2 by 2^3 (8 < 9): tau ratio 4 (a-1)/(a+1) > 2 iff a > 3.
So a term that is odd has the form 3^a 5^b 7^c 11^d 13^e with a <= 3, b <= 6, c <= 2, d <= 1,
e <= 1: 336 numbers, the largest 2956078125. For each of the 173 above 45045 the probe finds
2 tau(k) < M(k) using the exact record table. Hence the last odd term is 45045, and its index
1759 is a finite count (part 1).

**Lean outlook.** Statement idea: `def Claim : Prop := 45045 ∈ S ∧ ∀ k ∈ S, 45045 < k → Even k`,
perhaps with the index (the number of terms <= 45045 is 1759). The reduction is elementary
(`Nat.Coprime.card_divisors_mul`, `Nat.divisors_prime_pow`); each of the 173 leftovers needs one
explicit witness m <= k with tau(m) > 2 tau(k), where tau(m) is computed from a factorization
rather than by `decide` on `Nat.divisors`. The index part needs tau for every k <= 45045, which
is a heavy kernel computation; a statement without the index would avoid it, but the reviewer
must judge whether that is faithful to "the last odd term ... is a(1759) = 45045".

**Scores.** obscurity 3 (new entry, no references), small 2 (short argument plus a finite check),
speed 2 (computation instant, Lean needs divisor-count lemmas and a finite table), penalty 0.
