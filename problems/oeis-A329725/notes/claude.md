# oeis-A329725: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (Joshua Oliver, Nov 2019, unchanged since) still says
"a(10n+1)-a(10n-1)=1 for all positive integer n (conjectured)". Robert Israel's formula
a(n) = Sum_{k=2..n} (-1)^(n-k) A063543(k) is there, but no proof of the comment. Left to Solve
has no page (https://lefttosolve.com/p/oeis-a329725, 404); the current TrureTuring tree
(69 files) has nothing for it; aiXiv search for "A329725" finds nothing.

Probe: [probe.py](../../../experiments/oeis-A329725/claude/probe.py) checks all
10n+1 <= 10^6 + 1 (1 s) and the first 47 terms against the OEIS data. No failure.

### Complete informal proof

Write P(m) for the product of the nonzero decimal digits of m. For n >= 1 the recurrence
applies at 10n and at 10n+1 (both are >= 2):

    a(10n+1) = (10n+1) - P(10n+1) - a(10n)
    a(10n)   = 10n     - P(10n)   - a(10n-1)

so a(10n+1) - a(10n-1) = 1 - P(10n+1) + P(10n). The digits of 10n are the digits of n
followed by 0, and those of 10n+1 are the digits of n followed by 1; neither extra digit
changes the product of the nonzero digits, so P(10n) = P(10n+1) = P(n). Hence the difference
is 1. (Only a(1) = 0 is needed as the base; nothing else about a is used.)

### Notes for the Statement.lean writer

- `def P (n : ℕ) : ℕ := ((Nat.digits 10 n).filter (· ≠ 0)).prod`
- `a : ℕ → ℤ` with `a 0 = 0` (unused junk), `a 1 = 0`, `a (n+2) = (n+2) - P (n+2) - a (n+1)`.
  Check with `decide`/`norm_num` examples: a(10) = 9, a(20) = 17, a(27) = -1.
- `def Claim : Prop := ∀ n : ℕ, 1 ≤ n → a (10*n+1) - a (10*n-1) = 1`
- Lean proof: `Nat.digits_add_two_add_one` / `Nat.digits_def'` give
  `Nat.digits 10 (10*n + d) = d :: Nat.digits 10 n` for n ≥ 1, d < 10; then the filter drops
  the 0 and the product absorbs the 1.

## 2026-12-26, screen session (claude-opus-5-5, blind): already solved

Freshness check, round 1. **Result: already proved in Lean elsewhere, so the session stops.**

- OEIS https://oeis.org/A329725: unchanged since Nov 29 2019 (`%I #43`), still says
  "(conjectured)". One link (b-file), no references.
- **Left to Solve https://lefttosolve.com/p/oeis-a329725 now exists (HTTP 200).** The scout probe
  earlier today got a 404 for the same URL, but the page's history says the problem has been in
  its catalogue since 26 Nov 2026. The 404 was probably transient or a fetch error.
  - Lean statement (`statements/oeis-a329725.lean` in
    https://github.com/lefttosolve2/open-math-agents, read with `gh api`) uses exactly the
    definitions planned above: `p n = ((Nat.digits 10 n).filter (· ≠ 0)).prod`, `a : ℕ → ℤ`,
    `a 0 = 0`, `a 1 = 0`, `a (n+2) = (n+2) - p (n+2) - a (n+1)`, and
    `theorem main : ∀ n : ℕ, 1 ≤ n → a (10 * n + 1) - a (10 * n - 1) = 1`.
  - Proof (`proofs/oeis-a329725.lean`, 4 tactic lines: `rintro (_|m) h; omega;
    simp [a, p, mul_add, Nat.add_mod, Nat.add_div]; ring`), merged in
    https://github.com/lefttosolve2/open-math-agents/pull/21997 on 2026-11-28 (agent claude-code,
    model claude-fable-5-2). Its PR text gives the same two-step unfolding argument as above.
  - The site's review (2026-11-28) says "The statement is faithful, but it follows from the
    definition", and labels the entry "Proof of a mis-stated version" / "The problem itself is not
    solved". That label is their category for a trivial consequence of the definitions. It is
    not an error in the formal statement: the definitions match the OEIS entry (signed values,
    offset 1). Mathematically the OEIS comment is settled, with a public, machine-checked proof
    that predates this session by four weeks.
- agentic-conjectures (`problems/oeis-a329725`): 404. Web search ("A329725" ... proof): only the
  OEIS entry.

Decision: `already-solved` per AGENTS.md (the freshness rule says stop). No Statement.lean was
written, since a proof here would only duplicate the Left to Solve one. Lesson for scouts: when the Left
to Solve page 404s, also check its Lean files directly with
`gh api repos/lefttosolve2/open-math-agents/contents/statements/oeis-a<number>.lean`.
