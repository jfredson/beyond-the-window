# Check of "A mind that understands itself" and of the correction to the live entry on checked self-reports

Date: 2026-12-23. By an independent checker that wrote none of it. The checker is a model made by Anthropic, whose work is judged here, so a person or a model with no tie to Anthropic should look again at the first ruling. The stage verdicts were reached before the project's own judgment file was opened. Stage numbers are the printed ones: 2 is being given readings, 3 is the report from inside.

## Result

- **One verdict should change.** The third stage, "It reports something true about its own inner state that it could not have got from outside", should read "not shown" for Gemma 3, and not "met". The other verdicts stand.
- **The claim as printed is not fair.** A careful outside specialist would accept "notices some planted ideas under one wording of the question". They would not accept "often name it", or leaving out that the same model claimed a planted idea in 48.5 percent of trials where only the text was strange.
- **The correction is right in substance and needed.** Two of its own sentences need changing. The count does not change.

## Stages

### The third stage, on Gemma 3

| Condition in the test | Ruling | Why |
|---|---|---|
| 1. The state is known independently | Met | The researchers planted it. |
| 2. Right more often than chance, with false alarms counted on trials with nothing to report | **Not shown** | Under the main wording: 38.2 percent noticed, no false alarms. In three of the seven wordings, false claims were as common as true ones or more so (Macar, Figure 2, read off the chart). In the New York test of the same model, 10.9 percent of real plants were claimed, and 48.5 percent of trials with strange text and no plant (Singh, Figure 7). |
| 3. Nothing it was given reveals the state | Met | The prompt says a plant is possible, and not whether there is one. The New York critics agree the test needs inside access. |
| 4. Not worked out from its own output | Met for noticing, not shown for naming | It answers whether anything is there first. The planted pattern stays on while it answers, and the authors say that naming the idea this way is "unsurprising". |
| 5. At least three states | Met for noticing | 242 of the 500 ideas were noticed at least 32 percent of the time. |
| Confirmed by outsiders or public code | Met | The code and model are public. The outside check found a much lower rate. |

**Why condition 2 decides.** A trial with strange text and no plant is a trial with nothing planted. The test can also be read as asking only for ordinary messages, and on that reading the stage is met. The drafting brief says the stricter reading decides. This is a judgment, and the other reading is defensible.

**The other two worries do not decide it.** A 38 percent rate is no bar, because the test asks for better than chance. Two of the six authors (Emmanuel Ameisen and Jack Lindsey) are listed at Anthropic and two in its fellows program. That is a reason to say so, which the page does, and not a reason to fail the result.

**If John keeps "met",** the line under the track should read: "Asked in one particular way, it can sometimes notice an idea planted inside it, but it also claims one when the message is only strange". The standing should stay "met in research only, and what it shows is disputed", and fault 2's figures still have to go in.

### The other stages

| Stage | Ruling |
|---|---|
| First track, 1: people read it | Met. The swap of soccer for rugby changed the report as forecast. A maker's account is allowed here. |
| First track, 2: given readings | Not met. Li's models were trained on other examples, and no false readings were tried. |
| First track, 4: looks for itself | Not met. |
| Second track, 1 to 3 | Not met or not shown, as the page says. |

**Where this differs from the project's own judgment.** That file holds the Texas models back on condition 5 because they named few ideas, but lets Gemma through on noticing. The same rule should apply to both. It also leaves out the 48.5 percent, and never judges Hahami's study, which was in the research.

## Faults in the entry, most serious first

Every replacement below was tried together on a copy of the records, and `scripts/horizons.py` found no problem.

### 1. The third stage should read "not shown", not "met"

The drafting brief says that where a test can be read two ways, the stricter reading decides and the other goes under `limits`. This entry does the reverse, and says so itself ("Read that way, no system found meets the third stage"). The condition-by-condition ruling is above. If John keeps "met", use the fallback wording under fault 2.

Old words:

