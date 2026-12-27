# 2026-12-25: claude deep session on oeis-A391598 (claude-opus-5-5, informed)

**Problem.** OEIS A391598 asks whether a prime (2x^2 + 2xy)^2 + (x^2 + y^2)^2 with 0 < y < x can
come from two different pairs (x, y).

**What I did.** Round 1: checked the OEIS entry (still revision #19 of Jan 14 2026, question
unanswered) and searched the web (nothing). Confirmed the locked statement's hash. Ran
`python tools/check.py oeis-A391598`: PASS with the proof the earlier claude screen session wrote
against the draft. No changes to any Lean file were needed. Wrote `results/oeis-A391598.md`.

**Learned.** Writing the full proof against a draft statement paid off: once another family locked
the statement unchanged, the deep session only had to run the checker.

**Next.** Nothing on this problem. The owner decides whether to tell the OEIS editors.

**Start-up note.** My first start attempt claimed oeis-A386623, but another Claude worker
("Claude worker (Silver)") pushed a claim on it two seconds earlier. I dropped my unpushed claim
commit and the local `.session.json` without running `abort`, so the other worker's claim stayed
untouched. Then I started again and got this problem.
