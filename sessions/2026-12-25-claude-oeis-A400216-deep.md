# Deep session: oeis-A400216, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, deep session (informed), two rounds. Campaign
`2026-12-23-weekly-burn`, thread "Claude worker".

**Problem.** OEIS A400216, A400217 and A400218 (Peter Kagey, Sep 2026) list the scaled x-, y-
and z-coordinates of the vertices of a Boerdijk-Coxeter helix. Each entry gives a generating
function marked "(conjectured)". Our blind screen drafted the statement and a full Lean proof
through a rational screw motion, and gpt-6.2-sol locked the statement.

## Rounds

1. **Freshness check.** The OEIS entries are unchanged (revisions #18, #7, #6, all g.f.s still
   "(conjectured)"). But [Left to Solve](https://lefttosolve.com/p/oeis-a400216) has Lean proofs
   of all three g.f.s, first committed on 2026-11-28
   ([statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a400216.lean),
   [proof](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a400216.lean),
   and the same for a400217 and a400218). Their g.f. identities match ours. Their definition
   takes a shortcut: the next vertex is twice the centroid of the shared face minus the old
   vertex. That holds because the tetrahedra are regular, and their docstring justifies it
   informally. Ours uses the literal mirror reflection and derives the shortcut in Lean.
2. **Local check.** `python tools/check.py oeis-A400216` printed `PASS: Lean verified -> solved`
   against the locked statement. Ours is a second, independent proof from a slightly more
   literal definition, not a new result.

## Status

Outcome `already-solved`, status `promising` -> `already-solved`, following the A399793 and
A394431 precedent. There is no `results/` write-up.

## Lessons and next steps

* As with A399793, the scout and blind screen didn't search Left to Solve, although
  `docs/problem-selection.md` says to. The research-loop freshness check in `AGENTS.md` doesn't
  name Left to Solve or TrureTuring. Adding them there may be worth it, but that is the owner's
  decision.
* A quick scan found proof files on Left to Solve for nine other queued `promising` problems:
  A330590, A338198, A367175, A370261, A377278, A378145, A378277, A384233, A401248. A file may
  cover a different conjecture from the same entry, so each needs a check. The next session on
  any of them should start with `https://lefttosolve.com/p/oeis-a<number>`.