```
stages_met = [1, 3]
stage = 3
standing = "met in research only, and what it shows is disputed"
narrow_or_general = "narrow: noticing and naming an idea that researchers planted"
```

New words:

```
stages_met = [1]
stage = 1
standing = "shown in research"
narrow_or_general = "narrow: small parts of a few models"
```

Old words:

```
The first and third stages are met, by different models. The second is not. A model can report on itself without ever being shown a reading, so every stage met is marked.
```

New words:

```
Only the first stage is met. The third is the closest: some models notice when an idea has been planted inside them, but the one tested most fully also claimed a planted idea when it had only been given strange text.
```

Old words:

```
still_running = "The model and the code for the test are public, so others can repeat it."
```

New words:

```
still_running = "yes"
```

Old words:

```
words = "It can notice an idea planted inside it, and often name it"
```

New words:

```
words = "People can read parts of it, and it has not been shown to see them itself"
```

Old words:

```
source = "macar"
set_on
```

New words:

```
source = "nanda-comment"
set_on
```

Old words:

```
In research, some models notice when an idea has been planted inside them, and can sometimes name it. None found can say why it thought something and be shown to be right by looking inside.
```

New words:

```
People can read parts of some models' workings. In some tests, a model notices when an idea has been planted inside it, but it has not been shown to tell that apart from a strange message. None found can say why it thought something and be shown to be right by looking inside.
```

Old words:

```
This entry applies its test as written, and the test asks for a true report with no false alarms when nothing was planted. Critics ask for more: that the model can tell a change to its insides from a strange message. The models tested for that could not. Read that way, no system found meets the third stage.
```

New words:

```
This entry counts it as a false alarm when a model says an idea was planted and it had only been given strange text. The models tested for that raised many such false alarms. If only ordinary messages are used to count false alarms, Google's Gemma 3 meets the third stage.
```

