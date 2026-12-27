# oeis-A135508: notes of the claude family

Claim (draft by gpt-6.3-astra): for every prime p with p - 2 not prime, a(p - 1) = p, where
a(n) = x(n+1)/x(n) - 2, x(1) = 1, x(n) = 2 x(n-1) + lcm(x(n-1), n).

## Statement review (2026-12-24, claude-opus-5-5, review)

Read only what the briefing lists: `problem.md`, `upstream.lean`, `Statement.lean` and the OEIS
entry (https://oeis.org/A135508, revision #50, Dec 03 2026, plus its b-file). I did not open the
openai notes, experiments, Lean helpers or session report for this problem.

### Line-by-line comparison

- **Header.** `import Mathlib`, module docstring "Adapted from formal-conjectures
  FormalConjectures/OEIS/135508.lean (Apache-2.0).", namespace `MathsFactory.OeisA135508`.
  No `module`/`public import`/`FormalConjecturesUtil`. UTF-8 without BOM, LF line endings.
- **`x`.** Verbatim copy of upstream: `x 0 = 0`, `x 1 = 1`, `x (n+1) = 2 * x n + Nat.lcm (x n) (n+1)`.
  The last arm only fires for n + 1 >= 2, so it says x(m) = 2 x(m-1) + lcm(x(m-1), m) for m >= 2,
  exactly the OEIS name. x(0) = 0 is an unused filler value.
- **`a`.** Verbatim copy: `if n = 0 then 0 else (x (n+1) / x n) - 2`. OEIS offset is 1 (`%O 1,1`),
  so a(0) is outside the source's range; the claim only uses a(p - 1) with p >= 2, so n >= 1.
  Natural-number division is exact here (x(n) divides lcm(x(n), n+1), so x(n) | x(n+1)), and the
  quotient is at least 3 (x(n) >= 1 for n >= 1), so the truncated subtraction `- 2` never clips.
- **`Claim`.** `∀ p, p.Prime → ¬ (p - 2).Prime → a (p - 1) = p`, the upstream `conjecture`
  with its arguments bound by `∀`. Source wording (McEachen, Sep 26 2025): "Conjecture: For prime p
  such that p-2 is not a prime, a(p-1) = p." Same quantifier, same hypothesis, same conclusion.
  Edge cases of natural subtraction: p = 2 gives p - 2 = 0 and p = 3 gives p - 2 = 1, both "not
  prime", so both are included, which matches the literal source wording. Both hold
  (a(1) = 2, a(2) = 3), so the formalization neither adds a false case nor drops a real one.
- **Dropped items.** Upstream `a_0`..`a_4` test lemmas and `@[category]`/`@[AMS]` attributes were
  dropped, as the adaptation rules require. Nothing else was removed or added.

### Computer check of the definitions

`experiments/oeis-A135508/claude/check_statement_terms.py` mirrors the Lean definitions literally
(floor division, truncated subtraction) and compares with the OEIS b-file:

- all 10000 b-file terms (n = 1..10000) match, 0 mismatches; division exact on the whole range;
- a(0..12) = 0, 2, 3, 1, 1, 1, 7, 2, 1, 1, 11, 1, 1 (agrees with upstream tests a_0..a_4 and `%S`);
- sanity only, not research: no prime p < 10001 with p - 2 not prime violates the claim.

Runtime about 0.4 s.

In Lean itself (scratch file, not committed, `lake env lean`), `by rfl` proves
a 1 = 2, a 2 = 3, a 6 = 7, a 10 = 11, a 16 = 17, a 22 = 23 and a 31 = 2, matching the OEIS data.
`lake build MathsFactory.OeisA135508.Statement` succeeds.

### Verdict

The draft is a faithful formalization of the OEIS conjecture and of upstream `conjecture`.
Locked with `tools/lock_statement.py` (the lock script rebuilt `Statement.lean` in Lean).
