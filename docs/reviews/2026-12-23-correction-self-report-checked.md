# Proposed correction: outside repeats of the test in `self-report-checked`

Date: 2026-12-23. Status: applied. John gave his go on 2026-12-23 ("Yes, publish it"). The words were corrected that day after a check by a different session, and then applied, with Shiller's review added as a source and the 20 percent wording also mended in that source's summary. The proposal was written by a model made by Anthropic, whose study the entry describes.

## What is wrong

`data/entries/self-report-checked.toml` says that no repeat of Anthropic's test by an outside group was found. Outside groups have repeated the basic result on open models made by other companies. Outside work on open models dates from late 2025, including a paper by Hahami and others (2025-12-13), before the entry was set on 2026-11-17, so the search behind it missed them. No outside check on Claude itself was found, and the entry should go on saying so.

## The sources, each opened on 2026-12-23

| Source | Date | What it shows |
|---|---|---|
| [Lederman and Mahowald](https://arxiv.org/abs/2603.05414), University of Texas at Austin | 2026-03-05, version 2 of 2026-04-07 | "We broadly replicate" the detection result on Qwen3 235B and Llama 3.1 405B. At the best layer, 53.9 and 31.7 percent of planted ideas were noticed, with no false alarms in 30 and 50 control tries. The right idea was named at most 13.9 percent of the time. |
| [Pearson-Vogel and others](https://arxiv.org/abs/2602.20031), Charles University (summary and introduction read) | 2026-02-23, version 3 of 2026-11-07 | Extends the result to Qwen2.5 Coder 32B. The model mostly denies the planted idea in its answers, while its inner layers carry a signal of it. |
| [Singh, Linzen and Ravfogel](https://arxiv.org/abs/2605.26242), New York University | 2026-05-25, version 2 of 2026-08-21 | Reproduces the pattern in Llama 3.1 70B and Qwen3 32B, and not in Qwen2.5 72B. The models could not reliably tell a planted idea from a strange instruction in the text. |
| [Shiller](https://www.lesswrong.com/posts/2fW9SL6d7xiabFumR/llm-introspection-where-are-we-now), first on the Eleos AI Research blog | 2026-12-04 | Reviews the repeats, and finds that the public evidence does not yet show that models look inward. Says the likeliest candidates can't be tested outside the companies that make them. |

[Macar and others](https://arxiv.org/abs/2603.21396) (2026-03-22) also found the effect in open models, but two of its authors work at Anthropic, so it is not counted here as an outside repeat.

## Edit 1, needed: the detail under `[state]`

Old words:

> No repeat of it by an outside group was found.

New words:

> [Outside groups](https://arxiv.org/abs/2603.05414) have since found the same basic effect in open models made by other companies. Those models often could not name what had been planted, and [researchers dispute](https://arxiv.org/abs/2605.26242) what the effect shows. No repeat of the test on Anthropic's own models by an outside group was found.

## Edit 2, needed: the second item under `limits`

Old words:

> Whether any outside group has repeated the result, or whether later models do better.

New words:

> Whether the result on this developer's own models would hold if someone outside tested them, or whether its later models do better.

## Edit 3, needed: the third item under `limits`

Old words:

> An outside safety researcher's reading of this study. One search found none.

New words: none. Remove the item. The New York University paper and Shiller's review are both outside readings of the study.

## Edit 4, needed: what the 20 percent counts

Old words:

> The developer's account of the study says its best model noticed a planted concept about 20 percent of the time.

New words:

> The developer's account of the study says its best model noticed a planted concept and named it correctly about 20 percent of the time.

## Sources to add

```toml
[[sources]]
key = "outside-repeat"
label = "A University of Texas study that repeats the test on two open models"
publisher = "arXiv"
url = "https://arxiv.org/abs/2603.05414"
published = "2026-03-05"
opened = 2026-12-23
read = "part"
note = "By Harvey Lederman and Kyle Mahowald. Read in its second version, dated April 7th, 2026."

[[sources]]
key = "reality-check"
label = "A New York University study that repeats the test and disputes what it shows"
publisher = "arXiv"
url = "https://arxiv.org/abs/2605.26242"
published = "2026-05-25"
opened = 2026-12-23
read = "part"
note = "By Shashwat Singh, Tal Linzen and Shauli Ravfogel. Read in its second version, dated August 21st, 2026."
```

A dated `[[history]]` row should record the old and new words, as the other entries do.

Also add Shiller's review (2026-12-04), which edit 3 leans on.

## Does it change a count or a status?

- **Count: no.** The entry sits beside the List (`beside = true`), and entries there are never counted. The headline number stays as it is. All four edits were tried on a copy of the records: the check gives the same number (6), the same 24 records and the same 29 acts. Only the dates `computed_on` and `last_read` in `data/headline.json` move, so `scripts/compute.py` has to be run after the edit.
- **Status: not by the needed edits.** Edits 1 to 3 leave the status line, `set_on` and `progress_kind` alone. Edit 4 changes one evidence sentence.
- **One question for a person.** `settled_by` says a study by someone other than the model's maker "would settle a stronger version". The outside studies are of that kind. Whether the open models they tested are "leading" models, as the test requires, has not been ruled.
- **Not proposed.** The dated acts and the table of developers need no change, because none of these groups is a developer the record covers.
