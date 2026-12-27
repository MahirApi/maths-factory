# oeis-A381699: claude notes

## 2026-12-26, scout (claude-opus-5-5, thread "Claude worker")

### Source and question

OEIS A381699 (Ali Sada and M. F. Hasler, Mar 04 2025; JSON revision 36 of 2025-03-13, 0
references): "a(n) is the least nontrivial multiple of 2*n with the least possible number of even
digits." Comments: "By nontrivial multiple, we mean a multiple strictly larger than the number."
"For even numbers, the last digit of any multiple will always be even. Also, for multiples of
10^k, all multiples will always have at least k even digits, namely k trailing '0's." and
"Question: if n is even, but not a multiple of 10, is there always a multiple k*n for which the
last digit is the only even digit? If not, what is the smallest counterexample?"

Reading: for every even n with 10 not dividing n, is there a positive multiple N of n whose
decimal digits are all odd except the last (which is then automatically even)? The question does
not say "nontrivial"; the construction below gives multiples N > n (as long as needed), so the
answer is the same with or without that condition. A statement should probably ask for N > n
(stronger, and matching the entry's convention) — the reviewer should decide.

### Freshness (2026-12-26)

- OEIS page: question still open (revision 36, no later edits, no answer in the entry).
- Left to Solve: `lefttosolve.com/p/oeis-a381699` returns 404.
- aiXiv search for "A381699": only the echoed query (the search works: it finds A401106).
- GitHub code search for "A381699": nothing relevant (hashes and binary files).
- Web search: nothing on this question. Related classics (not this question): "for every n there
  is an n-digit multiple of 5^n with all digits odd" (USAMO 2003) and "a multiple of 2^n with n
  digits from {1, 2}"; the lemma below is the analogous statement for odd digits mod 2^j.

### Probe

`experiments/oeis-A381699/claude/probe.py` (about 20 s): breadth-first search over residues finds
the least multiple N > n with only the last digit even for every even n <= 20000 not divisible by
10 (none missing; e.g. n = 82 gives 574, matching the entry's example a(41) = 574). It also runs
the construction below for every even n <= 400 (10 not dividing n) and checks divisibility and
digits of the result.

### Informal proof: the answer is yes

Let n = 2^a m with a >= 1 and m odd. Since 10 does not divide n, 5 does not divide m, so
gcd(m, 10) = 1. Call a number *odd-digit* if all its decimal digits are odd.

Lemma 1. For j >= 1 and every odd t, some j-digit odd-digit number Y has Y == t (mod 2^j).
Induction on j. j = 1: Y = 1. Step: let Y (j digits) satisfy Y == t (mod 2^j). Prepending an odd
digit c gives c*10^j + Y == Y + 2^j (mod 2^(j+1)) (as c*5^j is odd). If Y + 2^j == t
(mod 2^(j+1)) we are done. Otherwise Y == t (mod 2^(j+1)); change the leading digit of Y by 2
(1<->3, 5<->7, 9->7), which changes Y by 2*10^(j-1) == 2^j (mod 2^(j+1)), keeps it odd-digit and
keeps Y == t (mod 2^j); then prepend c.

Lemma 2. If gcd(m, 10) = 1, then every residue mod m is the residue of a number whose digits are
all 1 or 3. Let e be the order of 10 mod m and K >= e*m. For 0 <= c < m let
B_c = sum_{i<c} 10^(e*i) (a 0/1-number with c ones), so B_c == c (mod m). Then
P = R_K + 2*B_c (R_K the repunit with K ones) has digits 1 and 3, and P == R_K + 2c (mod m);
since m is odd, c can be chosen to hit any residue.

Construction. Put t = -5^(-1) mod 2^(a-1) (odd). If a >= 2, Lemma 1 gives an (a-1)-digit
odd-digit Y with 5Y + 1 == 0 (mod 2^(a-1)), i.e. 2^a | 10Y + 2; if a = 1 take Y empty (the
tail is just the digit 2). Let N = P*10^a + 10Y + 2. Then 2^a | N for every P (as 2^a | 10^a), and
Lemma 2 gives P with digits 1, 3 and P == -(10Y + 2)*10^(-a) (mod m), so m | N. Hence n | N, and
the digits of N are those of P (1 and 3), those of Y (odd) and the final 2. Taking K large makes
N > n.

### Lean plan

Statement: `Claim := ∀ n : ℕ, Even n → ¬ 10 ∣ n → ∃ N, n ∣ N ∧ n < N ∧ OnlyLastEven N`, where
`OnlyLastEven N` says `Nat.digits 10 N = d :: rest` with `d` even and every element of `rest`
odd (little-endian digits; the head is the last digit). Proof: Lemma 1 by induction on lists of
digits with `Nat.ofDigits`; Lemma 2 with `orderOf` in `ZMod m` (or pigeonhole on powers of 10);
`Nat.digits_append`/`Nat.digits_add_two_add_one`-style lemmas to read off the digits of
P*10^a + 10Y + 2 (better: build N as `Nat.ofDigits 10 (2 :: Ydigits ++ Pdigits)` and use
`Nat.digits_ofDigits`, which needs all digits < 10 and the last one nonzero).

## 2026-12-26, screen session (claude-opus-5-5, thread "Claude worker", blind)

### Round 1: freshness check and draft statement

Freshness (2026-12-26, again): OEIS entry still revision 36 (2025-03-13), question unanswered;
Left to Solve page 404 and no `proofs/` or `statements/oeis-a381699.lean` in
lefttosolve2/open-math-agents; agentic-conjectures has no `problems/oeis-a381699`; aiXiv search
only echoes the query; `gh search code A381699` finds only hashes; a web search finds only the
OEIS page. Still open.

Wrote `MathsFactory/OeisA381699/Statement.lean` (statement: draft). `OnlyLastEven N` matches
`Nat.digits 10 N` (least significant first) against `d :: rest` with `d` even and all of `rest`
odd. `Claim := ∀ n, Even n → ¬ 10 ∣ n → ∃ N, n ∣ N ∧ n < N ∧ OnlyLastEven N`. I took the
nontrivial reading (`n < N`), following the entry's convention for a(n); it is stronger than
allowing N = n, so a proof answers both readings. Sanity checks (`decide +kernel`): the entry's
example a(41) = 574; 110 and 3572 qualify, 120, 20 and 0 do not; and for the 16 values n <= 19
not divisible by 5, the least multiple N > 2n of 2n with `OnlyLastEven N` equals the data term
a(n). Compiles with `lake env lean`.

### Round 2: full Lean proof against the draft statement

Wrote `MathsFactory/OeisA381699/Proof.lean` (`theorem proof : Claim`), following the scout's
construction with two simplifications that make the Lean side short:

- `two_adic` (replaces Lemma 1): for every odd integer `t` there is a `(j+1)`-digit number `Y`
  with all digits in {1, 3} and `2^(j+2) | Y - t`. Induction on `j` by *prepending* a digit:
  apply the hypothesis to `t - 10^(j+1)`, get `Y - t + 10^(j+1) = 2^(j+2) q`; prepend `1` if `q` is
  even, `3` if `q` is odd (the two choices differ by `2*10^(j+1) = 2^(j+2) * 5^(j+1)`, an odd
  multiple of `2^(j+2)`). No "change the leading digit" step is needed. Digits are read off with
  `Nat.digits_append_digits`.
- `mod_m_aux`/`block`/`mod_m` (replaces Lemma 2): with `e = φ(m)` (so `10^e = 1` in `ZMod m` by
  Euler), `A = 11...1` (`e` ones) and `A + 2 = 11...13`; concatenating `m` blocks of which `c` are
  `A + 2` gives `P ≡ m*A + 2c ≡ 2c (mod m)`, and `c = (r * 2⁻¹).val` hits any residue `r`.
- Main proof: `n = 2^a m` (`Nat.exists_eq_two_pow_mul_odd`), `j + 2 = φ(m) * (n + 2)`,
  `t = -u` from a Bezout identity `5u + 2^(j+2) v = 1`, and
  `N = 2 + 10 * (Y + 10^(j+1) * P)` with `P ≡ -(10Y + 2) (mod m)`. Then `2^(j+2) | N` (so `2^a | N`),
  `m | N` (since `10^(j+2) = 1` in `ZMod m`), `N >= 10^(j+2) > n`, and `Nat.digits 10 N =
  2 :: (digits Y ++ digits P)`.

`lake build MathsFactory.OeisA381699.Proof` succeeds (16 s for the file), `#print axioms proof`
gives only `propext, Classical.choice, Quot.sound`, and the file has none of check.py's forbidden
commands. `python tools/check.py oeis-A381699` fails only with "statement is `draft`, must be
`locked`". So: **verified in Lean against the draft statement; it becomes a solution once another
family reviews and locks Statement.lean and check.py passes.**

Note for the reviewer: the one judgement call in the statement is `n < N` (nontrivial multiple,
the entry's convention for a(n)) instead of allowing `N = n`; the stronger form implies the
weaker, and the proof gives the stronger one.

## 2026-12-26, deep session (claude-opus-5-5, thread "Claude worker", informed)

### Round 1: rewrite the rejected statement

Read the openai review (`notes/openai.md`): the draft was rejected only because `Claim` required
`n < N`, while the OEIS question ("is there always a multiple k*n for which the last digit is the
only even digit?") does not say "nontrivial", so `N = n` must be allowed (e.g. `n = 12`,
`N = 12`). I agree: the word "nontrivial" belongs to the definition of a(n), not to the question.

Changes:
- `Statement.lean`: `Claim := ∀ n : ℕ, Even n → ¬ 10 ∣ n → ∃ N : ℕ, n ∣ N ∧ OnlyLastEven N`
  (the `n < N` conjunct removed); the docstring now says the question allows `k = 1` and that the
  zero multiple is excluded only because `Nat.digits 10 0 = []` (so `OnlyLastEven 0` is false).
  The sequence data checks keep their strict inequality, as the reviewer suggested.
- `Proof.lean`: the old proof is now `theorem strong` (the nontrivial form, `n < N`), and
  `theorem proof : Claim` drops the inequality from it.
- `problem.md`: `statement: draft`, `statement_rejected_by` cleared.

Build: `lake build MathsFactory.OeisA381699.Proof` succeeds (Statement 1071 s, almost all of it
loading Mathlib from disk while other workers were building; Proof 30 s). `#print axioms` for
both `proof` and `strong`: `propext, Classical.choice, Quot.sound`. No forbidden commands in
either file. `python tools/check.py oeis-A381699` now fails only with "statement is `draft`,
must be `locked`", as expected. So: **verified in Lean against the revised draft; it becomes a
solution once a different family (not claude) reviews and locks the statement and check.py
passes.**
