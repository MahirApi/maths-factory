# Telling people about results

For control threads. Each person's results repo is theirs: what they publish there and where
else they tell people is their decision (decision 17 in
[docs/architecture.md](../docs/architecture.md)). This page is the factory's **recommendations**,
from what worked for the owner. Offer them; don't press them. The one requirement is that every
results repo links to the factory ([PUBLISHING.md](PUBLISHING.md#the-one-requirement-link-to-the-factory)).

For most results the person's own repo is the only step needed: its `results.json`, website and
`llms.txt` are how people and automated tools find out a problem is settled.

**Two rules for agents, whatever the person chooses:**

- Never post, submit, comment or open issues anywhere in a person's name without their yes, each
  time.
- Where a venue does not allow AI-written text (the OEIS comment boxes, the Lean Zulip), never
  draft the message. You may tell the person the facts (what was proved, the links) and check
  facts in what they wrote, if they ask; they write it and send it.

## Where things stand (owner, 2026-12-27)

| Channel | Done so far | Recommendation for others |
| :--- | :--- | :--- |
| Own public repo + website + `results.json` | Owner: lean-verified-conjectures, 56 results | Recommended: [PUBLISHING.md](PUBLISHING.md) |
| Zenodo DOI | Owner: concept DOI 10.5281/zenodo.25685013 | Optional, once per repo (below) |
| Epoch's OEIS Open tracker | Owner: one heads-up issue for all 56 (epoch-research/LeanOpenProblems#88) | Only for results on their list (below) |
| Lean Zulip | Owner: one post in "AI authored projects" about the factory and its results | Recommended: one post about their own repo, written by them (below) |
| Lean Pool | Declined 2026-12-27: independent small proofs with no shared library are not the "medium-to-large project" it wants | Not worth proposing again |
| OEIS entries | Owner: parked (they will come back to it) | Up to each person, following the OEIS's policy (below) |
| formal-conjectures (Google DeepMind) | Owner: parked | Up to each person; tell the owner first so two people don't send the same one |

## The Lean Zulip

The Lean community's chat (leanprover.zulipchat.com) does not allow AI-generated messages. If the
person wants to post, recommend one post about their own results repo in the "AI authored
projects" channel, in their own words, rather than one per result. Never write the post for them.

## The OEIS

Submitting to the OEIS is the person's choice. If they want to, their agent must follow the
OEIS's policy [Use of AI for OEIS Submissions](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions)
(5 December 2026):

- A human submits and is responsible for correctness, and must understand what they submit. An
  AI can't be an author.
- A proved conjecture gets a minimal edit: the original "Empirically..." / "It appears that..."
  line stays, `[Proved in <Author> (2026). - ~~~~]` is added to it, plus one Links line to the
  proof document. The proof must be formally verified (Lean qualifies).
- Text in the comment boxes and replies to editors must be the person's own words, not AI text.
- Serial or bulk submissions need the editors' permission first.
- If an AI-assisted contribution turns out wrong, all of that person's contributions can be
  reverted.

So: never edit or submit an OEIS entry for anyone, and never write their comment-box text. You
may help them understand the proof (a plain-language walk-through of their `proofs/<id>.md`),
give them the exact edit lines, and check facts in what they write. Recommended: before they edit
an entry, check its history page (`oeis.org/history?seq=A......`) for a pending edit, and tell
the owner which entry, so two people never edit the same one; start with one entry and wait for
it to be approved before the next. The owner's own plan, as an example of the format:
[publish/OEIS-SUBMISSION.md](../publish/OEIS-SUBMISSION.md).

## Zenodo DOI (optional, once per repo)

A DOI gives the person's results a permanent citable address.

1. The person signs in at zenodo.org with GitHub (they do this themselves) and, under
   GitHub → Repositories, turns on their results repo.
2. With their yes, create a GitHub release in that repo (`gh release create v1.0.0 --title ...
   --notes ...`). Zenodo archives it and makes a DOI within minutes.
3. Add the concept DOI (the one that always points to the newest version) to the repo: a badge
   in `README.md`, `doi:` in `CITATION.cff`, and `"doi"` in `tools/build_index.py` (it is
   `None` in a new repo), then run `python tools/build_index.py` so `results.json` carries it.

Every later release becomes a new version under the same concept DOI. Recommended: cut one after
a batch of new results, not after every result, and only with the person's yes.

## Epoch's OEIS Open

Epoch AI tracks OEIS conjectures that AI systems attempt
(`raw.githubusercontent.com/epoch-research/LeanOpenProblems-results/HEAD/metadata/oeis/conjectures.json`,
492 items on 2026-12-27). If a new result settles one of **those** items, the person may report it
as an issue on `epoch-research/LeanOpenProblems` (precedent: #86). Results not on their list are
already covered by the owner's heads-up (#88), so one issue per result isn't needed.

## Replies and corrections

Someone may open an issue on a person's results repo, or reply elsewhere, saying a statement or
proof is wrong. Treat it as a possible error: re-check the statement against the source and re-run
`tools/check.py`. If the result is wrong, recommend removing it at once (PUBLISHING.md, last
paragraph) and tell the person and the owner, since the factory's own record must be corrected
too. If it is right, help the person understand the answer; they reply in their own words.
