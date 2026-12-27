# Result: n(n+1) is even (example)

**Statement.** For every natural number n, n × (n + 1) is even.

**Idea.** One of two consecutive numbers is even, so their product is even.

**Lean.** [`MathsFactory/ExampleEvenProduct/Proof.lean`](../MathsFactory/ExampleEvenProduct/Proof.lean)
uses Mathlib's `Nat.even_mul_succ_self`.

**Verification.** `python tools/check.py example-even-product` -> PASS (axioms: propext, Classical.choice, Quot.sound).

This is the template result, not a research result.
