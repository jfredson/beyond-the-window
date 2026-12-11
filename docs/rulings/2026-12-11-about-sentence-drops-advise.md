# Ruling: the About page's sentence on sources no longer names people who advise the research group

Ruled by John on 2026-12-11, in conversation with the session that ran the pre-promotion check.
**Decided by: mixed** (the session recommended the change, and John approved it). Written by
Claude (Opus 5.5), an AI model.

## How it came up

The About page's part on where the sources come from says how many items under the second caution
come from Eleos AI Research, a research group that studies AI welfare, "from its head, or from
people who advise it, work for it, or have written a report with its head". By John's ruling of
2026-11-21 (`docs/rulings/2026-11-21-four-second-caution-sources-are-added.md`) that sentence keeps
its words, so any change to them is his.

On 2026-12-11 the group's team page was found to list no advisors any more
(`docs/verify-list.md`, entry 24). The two people the site had called advisors, David Chalmers and
Jeff Sebo, also wrote the 2024 report "Taking AI Welfare Seriously"
(https://arxiv.org/abs/2411.00986) with the group's head. So the advisor tie added no one to the
count, and the word could no longer be checked on the group's own page.

## What was put to him

The session recommended dropping "advise" so that the sentence reads "from its head, or from people
who work for it or have written a report with its head". It said the figure does not move and the
build's guard is not affected. Its confidence was fairly high, because the change is small and
alters no meaning. The strongest alternative was to keep the tie in a dated form ("people who were
listed as its advisors in November 2026"), which shows how close they are, at the cost of a dated
clause in a summary sentence for a tie that adds no one to the count.

## His words

"Go, drop \"advise\""

## What changed

- The sentence on the About page, as above. The rest of John's ruling of 2026-11-21 stands: the
  sentence keeps its new words, its figures follow the records, and the build stops when the group
  is no longer the largest single source under the second caution.
- The code comments beside the sentence (`site/src/pages/about.astro`) and beside the matching rule
  (`scripts/compute.py`).
- On the entry about a retired model staying open, the note on the paper "AI Death" said neither
  author "advises that group, works for it or wrote a report with its head". It now names only the
  two ties the About page counts. This was the session's own change, made to match the new
  sentence.
