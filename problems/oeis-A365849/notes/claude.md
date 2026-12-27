# oeis-A365849: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A365849 (Marius A. Burtea, Oct 2023), 0 references. Name:
"Triangular numbers that are the product of two distinct prime numbers of the form 4*k + 3."
Data: 21, 253, 1081, 13861, 34453, 64261, 73153, 114481, ... Comments: "Intersection of
A068443 and A016105.", "Subsequence of A156592.", and:

> "Apparently, a(n) == 1 (mod 36) for n >= 2. - _Hugo Pfoertner_, Nov 03 2023"

a(1) = 21 = 3 * 7, and 21 == 21 (mod 36), which is why the remark starts at n = 2.

**Freshness (2026-12-26).** The OEIS JSON (revision 14, last changed 2023-11-18) has the
remark with no proof. Not in Left to Solve's `statements/` tree (full listing, 58,738 files),
Epoch's LeanOpenProblems OEIS list, agentic-conjectures, or the (truncated) TrureTuring tree.
aiXiv search: only the 5 echoes of the query (no hit). Not in the A-number lists of
arXiv:2410.07237, arXiv:2607.24832 or arXiv:2608.11941. Web searches (general and
github.com) found only the OEIS page.

**Probe.** [probe.py](../../../experiments/oeis-A365849/claude/probe.py), about 3 s. All
triangular numbers T(m) with m <= 10^6 (T up to 5 * 10^11) were factored with a sieve: 2190
terms, the first 28 match the data, every term is p(2p+1) with p == 3 (mod 4), and every
term except 21 has p == 11 (mod 12) and is == 1 (mod 36).

### Answer: true (informal proof, complete)

Let T = m(m+1)/2 = pq with p < q primes, both == 3 (mod 4). Then m(m+1) = 2pq.

1. **Shape.** m and m+1 are coprime, and their product is 2pq, so one of them is even and
   the four factors 2, p, q split between them. Neither can be 1 (m >= 2 since T >= 21), and
   neither can be 2 (then the other is pq, not adjacent to 2), nor can one be 2pq. So one is p
   or q and the other is 2 times the remaining prime: {m, m+1} = {r, 2s} with {r, s} = {p, q},
   so r = 2s +- 1.
   - r = 2s - 1: r == 2*3 - 1 = 5 == 1 (mod 4), impossible.
   - r = 2s + 1: fine, r == 7 == 3 (mod 4).
   So T = s(2s+1) with s and 2s+1 both prime and == 3 (mod 4) (s = p, 2s + 1 = q).
2. **Mod 3.** If s = 3 then T = 21 = a(1). Otherwise s is not 3, and s == 1 (mod 3) would
   make 3 | 2s + 1, so 2s + 1 = 3 and s = 1, not prime. Hence s == 2 (mod 3), and with
   s == 3 (mod 4), s == 11 (mod 12).
3. **Mod 36.** s mod 36 is 11, 23 or 35, and 2s + 1 mod 36 is then 23, 11 or 35:
   11 * 23 = 253 = 7*36 + 1, 23 * 11 = 253, 35 * 35 = 1225 = 34*36 + 1. So T == 1 (mod 36).

So every term other than 21 is == 1 (mod 36). (Terms are listed in increasing order and 21 is
the smallest, so "n >= 2" means "every term except 21".)

### Notes for the Statement.lean writer

- The membership predicate, literally: `IsTerm t := (∃ m, t = m * (m + 1) / 2) ∧ ∃ p q,
  p.Prime ∧ q.Prime ∧ p ≠ q ∧ p % 4 = 3 ∧ q % 4 = 3 ∧ t = p * q`.
- Claim without indexing: `∀ t, IsTerm t → t ≠ 21 → t % 36 = 1`. Equivalent to the remark
  because 21 is the least term (a(1) = 21). Optionally also state `IsTerm 21`, and check
  `IsTerm 253`, `IsTerm 1081` with `decide`/`norm_num` against the data.
- Proof plan: from `2 * t = m * (m + 1)` and `t = p * q`, use `Nat.Coprime m (m+1)` and
  prime divisibility (`p ∣ m ∨ p ∣ m + 1`, same for q) to reach the case split; then
  `omega`/`decide` on residues mod 36 (or `Nat.ModEq` arithmetic on `s % 36`).

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness re-check and Statement.lean draft

**Freshness (2026-12-26, again).** OEIS JSON: still revision 14 (2023-11-18), the comment
still says "Apparently", no proof or formula added. Left to Solve: `statements/` and `proofs/`
files for oeis-a365849 both 404 on the GitHub API, and lefttosolve.com/p/oeis-a365849 is a
404. Web searches ("A365849", and the problem's wording with "proof") return only the OEIS page
and unrelated sequences. Still open as far as we can tell.

**Statement.** Wrote `MathsFactory/OeisA365849/Statement.lean` (draft, builds in ~25 s):
- `IsTerm t := (∃ m, t = m * (m + 1) / 2) ∧ ∃ p q, p.Prime ∧ q.Prime ∧ p ≠ q ∧ p % 4 = 3 ∧
  q % 4 = 3 ∧ t = p * q`, the OEIS name word for word.
- `Claim := ∀ t, IsTerm t → t ≠ 21 → t % 36 = 1`.
- Checks: `IsTerm` holds for the first five data terms (21, 253, 1081, 13861, 34453, with
  explicit m, p, q), and every term is `≥ 21`, so 21 = a(1) and "n >= 2" means "t ≠ 21".
- Why not `Nat.nth`: whether the sequence is infinite is open (it is the infinitude of primes
  p == 11 (mod 12) with 2p + 1 prime, a Sophie Germain-type question). A `Nat.nth` claim would
  turn a finite sequence's junk values `0` into counterexamples. The membership form covers
  exactly the terms that exist, which is what the remark is about.

### Round 2: complete Lean proof against the draft statement

`MathsFactory/OeisA365849/Proof.lean` proves `theorem proof : Claim`. It builds (`lake build
MathsFactory.OeisA365849.Proof`, ~25 s), and `#print axioms` shows only `propext`,
`Classical.choice`, `Quot.sound`. `python tools/check.py oeis-A365849` stops at "statement is
`draft`, must be `locked`", as expected: another family must review and lock the statement.
Once it is locked unchanged, the check should pass with this proof as is.

Structure (same as the informal proof above):
- `mixed_case`: `p ∣ m`, `q ∣ m + 1`, `m (m + 1) = 2pq` give `m = pa`, `m + 1 = qb`, `ab = 2`;
  `a = 1` means `p + 1 = 2q`, impossible mod 4 (`omega`); `a = 2` gives `q = 2p + 1`.
- `shape`: each prime divides `m` or `m + 1`; both dividing the same one forces `pq ≤ m` or
  `pq ≤ m + 1`, which contradicts `m (m + 1) = 2pq` with `pq ≥ 9` (`nlinarith`). The two mixed
  cases give `q = 2p + 1` or `p = 2q + 1`.
- `mod36`: for `s` prime, `s ≡ 3 (mod 4)`, `2s + 1` prime, `s (2s + 1) ≠ 21`: `s ≡ 0 (mod 3)`
  forces `s = 3` (the excluded 21), `s ≡ 1 (mod 3)` forces `2s + 1 = 3`; so `s = 12k + 11` and
  `s (2s + 1) = 36 (8k² + 15k + 7) + 1`.
- `proof`: `m (m + 1)` is even (`Nat.even_mul_succ_self`), so `m (m + 1) = 2pq`; apply `shape`,
  then `mod36`.
