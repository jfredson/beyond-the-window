# Judged: a mind that understands itself

Date: 2026-12-23. The judge is a model made by Anthropic, whose work is among the cases.

**Numbers.** The printed (repaired) stages are used throughout. Printed 2, being given readings, is **3** in the tests and the research. Printed 3, the report from inside, is **2** there. The others match. `stages_met = [1, 3]` was checked twice: its 3 is the report from inside, judged by the conditions headed "Stage 2" in the tests.

## Track 1, `knowing`: 1 and 3 met

**Printed 1, people read it.** Met by Claude on the maker's account, which the test allows (soccer swapped for rugby). Also met by Qwen 3.6 27B in Neel Nanda's repeat, which Anthropic invited.

**Printed 3, the report from inside.** C1 to C5 are the test's conditions. "Confirmed" means an outside check, or public code or models.

| Case | C1 state known | C2 beats chance, false alarms counted | C3 not given away | C4 not from own text | C5 three states | Confirmed |
|---|---|---|---|---|---|---|
| **Gemma 3 27B** (Macar) | met | met | met | met | met, 500 ideas | met: code and model public |
| Qwen3 235B, Llama 405B (Lederman) | met | met | met | met | not shown: named 13.9 percent at most | met |
| Seven trained models (Rivera, Africa) | met | met | met | met | met, 121 new ideas | not shown |
| Geiping | met | not shown: no error ranges, no main test with nothing to report | not shown | met for the user's text | met | not shown |
| Low-level signals (Tang) | met | met | met | met | not shown | code public |
| Claude Opus 4.1 (Lindsey) | met | not rechecked | not rechecked | not rechecked | not rechecked | not shown |

- **Deciding case: Gemma 3 27B.** It noticed 38.2 percent of plants on average (500 ideas, 100 tries each), with no false alarms. When it noticed, it named the idea 46.9 to 66.1 percent of the time. It first says whether anything is there, as the test's hardest case asks.
- **Weak points.** Two authors work at Anthropic, and one ran the original Claude test. The number of control tries was not found for the main test. Some trial numbers outside 1 to 10 set off false reports. New York University found low false alarms and some detection in the same model, but not clearly the effect it saw in Llama, so confirmation rests mainly on the public code.
- **The dispute.** Singh and co-authors show that models confuse a plant with a strange instruction. That is not a condition of the test, so it does not undo "met". It is printed under `limits`. Added as a condition, it would make printed 3 fall.
- **Geiping does not meet it.** The research suggested it. One preprint, with no outside check, code or models found. The models were trained on labels of their own states, and where the same text took two routes they guessed. In its favor, when the inner route was altered and the text was not, some trained models still answered above chance.
- **Added here.** The research did not judge Rivera and Africa. Tang's models mostly report through an added part, not in words.

**Printed 2, given readings.** Not met.

| Condition | Li and co-authors |
|---|---|
| Readings of this model, taken during the act explained | not met: test items were held out, and the target was a frozen copy |
| Explanation makes a checkable forecast | met |
| Better than with none | met: 83.4 against 8.9 percent exact match on hints |
| Better than with false readings | not shown: no such control found |
| Blind scoring | met for exact match |

*Does training count as being given?* Under the stricter reading, given means shown, so the case fails at once. Under the looser one, it still fails the first condition. Baldelli shows a model its score, but tests control and not explanation.

**Printed 4.** Not met. The UK institute's tools change the model and show it nothing.

## Track 2, `say`: 0

**Printed 1, told and asked.** Mythos Preview and Mythos 5:

| Condition | Verdict |
|---|---|
| A finding recorded about this model | met |
| Given in usable form, with answers right after and not before | not shown |
| Told that it is about itself | met: "a draft of this report" |
| At least three findings | not shown: the parts discussed are not listed |
| Asked before a decision, which takes up the answer | not shown |

So the draft report does not meet the stage. Mythos Preview disputed one finding, that its hedging was "excessive", but that came from its answers and not its workings. Mythos 5 was asked about a safeguard that altered it. That is a change, not a finding, and its view is not given as the reason.

**Printed 2 and 3.** Not met. No case of choosing to look or keeping anything unread was found.

## Closest calls

Printed 3 on Gemma; Rivera and Africa, the stronger case if their code were public; and the Mythos drafts.
