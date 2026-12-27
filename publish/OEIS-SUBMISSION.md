# Submitting the five proofs to the OEIS

This guide is for the owner. The public package is the
repo [yigitefeoktar/lean-verified-conjectures](https://github.com/yigitefeoktar/lean-verified-conjectures).

## The rules that apply

OEIS policy [Use of AI for OEIS Submissions](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions),
approved 5 December 2026:

- A human submits and is responsible for correctness. You must understand what you submit. An
  AI tool can't be listed as an author or co-author.
- For an AI-assisted proof of an existing conjecture, make a minimal change. Leave the original
  "Empirically …" or "It appears that …" line intact, and add `[Proved in <Author> (2026). - ~~~~]`
  to it. `~~~~` becomes your OEIS signature. Also add one Links entry pointing to the proof. The
  proof must include formal verification (Lean qualifies).
- Comment text and replies to editors in the pink boxes must be your own words, not AI text.
- Bulk or serial submissions from an automated process need permission first.
- If an AI-assisted contribution later turns out wrong, all your contributions can be reverted.
  That is why every claim here is Lean-checked, and each formal statement was reviewed by a
  second model against the OEIS wording.

## Before the first submission

1. **Publish the package.** Done on 2026-12-24 (public repo above).
2. **Read each proof document** in the public repo's `proofs/` folder until you're comfortable explaining it.
   From easiest to hardest: A394343, A383776, A387911, A375485, A377464.
3. **Submit one first.** Start with A394343, the easiest to explain. In its pink box, mention in
   your own words that you have four more proofs of the same kind, and ask whether the editors are
   happy to receive them. That covers the serial-submission rule. Wait for their answer before
   submitting the rest.

To edit an entry: log in at oeis.org, open the entry, click **edit**, make the two changes below,
then click "These changes are ready for review by an OEIS Editor".

## The edits

For each entry, add the bracket to the end of the quoted line (keep the line itself as it is)
and add the Links line. The bracket and link title follow the policy's own template. Retype them
and adjust the wording so they're yours.

### A394343 (COMMENTS)

- Line: `Empirically every term k > 5 also satisfies k == 2 (mod 6) (checked to 10000).`
- Append: ` [Proved in Oktar (2026). - ~~~~]`
- Links: `Yigit Efe Oktar, <a href="https://github.com/yigitefeoktar/lean-verified-conjectures/blob/main/proofs/A394343.md">Proof that every term k > 5 is congruent to 2 mod 6, with Lean 4 verification</a>, 2026.`

### A375485 (FORMULA)

- Line: `Empirically, if 2^k <= n < 2^(k+1) then a(n) + a(A054429(n)) only depends on k.`
- Append: ` [Proved in Oktar (2026). - ~~~~]`
- Optional single-line comment (the policy allows one if it helps):
  `For 2^k <= n < 2^(k+1), a(n) + a(A054429(n)) = 2*(A000720(2^(k+1)-1) - A000720(2^k-1)) + A000720(2^k-1).`
  This is the explicit value 2P + Q from the proof. P is the number of primes in [2^k, 2^(k+1))
  and Q the number of primes below 2^k. Check it against the proof yourself before adding it.
- Links: `Yigit Efe Oktar, <a href="https://github.com/yigitefeoktar/lean-verified-conjectures/blob/main/proofs/A375485.md">Proof that a(n) + a(A054429(n)) depends only on the binary length of n, with Lean 4 verification</a>, 2026.`

### A377464 (COMMENTS)

- Line: `Empirically, a(A075930(n)) == 1 (mod 2).`
- Append: ` [Proved in Oktar (2026). - ~~~~]`
- Links: `Yigit Efe Oktar, <a href="https://github.com/yigitefeoktar/lean-verified-conjectures/blob/main/proofs/A377464.md">Proof that a(A075930(n)) is odd, with Lean 4 verification</a>, 2026.`

### A383776 (COMMENTS)

- Line: the comment starting `It appears that for n >= 2 a(n-2) is the number of lattice points …`
- Append, at the end of that comment's first sentence or at the end of the line:
  ` [Proved in Oktar (2026). - ~~~~]`
- Links: `Yigit Efe Oktar, <a href="https://github.com/yigitefeoktar/lean-verified-conjectures/blob/main/proofs/A383776.md">Proof of the lattice point interpretation, with Lean 4 verification</a>, 2026.`

### A387911 (COMMENTS)

- Line: `It appears that for n > 1 the number of n-digit terms is A229127(n).`
- Append: ` [Proved in Oktar (2026). - ~~~~]`
- Links: `Yigit Efe Oktar, <a href="https://github.com/yigitefeoktar/lean-verified-conjectures/blob/main/proofs/A387911.md">Proof that the number of n-digit terms is 9*10^(n-1) - 9^n, with Lean 4 verification</a>, 2026.`

## Facts you may want for the pink-box note

Write the note yourself. Things worth saying:

- the proof is formally verified in Lean 4 with Mathlib (link to the package)
- the proof was found with AI assistance (GPT and Claude models), and you have read and
  understood it
- the formal statement was checked against the entry's definitions and first terms

## Status

| Entry | Proof checked in Lean | Submitted | Accepted |
| :--- | :--- | :--- | :--- |
| A394343 | yes | | |
| A375485 | yes | | |
| A377464 | yes | | |
| A383776 | yes | | |
| A387911 | yes | | |
