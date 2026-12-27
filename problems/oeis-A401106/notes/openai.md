# OEIS A401106 review notes

## 2026-12-26, round 1

Compared the draft by `claude-opus-5-5` with the original question and the problem description. The source asks for a partner for every odd composite integer greater than one. Over the natural numbers, the draft defines this exactly as odd, greater than one, and nonprime. The existential quantifier gives an odd composite partner distinct from the input and a natural exponent for their sum. Exponent zero cannot satisfy the equality because both summands exceed one. The claim uses direct addition and introduces no subtraction or division. [OEIS A401106](https://oeis.org/A401106)

The sequence starts at index zero. Its counting comment specifies positive scaling exponents, and its worked example includes unscaled pairs with exponent zero. The source question defines its pairs directly by their sum, so the scaling discrepancy has no effect on the claim. The draft's last example block describes four scaled pairs in the worked example, which has three. The three scaled pairs displayed in Lean and the two unscaled pairs displayed there are correct. [OEIS A401106 worked example](https://oeis.org/A401106)

The statement and its examples built successfully. The lock command recorded hash prefix `f7a2b80dbff12fc0`.

The source lookup also surfaced a December 2026 note that reports an affirmative answer to the same question. The review covered statement fidelity. Confirm the prior result before pursuing new research. [Odd composite partners at powers of two](https://aixiv.online/abs/2612.02337)
