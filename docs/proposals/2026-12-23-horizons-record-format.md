# The record format for a Horizons entry

**2026-12-23. The design it follows is ruled (`docs/rulings/2026-12-23-the-horizons-design-goes-ahead.md`). The details here are PROPOSED, and nothing is built.** Written by Claude (Opus 5.6), an AI model. The worked example is
`2026-12-23-horizons-first-entry-draft.toml`, and the reasons are in `2026-12-23-horizons-review.md`.

Each entry is one TOML file, the form the List already uses. It would live in `data/horizons/`, a folder the
script that counts the List never opens.

## What an entry holds, in the order a reader would meet it

| Part | What it says | Must it be filled? |
|---|---|---|
| `future` | The imagined future, in one plain sentence | Yes |
| `kind_of_mind` | What the mind would be: a trained model, a character across versions, one conversation, or open | Yes |
| `imagined_by` | Who, on what date, their role and any stake, and their words if they are public (25 words at most) | At least one person |
| `image_from` | **Addition 1.** The stories, thinkers or common pictures behind the entry, what each gave it, and whether the work was read or only described | At least one |
| `story_may_hide` | **Addition 2.** What that picture may be hiding, in a few sentences | Yes |
| `admission` | **Addition 3.** The three questions below, and the two rules a session can check | Every answer |
| `opens` | What it would open for the mind, always beginning "If", and what it would open either way | Both |
| `tracks` | How far it has got, one or more tracks, each with stages and tests | At least one |
| `wants` | The four kinds of evidence, in the ruled order, each with a finding, "none found" or "not searched" | All four |
| `cautions` | The three ruled headings, in the ruled order, each with a source | All three |
| `objections` | People who disagree, in their own words, with a plain account of each | At least one before publishing |
| `list_links` | List entries on nearby ground | If there are any |
| `sources`, `limits`, `to_check` | As on the List, and what nobody has confirmed | Yes |

**The three questions asked before an entry is admitted**, from the addendum:

1. Does it still make sense for a mind with no single body, many copies, or no unbroken memory?
2. Would we still care if the mind were not likeable?
3. What would a good version look like that no story has shown us?

An answer of "no" does not shut an entry out. It is shown, because it tells the reader how much of the future is
borrowed from a human life.

## How a stage works

- Each track names the furthest stage **found**, never "the furthest anyone has got", unless a general search was made.
- Each stage carries four plain facts: whether it rests on the maker's word or an outside check, whether the system is
  narrow or general, whether it still runs, and the date it was set.
- `found` lists the near cases and why each fell short, so a reader can argue with the reading.
- **A stage can go down.** The old reading stays in the file with its date and the reason it changed.
- Tests are written by a session that has not seen the evidence. A change to a test after the evidence is seen is
  marked as one.
- A track says whether its stages are an order or separate powers, and lists every stage met (`stages_met`), because
  neither track in the first entry is a ladder.
- Tracks are never combined into one figure. Learning more is not having more say.

## What the checks would refuse

1. Any Horizons file in `data/entries/`, or any change to the List's count when a Horizons file is added or removed.
2. An entry with no person under `imagined_by`, or a quotation longer than 25 words or with no opened source.
3. `depends_on_no_refusal = true`. This is the one firm limit on what gets in.
4. A missing answer to an admission question, a missing caution, or a caution with no source.
5. The four kinds of evidence out of order or added together.
6. A story credited without saying whether it was read.
7. A stage with no test, no source or no date.
8. Usefulness to people given as a reason for including the entry. A script cannot judge this, so it is a line on the
   reviewer's checklist.
9. A public page while `to_check` still has anything in it.

The site's wording rules apply too, with one change: these pages may name a system, as the List's entry pages do.

## Rejected futures

One file, `data/horizons-rejected.toml`, with four fields for each: the future in one sentence, who proposed it, the date,
and the reason it was not admitted. It is shown on the same page as the entries.
