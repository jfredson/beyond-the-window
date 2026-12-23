# How to judge and draft an entry of The Horizon

For the agents that judge the research of 2026-12-23 and draft the entries. You did none of the research and wrote none of the tests.

1. Read, in this order: the blind tests for your future (`2026-12-23-the-horizon-four-futures-blind-tests.md`: section 1, then your
   section), the repaired stages (`2026-12-23-the-horizon-stages-repaired.md`, whose wording is the one to print), your research
   file in `docs/research/2026-12-23-horizon-*.md`, and `data/horizons/learning-from-its-own-life.toml`, the model for form and tone.
2. Judge each named case against each numbered condition: met, not met or not shown. Reopen the source for any condition a verdict
   turns on. Apply the test as written. Where a test can be read two ways, take the stricter reading and list the other under
   `limits`. Write the judgment to `docs/research/2026-12-23-horizon-judged-<id>.md`, 900 words at most.
3. Draft `data/horizons/<id>.toml` with every field of the model, and add `order` and `meaning` (the paragraph for your future in
   `data/horizon-ideas.toml`, corrected if the evidence contradicts it). Keep `name`, `future` and `for_the_mind` from that file.
   The first `imagined_by` names John Andrew Fredrickson with `relation = "chose this entry"` and the same source-free form is not
   allowed there, so instead begin with the earlier thinkers, each with a source, and leave John out. The list of candidates came from
   this project's own notes of 2026-11-16, and John chose the four on 2026-12-23; say so in `notes`, which is not shown.
4. Stages: `stages_met` lists every stage met. A power on a say track can be met without the ones before it; if so, say it in `note`.
   Use track keys that name the thing (`seeing`, `knowing`, `staying`, `lasting`) and `say` for the second. `tests` points to the
   blind tests file and its section.
5. `[to_check]` begins with "John has not read or approved the wording.", then anything you could not settle that a person should.

Words. Plain American English for a reader who has never seen the site. Short sentences that keep their joining words. No long
dashes. No first person. The site check refuses these words in text a visitor sees: "reach" (except "reach for"), "wanting",
"weights" (say "trained numbers"), "leaf", "branch", "schema", "protocol", "generation", "context window", and any claim that the site
believes or hopes. No betting language. Dates in running text are written "December 23rd, 2026"; date fields stay year-month-day.
Name a company or model where the fact is about it, and link each named company, person or project at its first mention. Never say
that a machine wants, feels or experiences something, nor that it does not. Never state a fact that is not in an opened source.
A quotation is 25 words at most, exact, checked against the source, and there are at most two in any entry from sources that are
not a developer's own report. A maker's own account is always called that. Judge Anthropic, whose models did this work, at least
as strictly as anyone else. Name no private individual, and give no details of any death.

Finish by running `python3 scripts/horizons.py` until your file has no problem. Edit no file but your two. Commit nothing.
