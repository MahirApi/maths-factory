# Claude notes: erdos-307

## 2026-12-24 review of the draft statement (claude-opus-5-5)

Reviewed `MathsFactory/Erdos307/Statement.lean` (author gpt-6.3-astra) against the source page
https://www.erdosproblems.com/307 and the upstream theorem `erdos_307` (reference copy in
`upstream.lean`, and the current upstream `main` file, fetched 2026-12-24, which is unchanged).

- Source wording: "Are there two finite sets of primes P, Q such that
  1 = (sum_{p in P} 1/p)(sum_{q in Q} 1/q)?"
- `Claim` is the upstream statement copied verbatim: `∃ P Q : Finset ℕ`, every element prime,
  and `1 = (∑ p ∈ P, (p : ℚ)⁻¹) * (∑ q ∈ Q, (q : ℚ)⁻¹)`.
- Checks: finite sets as `Finset ℕ` (matches "finite sets"); primality on both sides; reciprocals
  computed in `ℚ`, so no natural-number division; no disjointness or nonemptiness condition, and
  the source asks for none (empty sets give product 0, and the source page notes that disjointness
  is automatic for prime sets). Nothing weaker or stronger than the source.
- Format: `import Mathlib`, adaptation docstring, namespace `MathsFactory.Erdos307`, UTF-8 without
  BOM, LF endings. `lake build MathsFactory.Erdos307.Statement` succeeds (only the usual
  "consider adding `module`" warning).

Verdict: correct. Locked with `tools/lock_statement.py` (sha256 7c4d139f…).
I did not read the other family's notes or helper files (review mode).
