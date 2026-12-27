# Lean tips for Maths Factory

## Commands

```
lake build MathsFactory.<LeanName>.Statement     # check a statement compiles
lake build MathsFactory.<LeanName>.Proof         # build a proof
python tools/check.py <id>                       # the official verification
lake env lean path/to/Scratch.lean               # quick experiments in a scratch file
```

The project pins Lean `v4.38.0-rc2` and the matching Mathlib tag (see `lean-toolchain` and
`lakefile.toml`). Mathlib's compiled files are in `.lake/` (several GB, not committed).
On a fresh clone run `lake exe cache get` before building.

## File layout for a problem

```lean
-- MathsFactory/<LeanName>/Statement.lean
import Mathlib
/-! Adapted from formal-conjectures FormalConjectures/OEIS/63880.lean (Apache-2.0). -/
namespace MathsFactory.<LeanName>
-- definitions copied from upstream ...
def Claim : Prop := ...
end MathsFactory.<LeanName>
```

```lean
-- MathsFactory/<LeanName>/Proof.lean
import MathsFactory.<LeanName>.Statement
namespace MathsFactory.<LeanName>
theorem proof : Claim := by
  ...
end MathsFactory.<LeanName>
```

A disproof is `theorem proof : ¬ Claim`. An answer problem is `theorem proof : Claim 1234`
with `answer: 1234` in problem.md.

See `problems/example-even-product` and `MathsFactory/ExampleEvenProduct/` for a complete,
verified example.

## Practical advice

- Windows: save files as UTF-8 **without BOM**. A BOM shows up as `expected token` at 1:0.
- Search Mathlib before proving something yourself: `exact?`, `apply?`, `simp?`, `aesop`,
  `omega` (linear integer arithmetic), `decide` (small finite checks), `norm_num`
  (numerals, including primality of moderate numbers), `positivity`, `nlinarith`, `ring`, `field_simp`.
- Use `exact?` only while exploring. It can be slow, so replace it with the found term.
- Finite computations: `decide` works for small ranges. For larger ones, prove a
  reflection lemma or split ranges. `native_decide` is **not** allowed.
- Keep helper lemmas in separate files (`MathsFactory/<LeanName>/Lemmas.lean`) imported by Proof.lean.
- Natural-number subtraction truncates (`2 - 5 = 0`) and division floors. Check that
  statements and lemmas handle this correctly.
- If a build is slow, look for a heavy `simp` or `decide` and give it explicit lemmas.
- Primes: `norm_num` proves `Nat.Prime n` by trial division and fails on 9-digit primes with
  "(kernel) deep recursion detected". Use Mathlib's `primality` tactic instead (Lucas
  certificates checked in the kernel; allowed by `tools/check.py`), e.g.
  `theorem h : Nat.Prime 601380779 := by primality` (used in `MathsFactory/OeisA230032/Proof.lean`).
- `σ` (`ArithmeticFunction.sigma`) is scoped notation (`open scoped ArithmeticFunction.sigma`);
  writing `ArithmeticFunction.sigma 1 n` avoids the question.
- Large numerals (40+ digits, e.g. an explicit counterexample `def N : ℕ := ...`): `rw`, `norm_num`
  or `▸` on a goal where such a constant appears inside arithmetic (`2 * c`, `2 * N - 1 + 2`) can
  hang for good, because Lean may compare those terms by unfolding the literal. Do the rewriting in
  generic lemmas over variables and plug the constants in only at the end; prove `c = 2 * d` by
  `norm_num [c, d]` and `Nat.Coprime k c` by `show Nat.gcd k c = 1; unfold c; rfl` (fast). See
  `MathsFactory/OeisA362334/ClaudeDisproof.lean`. Also run only one `lean` process at a time on
  this PC: two or more in parallel run out of memory and everything slows to a crawl.