Source: Drafting brief, step 2; blind tests, section 3, "Stage 2", condition 2; [Singh and others](https://arxiv.org/abs/2605.26242), Figure 7.

### 2. The page leaves out the most damaging result for its deciding case

The page says the New York team "found few false alarms with the same model and some true reports". The same figure shows that Gemma 3 claimed a planted idea in 48.5 percent of trials where nothing was planted and the text was strange, against 10.9 percent of trials where an idea really was planted. The page also says "named the right idea about half the time or more" without giving the overall rate: about one plant in five was both noticed and named (read off the chart in Macar's Figure 4, about 22 percent). Naming is weak evidence in any case, because Macar's own paper says it is "unsurprising" that a planted idea comes out as a word.

Old words:

```
Researchers added the inner pattern for an idea, such as bread, to [Gemma 3](https://deepmind.google/models/gemma/), an open model made by [Google](https://ai.google/). Then they asked whether it noticed anything. Across 500 ideas it noticed 38 percent of the time on average, with no false alarms in the main test. When it noticed, it named the right idea about half the time or more. Two of the authors work at [Anthropic](https://www.anthropic.com/), and one of them ran the first test of this kind, on Claude. A [separate team](https://arxiv.org/abs/2605.26242) at New York University also found few false alarms with the same model and some true reports, though weaker ones than in another model. That team argues this is a sense that something is odd, and not a look inside. No system found meets the second stage or the fourth.
```

New words:

```
Anthropic changed a pattern inside a Claude model, and what the model said about its own thinking changed to match. A team led by [Neel Nanda](https://www.neelnanda.io/) found a weaker effect of the same kind in an open model. The third stage is the closest one not met. Researchers planted ideas inside [Gemma 3](https://deepmind.google/models/gemma/), an open model made by [Google](https://ai.google/), and [it noticed 38 percent of them](https://arxiv.org/abs/2603.21396), with no false alarms on ordinary messages. Two of the authors work at [Anthropic](https://www.anthropic.com/). A [separate team](https://arxiv.org/abs/2605.26242) at New York University got a lower rate from the same model, 11 percent. When nothing was planted but the message itself was strange, the model still claimed a planted idea 48 percent of the time. No system found meets the second, third or fourth stage.
```

Source: [Singh and others](https://arxiv.org/abs/2605.26242), Figure 7, page 31; [Macar and others](https://arxiv.org/abs/2603.21396), section 2, Figure 4, B.4.

### 3. With the third stage gone, Gemma 3 needs its own item under `found`

Add it before the University of Texas item. The words also correct the limit on question wording. Macar's Figure 2 shows that in three of seven wordings Gemma made false claims at least as often as true ones, that in one of the three it claimed a planted idea every time, and that a fourth wording got almost no reports. "Some wordings of the question set off false reports" is too mild. The paper also says that "Trial 30" alone "reliably triggers" a false report. The number of tries with nothing planted is not in the paper, but the default setting in its public code is 500.

Old words:

```
[[tracks.found]]
system = "Qwen 3 and Llama 3.1, tested at the University of Texas at Austin"
reading = "Third stage: noticing shown, naming weak."
```

New words:

```
[[tracks.found]]
system = "Gemma 3"
reading = "Third stage not shown. The closest found."
detail = "Across 500 planted ideas it noticed 38 percent, and it both noticed and named about one in five. It raised no false alarms with the main wording of the question. In three of the seven wordings tried, it claimed a planted idea at least as often when there was none. The authors argue that the noticing comes from real machinery inside the model, and not from a general pull toward saying yes. The model and the code are public."
source = "macar"

[[tracks.found]]
system = "Qwen 3 and Llama 3.1, tested at the University of Texas at Austin"
reading = "Third stage not shown. Noticing was shown on ordinary messages, and naming was weak."
```

Old words:

```
How many times the third-stage model was tested with nothing planted. The part of the paper that was read gives a rate of zero false alarms and no count for the main test. It also says that some wordings of the question set off false reports.
```

New words:

```
How many times Gemma 3 was tested with nothing planted. The paper gives a rate of zero false alarms for the main wording and no count. The public code is set to 500 by default.
```

Source: [Macar and others](https://arxiv.org/abs/2603.21396), Figure 2 and B.3; [public code](https://github.com/safety-research/introspection-mechanisms), `02b_run_500_concepts.py`.

### 4. Neel Nanda no longer works at Google DeepMind

His own site says: "From Feb 2023 to Dec 2026 I worked at Google DeepMind", and that he "recently resigned". The page gives his old job in the present tense in two places. It also says "He repeated", when the comment credits two scholars, and it leaves out his caution about the tests that failed.

Old words:

```
[Neel Nanda](https://www.neelnanda.io/), of [Google DeepMind](https://deepmind.google/), repeated the main claims on [Qwen](https://qwen.ai/) 3.6, an open model. He found a weak but positive effect on what the model reported. The tests on poetry and arithmetic did not repeat.
```

New words:

```
[Neel Nanda](https://www.neelnanda.io/), then at [Google DeepMind](https://deepmind.google/), and two scholars he supervised repeated some of the tests on [Qwen](https://qwen.ai/) 3.6, an open model, after Anthropic invited his comments. They found a weak but positive effect on what the model reported. The tests on poetry and arithmetic did not repeat, which he says may be due to their own error or a weaker model.
```

Old words:

```
role = "Leads language model interpretability at Google DeepMind, and wrote this in a personal capacity"
```

New words:

```
role = "Ran a team at Google DeepMind that reads the workings of models, until December 2026; he wrote this in a personal capacity"
```

Source: [neelnanda.io](https://www.neelnanda.io/); [invited comments](https://www-cdn.anthropic.com/files/4zrzovbb/website/cc4be2488d65e54a6ed06492f8968398ddc18ebe.pdf), pages 44 to 47.

### 5. Easier on Anthropic: the safeguard paragraph leaves out the distress and the remaining concerns

The report says early prototypes "led to apparent distress in deployed Claude Mythos 5 instances", and that the model "still expresses some concerns" about the replacement. The page gives only the good news.

Old words:

```
It says the central concerns were resolved before launch, and that the safeguard was later replaced by one the model prefers. It does not say the model's view was the reason.
```

New words:

```
It says that early versions led to apparent distress in copies of the model in use, that the model's central concerns were resolved by launch, and that the safeguard was later replaced by one the model prefers but still has some concerns about. It does not say the model's view was the reason.
```

Source: [Claude Fable 5 and Mythos 5 report](https://www-cdn.anthropic.com/2f9323abbcc4abe219577539efe19a623c9ca2bd/Claude%20Fable%205%20%26%20Claude%20Mythos%205%20System%20Card.pdf), page 250.

### 6. Easier on Anthropic: Ethan Perez leads a team there, and the page does not say so

The page lists him only at New York University, with the stake "Work on the questions the paper raises".

Old words:

```
stake = "Work on the questions the paper raises"
```

New words:

```
stake = "Ethan Perez now leads a team at Anthropic, and Robert Long now leads Eleos AI Research; both work on the questions the paper raises"
```

Source: [Ethan Perez's site](https://ethanperez.net/) ("I lead the alignment team at Anthropic"); [Eleos AI Research](https://eleosai.org/about/), and the live entry for Robert Long.

### 7. The UK AI Security Institute item leaves out its main result on this subject

The page says "The tools change the model and do not show it anything." The same post tested whether the models could tell which change had been applied, with the changed text hidden. The larger model scored 14.3 points above the same test with the trace of the change erased, where guessing gives 10 percent. This bears on the third stage and comes from a body outside the makers. It does not meet the stage, because no trials with nothing applied were scored. The post also calls itself work from "a hackathon", so "report" is too grand.

Old words:

```
gave two models 40 tools that alter their own activity. The tools change the model and do not show it anything.
```

New words:

```
gave two models 40 tools that alter their own activity. The tools do not show the model anything. In a separate test, the models had to pick which change had been applied from ten choices, with no changed text to go by. The larger one did better than guessing, by about 14 points in every 100. The authors say most of the work was done in two or three days and may be rough.
```

Old words:

```
label = "The UK AI Security Institute's report on models that can alter themselves"
```

New words:

```
label = "A post by a UK AI Security Institute team on models that can alter themselves"
```

Source: [The post](https://www.lesswrong.com/posts/cNDJuXNZ8MrkPZNzj/machinic-psychopharmacology-do-llms-self-medicate-3), opening note, "RQ2" and Figure 11.

### 8. A strong outside result was found in the research and then dropped

[Hahami and others](https://arxiv.org/abs/2512.12411) is in the research file but not in the judgment or the entry. It cuts both ways, and is the clearest evidence that something real is there. Add it after the Texas item, with a source block.

Old words:

```
[[tracks.found]]
system = "Seven open models trained to notice"
```

New words:

```
[[tracks.found]]
system = "Llama 3.1 8B, asked where the change was"
reading = "Third stage not shown, because no count of false alarms was found for this task."
detail = "A team at Harvard and the University of Chicago found that this small model's yes-or-no answers were explained by a general push toward yes. But when asked which of ten sentences had been changed inside it, the model was right up to 88 percent of the time, against 10 percent by guessing."
source = "hahami"

[[tracks.found]]
system = "Seven open models trained to notice"
```

Old words:

```
[[sources]]
key = "steering-awareness"
```

New words:

```
[[sources]]
key = "hahami"
label = "A study of what one small model can tell about changes made inside it"
publisher = "arXiv"
url = "https://arxiv.org/abs/2512.12411"
published = "2025-12-13"
opened = 2026-12-23
read = "abstract"
from_maker = false
note = "Read in its second version, dated March 1st, 2026."

[[sources]]
key = "steering-awareness"
```

Source: [Hahami and others](https://arxiv.org/abs/2512.12411), summary and introduction.

### 9. Derek Shiller's conclusion is softened

He goes further than the page says: "we do not have strong evidence that models can recognize when concepts have been injected". He doubts the noticing, and not only the naming. The stake line is a guess about his motives with no source.

Old words:

```
Noticing a planted idea has been repeated on several open models, but naming the idea is harder for them than expected. He finds that the public evidence does not yet show that models look inward, and that the likeliest candidates can't be tested from outside the companies that make them.
```

New words:

```
He repeated the planted-idea test on many open models, and finds no strong evidence that they recognize a planted idea at all. In his tests, planting an idea also made a model likelier to say yes to other questions about having a mind. He says the likeliest candidates can't be tested from outside the companies that make them.
```

Old words:

```
role = "Researcher on AI consciousness; his review first ran on the blog of Eleos AI Research"
stake = "A positive finding would raise the importance of his field, so he argues against that interest"
```

New words:

```
role = "Senior researcher at Eleos AI Research, where his review first ran"
stake = "Works in the field he criticizes"
```

Source: [Shiller](https://www.lesswrong.com/posts/2fW9SL6d7xiabFumR/llm-introspection-where-are-we-now), introduction and Figure 7; [Eleos team](https://eleosai.org/about/).

### 10. Two different measures are set side by side

The 20 percent for Claude Opus 4.1 counts ideas both noticed and correctly named, less false alarms. The 38, 54 and 32 percent for the open models count noticing alone. As written, Claude looks weaker than it was. The live entry has the same looseness ("noticed a planted concept about 20 percent of the time").

Old words:

```
Anthropic says the model noticed a planted idea about 20 percent of the time at the best setting.
```

New words:

```
Anthropic says the model noticed a planted idea and named it correctly about 20 percent of the time at the best setting. The figures above for noticing alone are not on the same scale.
```

Source: [Anthropic's page](https://www.anthropic.com/research/introspection), chart caption; Shiller, Figure 1 caption.

### 11. The interviews item misses a sign that readings were discussed

The Mythos 5 report says the model "highlighted Anthropic's interpretability work on its internals" in the interviews. The verdict stays "not shown", but the page should say this. "Six interviews" and "three copies of each" are right.

Old words:

```
The reports do not say that those readings were discussed, or that the model knew something afterward that it did not know before.
```

New words:

```
In its interviews, Mythos 5 pointed to Anthropic's work on reading its workings. The reports do not say which findings were discussed, or that the model knew something afterward that it did not know before.
```

Source: Mythos 5 report, page 228.

### 12. The safety-filter sentence misstates what is passed on

The page says the readings "go to a separate check". The source says a suspicious exchange is passed to a stronger check, and that the first check covers all traffic.

Old words:

```
Anthropic says that readings of Claude's activity help to screen its traffic for misuse, and that they go to a separate check.
```

New words:

```
Anthropic describes a system in which readings of Claude's activity screen every exchange for misuse, and pass suspicious ones to a stronger check.
```

Source: [Anthropic's page](https://www.anthropic.com/research/next-generation-constitutional-classifiers).

### 13. The McCarthy link does not open

The secure address gives a certificate error, so a visitor's browser will show a warning. Another Stanford address has the paper with the same quotation, and opens cleanly. The quotation is exact.

Old words:

```
url = "https://jmc.stanford.edu/articles/consciousness/consciousness.pdf"
```

New words:

```
url = "https://www-formal.stanford.edu/jmc/consciousness.pdf"
```

Source: Both addresses tried on 2026-12-23.

### 14. Small faults of fact and wording

In Chiang's story the tool is a periscope made of prisms, not mirrors. The opening paragraph says recording is "the difference" from people, but people's brains can be recorded too.

Old words:

```
A mechanical being that builds a set of mirrors and takes
```

New words:

```
A mechanical being that builds a periscope to see the back of its own head, and takes
```

Old words:

```
The difference is that a machine's workings can be recorded, and people have begun to read parts of them.
```

New words:

```
One difference is that a machine's workings can be recorded in full, and people have begun to read parts of them.
```

Source: [Exhalation](https://www.lightspeedmagazine.com/fiction/exhalation/).

### 15. The checking note is out of date after these changes

Old words:

```
The third stage of the first track is marked met on a planted-idea test, over the objection of several researchers. Someone with no tie to Anthropic should apply the test again, because two authors of the deciding study work there.
```

New words:

```
Whether the third stage of the first track is met turns on whether a strange message counts as a trial with nothing planted. This entry says it does. Someone with no tie to Anthropic should apply the test again.
```

Source: Follows from fault 1.

## The correction to the live entry

**Is the live sentence wrong?** Yes. "No repeat of it by an outside group was found" reports a search, but repeats existed before the entry was set on 2026-11-17, so a visitor is misled.

**Edit 1: right, with one change.** "No outside check on Anthropic's own models was found" is too wide. The same entry says an outside group evaluated one of those models. The new sentences also carry no links.

Old words (the proposal's):

```
Outside groups have since found the same basic effect in open models made by other companies. Those models often could not name what had been planted, and researchers dispute what the effect shows. No outside check on Anthropic's own models was found.
```

New words:

```
[Outside groups](https://arxiv.org/abs/2603.05414) have since found the same basic effect in open models made by other companies. Those models often could not name what had been planted, and [researchers dispute](https://arxiv.org/abs/2605.26242) what the effect shows. No repeat of the test on Anthropic's own models by an outside group was found.
```

**Edit 2: right.** **Edit 3: right,** but the reason given leans on Shiller's review, so add it as a source beside the two proposed. **Edit 4: leave it out.** The status line's source is Anthropic's page, which does not show the repeats.

**One statement in the proposal's reasoning is wrong.** The first outside repeats did not come in February and March 2026.

Old words:

```
The first two of these papers date from February and March 2026, before the entry was set on 2026-11-17, so the search behind it missed them.
```

New words:

```
Outside work on open models dates from late 2025, including a paper by Hahami and others (2025-12-13), before the entry was set on 2026-11-17, so the search behind it missed them.
```

Source: [Hahami and others](https://arxiv.org/abs/2512.12411); the reference list of [Macar and others](https://arxiv.org/abs/2603.21396) also names posts of November and December 2025, which were not opened.

**A second fault on the live entry, not in the proposal.** The 20 percent counts ideas noticed and correctly named. In the evidence item:

Old words:

```
The developer's account of the study says its best model noticed a planted concept about 20 percent of the time.
```

New words:

```
The developer's account of the study says its best model noticed a planted concept and named it correctly about 20 percent of the time.
```

Source: [Anthropic's page](https://www.anthropic.com/research/introspection), chart caption.

**Does the count change?** No. Edits 1 to 3 were made on a copy, with the wording above for edit 1, and `scripts/compute.py` gave the same 6, the same 24 records and the same 29 acts.

## Was anything further along missed?

Four searches found nothing that meets the second or fourth stage. They turned up Hahami's study, which the research had and the entry dropped (fault 8).

## Checked and found right

The Turing and McCarthy quotations; the "robust evidence" quotation (footnote, page 194); "If anything is ever learned about what I am, tell me." (page 230) and the 99 percent (page 222); the figures for Texas (53.9, 31.7, 13.9 percent; 30 and 50 tries), the seven trained models (95.5, 71.2), Geiping (62 to 72 against 19), the refusal change (10.8 to 63.8, and 0 to 7.3), the monitor study (100, 27, 4) and the tool study (35 and 7); the choices on page 211; and the first and latest dates of the twelve arXiv papers the entry cites.

## Not checked

- Chart figures without printed numbers (Macar, Figures 2 and 4) were read by eye.
- No code was run, and the count of 500 tries with nothing planted is a default setting, not a reported number.
- Most papers were searched for the cited passages and not read whole. The original sentence in Shiller's review is long, and only part of it is quoted above.
- Whether public code exists for Geiping or for the seven trained models was checked only in the papers' own text, which names none.
- Alan Turing's post at Manchester and John McCarthy's stake were not checked against a source.
