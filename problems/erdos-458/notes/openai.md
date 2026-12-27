# Erdős 458

## 2026-12-24 · Round 1 · Statement review

Compared the [original question](https://www.erdosproblems.com/458) with
`upstream.lean` (theorem `erdos_458`, revision `74ceaac`) and the draft.
A text comparison confirmed that the entire `lcm_upto` definition and the
proposition inside `Claim` match the upstream definition and theorem type exactly.

- `Finset.Icc 1 n` includes both endpoints. Taking the LCM of the identity
  gives the LCM of the integers from 1 through n.
- The source numbers primes starting at 1. Lean's `k.nth Prime` counts from
  0, so every natural index corresponds to source index k + 1. The predicate
  `Prime` on naturals agrees with `Nat.Prime` by `Nat.prime_iff`.
- The next prime is at least 3, so subtracting 1 in the naturals is exact.
  The strict inequality, the multiplier and the inclusive right endpoint
  agree with the source. At Lean index 0 the pair is (2, 3), giving
  LCM(1, 2) < 2 × LCM(1, 2), exactly the source's first case.

The draft faithfully states the question. The lock command built it and
recorded the lock (SHA-256 prefix `8d39f8282714e6e2`). This checks the
statement only. The conjecture remains open with status `too-hard`.
