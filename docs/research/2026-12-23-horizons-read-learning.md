> **Working notes, 2026-12-23: how systems learn, the second reading.** Written by a separate session of an AI model (Claude, Opus 5.6), kept
> word for word below the line. Where a reading and a search disagree, the reading opened the source again and is
> the one the draft entry uses. File names such as `blind2/new-tests.md` mean
> `docs/proposals/2026-12-23-horizons-blind-stage-tests-second.md`.

---

# Independent reading: track one, how it learns, stages 1 to 5

Date: 2026-12-23. Tests: `blind2/new-tests.md`. The evidence notes in `search-learning.md` were used as a list of candidates and links. I opened the sources named below myself. Pages were read in the parts that bear on the conditions, not always in full. Nothing here says that a machine wants or feels anything, or that it does not.

**The result in short**

- **Stage 1: met**, in regular use (ChatGPT memory, Claude memory).
- **Stage 2: met**, in regular use (Cursor's Tab; Microsoft's Decision Service), on the makers' accounts.
- **Stage 3: no candidate meets it on the strict reading.** The closest is Microsoft's Decision Service, which misses only on condition 6 (a measured effect at the 95 percent standard). Three rulings by a person (readings 3, 4 and 5 in section 5) could change this.
- **Stage 4: not met by any candidate.** For two of them, Composer and CLA-1, the answer is "not shown" rather than "not met."
- **Stage 5: not met by any candidate**, because stage 5 includes stage 4. KataGo's public run is the longest record of continuing change.

## 1. Results table

Stage 3 columns: **1** lasting weight change; **2** from its own attempts; **3** while at work, with those attempts in the results; **4** no person approves each change; **5** at least three changes in one run; **6** effect shown by measurement. Y = met, N = not met, ? = not shown, R = turns on a reading in section 5.

| Candidate | Stage 1 | Stage 2 | S3: 1 | 2 | 3 | 4 | 5 | 6 | Stage 3 | Stage 4 | Stage 5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ChatGPT memory, Claude memory | **Met** | Not judged | N | N | N | N | N | N | Not met | Not met | Not met |
| Cursor's Tab | Not judged | **Met** | Y | Y | ? | ? | ? | ? | Not shown | Not met | Not met |
| Cursor's Composer | Not judged | **Met** | Y | Y | ? | ? | ? | ? | Not shown | Not shown | Not shown |
| BlenderBot 3x | Not judged | R (base model) | Y | Y | N | N | N | ? | Not met | Not met | Not met |
| Decision Service | Not judged | **Met** | Y (R) | Y | Y | Y | Y | ? (R) | **Not shown, closest** | Not met | Not met |
| Monolith | Not judged | **Met** | Y | ? | Y | Y | Y | ? (R) | Not shown | Not met | Not met |
| Lyft matching | Not judged | R (table) | R | Y | Y | Y | Y | ? | Not shown | Not met | Not met |
| Lindsey museum robot | Not judged | R (table) | R | Y | Y | Y | Y | ? | Not shown | Not met | Not met |
| CerealBar agent | Not judged | Not met | Y | Y | Y | ? | N (R) | Y | Not met | Not met | Not met |
| Learning While Deploying | Not judged | Not met | Y | Y | ? | Y | ? | ? | Not shown | Not met | Not met |
| OpenClaw-RL | Not judged | Not met | Y | Y | Y | Y | ? | ? | Not shown | Not met | Not met |
| MetaClaw | Not judged | Not met | Y | Y | Y | Y | ? | ? | Not shown | Not met | Not met |
| CLA-1 | Not judged | Not shown | Y | ? | ? | ? | ? | ? | Not shown | Not shown | Not shown |
| Fintan | Not judged | Not shown | ? | ? | Y | Y (R) | ? | ? | Not shown | Not met | Not met |
| opentruffle | Not judged | Not met | N | Y | N | Y (R) | N | N | Not met | Not met | Not met |
| Self-Upgrading Embodied Agents | Not judged | Not met | Y | Y | ? | Y (R) | N | Y | Not met | Not met | Not met |
| KataGo public run | Not judged | Not met | Y | Y | R | ? (R) | Y | Y | R | Not met | Not met |
| NELL | Not judged | Not shown | R | Y | Y | ? | ? | ? | Not shown | Not met | Not met |
| LIFE | See below | Not met | N | N | N | N | N | N | Not met | Not met | Not met |
| EvoLLM | Could not be read | | | | | | | | Not shown | Not shown | Not shown |

"Not judged" means that the stage was not the plausible one for that system and I did not go through its conditions. It is not an answer.

## 2. Reasons, condition by condition

### Stage 1

**ChatGPT memory: met. In regular use, general, maker's account.**
Source: https://help.openai.com/en/articles/8590148-memory-faq ; launch post https://openai.com/index/memory-and-new-controls-for-chatgpt/ (2024-02-13, opened to more plans by 2024-09-05).
1. *Kept by the system:* met. It can save details by itself as well as on request.
2. *Used later:* met. The page says that details carry over from past chats.
3. *Depends on the note:* met. The page says that deleting a saved memory stops its later use. It also warns that the same fact may survive in an old chat, so a check has to delete both.

**Claude memory: met. In regular use, general, maker's account.**
Source: https://support.claude.com/en/articles/11817273 ; launch post https://claude.com/blog/memory (2025-09-11).
Conditions 1 and 2 are stated directly. Condition 3 rests on the edit and reset controls, which any user can test. I did not run the test.

**LIFE (robots): not shown for the joined-up system; met, as a demonstration, by the earlier system it builds on.**
Source: https://arxiv.org/html/2611.00180 (2026-10-30, revised 2026-11-12).
- The joined-up LIFE system writes notes from robot video and answers questions from them. Its real test replays one recorded day with six questions. I found no test that removes a note and checks that the answer goes, so condition 3 is not shown.
- The paper also reports tests of ReSight, the authors' earlier system, which writes its own tools and saves them. With the saved tools, high-level success on held-out episodes was 65.8 percent, and without them 37.5 percent, with the same model. That is a delete-the-note check. The paper says these results come from ReSight and not from new LIFE tests, so they are not credited to LIFE. Label: demonstrated, narrow, maker's account.

### Stage 2

**Cursor's Tab: met. In regular use, narrow, maker's account.**
Source: https://cursor.com/blog/tab-rl (2025-09-12).
1. *In use by outsiders:* met. It handled over 400 million requests a day.
2. *Records used:* met. Accepted and rejected suggestions are the training signal.
3. *Weights changed from the earlier model:* met. The method adjusts the Tab model step by step and needs data from the version just released.
4. *Maker decided:* met. 5. *Then used:* met. The new model became the default.
For the label, Tab was in wide use when the post appeared, and is still documented at https://cursor.com/docs/tab/overview on 2026-12-23, well past 90 days. That page does not say which version runs now.

**Cursor's Composer: met. Demonstrated in a live product, one field (programming), maker's account.**
Source: https://cursor.com/blog/real-time-rl-for-composer (2026-03-26).
All five conditions are stated for Composer 1.5. I use "demonstrated" because I found no record that the retrained versions of 1.5 were in use for 90 days. Composer 1.5 was announced on 2026-02-09 (https://cursor.com/blog/composer-1-5). Composer 2 and 2.5 were built from a different starting model, Moonshot's Kimi K2.5 (https://cursor.com/blog/composer-2-5), so under rule 1 they are different systems unless their weights came from 1.5.

**Decision Service: met. In regular use at the time, narrow, maker's account.**
Source: https://ar5iv.labs.arxiv.org/html/1606.03966 (2016-06-13, revised 2017-05-09). MSN readers used it, their clicks trained it, and new versions replaced old ones on a schedule the maker set. It became the default for logged-in MSN users in early 2016. After a failure it reloads the last saved model, which supports condition 3. Current status: not established.

**Monolith: met. Narrow, maker's account.**
Source: https://ar5iv.labs.arxiv.org/html/2209.07663 (2022-09-16). Live user actions keep training a model already in service, on a schedule the maker set. The paper gives no length of service, so the label is "demonstrated in a live product."

**BlenderBot 3x: turns on a reading.**
Source: https://ar5iv.labs.arxiv.org/html/2306.04707 (2023-06-07). Conditions 1, 2, 4 and 5 are met. On condition 3, the paper settles the question that the notes left open: training of the large version started from OPT-175B, the base model, not from the weights of BlenderBot 3 that had talked with users.
- *Reading A:* the base model is an earlier saved version of the same model. Then met (demonstrated, general conversation, maker's account).
- *Reading B:* a base model is not a version of the chat model built on it. Then not met.
I prefer reading B for a model that another team could also have built on, but the test does not say.

**CerealBar: not met.** Each round trains new weights from nothing, which is stage 2's hardest case. **Lyft and Lindsey:** met if a learned table counts as the model, otherwise not met. **OpenClaw-RL, MetaClaw, Learning While Deploying, KataGo, Self-Upgrading Embodied Agents, opentruffle, LIFE:** not met, because the learning did not come from outsiders' ordinary use (simulated users, the team's own robots, self-play, or the builder's own machine), or because no weights changed.

### Stage 3

**Decision Service (Microsoft): not shown. Condition 6 is the only gap.**
1. *Weights:* met. The paper calls the learned part a linear model, a vector of weights. It resets the learning rate daily at MSN, which is not the same as resetting the weights. The size is not stated (see reading 1).
2. *Own attempts:* met. It learns from its own logged choices and the clicks that followed.
3. *At work, with attempts counted:* met. The two-week live trial measured clicks while it was learning.
4. *No approval:* met. A new model goes out every five minutes. Editors choose and can lock articles, which limits its options but does not approve its changes.
5. *Three changes:* met by the schedule, with continuous learning in between.
6. *Measured effect:* **not shown.** There are three comparisons and none fits fully:
   - The live gain of over 25 percent is against the editors' ordering, not an unchanged copy, with no error range.
   - The replay of one day of data also compares against the editors. Here the paper does say that the estimates become statistically significant.
   - The frozen-copy check is the right comparison: day 1's version earned 73 percent of the click rate of day 2's version on day 2, and 46 percent of day 3's on day 3. No error range is given. It was run on logged data, and each day's version was trained on the day it was tested on, which may flatter it.

**Monolith (ByteDance): not shown.**
1. Met. 3. Met: training goes on after the model is put into service. 4. Met: transfer to the live service is automatic, about every minute for one part of the weights and daily for the rest. 5. Met by the schedule.
2. *Not shown.* The paper does not say how far the user actions followed from this model's own choices.
6. *Not shown.* A seven-day live test of an advertising model showed gains of 14.0 to 18.1 percent each day over batch training, with no error range. The paper does not say whether the batch-trained model was itself refreshed. By my own calculation, seven gains out of seven would be unlikely by chance (about 1.6 percent, if days are independent). A separate simulation on public data does give error ranges (79.80 plus or minus 0.008 against 79.43 plus or minus 0.025), but it replays a fixed log, so it is not the system's own attempts. The two cannot be added together.

**Lyft: not shown.** Source: https://arxiv.org/pdf/2310.13810 (revised 2023-11-14).
1. *Turns on reading 1.* The update is written for a table of values, with a more compact version described in a companion paper.
2, 3. Met. 4. Met in substance: values update within live matching cycles, too fast for approval. 5. Met: 14 days of moving values are charted.
6. *Not shown.* Unfilled requests fell 13.0 percent and cancellations 3.0 percent, against matching that does not look ahead, with no error ranges. The paper sends readers to Han and others (2022) for details. I tried a link to the publisher's site for that paper, was refused, and found no open copy.

**Lindsey: not shown.** Source: https://ar5iv.labs.arxiv.org/html/2203.10518 (2022-03-20).
1. *Turns on reading 1:* the learned part is a table of counts. 2, 3, 5. Met over eight weeks of real tours. 4. Met in substance: the published method updates the model after each tour, with no approval step.
6. *Not shown.* The 22.8 percent rise faded when the original policy was put back for two weeks, which is a good check, but no test against chance is given.

**CerealBar: not met on the tests' own identity rule.** Source: https://ar5iv.labs.arxiv.org/html/2212.09710 (revised 2023-12-05).
This has the best measurement of the group: 70.4 percent against 83.6 percent in a blind side-by-side trial, and 66.7 plus or minus 1.5 rising to 82.1 plus or minus 1.1 over eleven rounds. But the paper says twice that every round trains from scratch. Rule 1 counts a later version as the same system only if its training started from the earlier version's weights. So there are eleven systems with one change each, and condition 5 fails. If a person rules that the whole learning setup is the system (reading 4), conditions 1, 2, 3, 5 and 6 are met, and condition 4 is left: no approval step is described, and no sentence rules one out.

**Learning While Deploying: not shown.** Source: https://arxiv.org/html/2605.00416 (version 4, 2026-09-16).
1. Met. The part of the model that produces actions is updated during the run.
2. Met. It learns from its own successes and failures. Earlier data and human corrections are mixed in, about half and half with earlier data.
3. *Not shown.* The robots keep working while the model changes. But the reported scores appear to be a separate test of each finished method, and no scores from during the run are given.
4. Met. Updated versions go to all robots automatically every 50 training steps. People step in to correct a robot and mark success or failure, which is not approval of a change.
5. *Not shown, though very likely.* The schedule implies repeated releases in a four-hour run. Neither the number of steps nor the number of releases is given.
6. *Not shown.* The average score rose from 0.88 before the live stage to 0.95 after it. No number of trials or error range is given for scores. Error bars appear only for task time, there they overlap on several tasks, and the comparison is with an earlier model, not the copy that began the live stage.

**Cursor's Tab: not shown.** 1, 2. Met.
3. *Not shown.* It changes while in use, but the reported figures compare the finished model with the previous one.
4. *Not shown.* The post is silent. 5. *Not shown.* It gives 1.5 to 2 hours per step but no count.
6. *Not shown.* It reports 21 percent fewer suggestions and a 28 percent higher accept rate, with no error range.

**Cursor's Composer: not shown.** 1, 2. Met.
3. *Not shown.* The post does not say whether the live comparison counted attempts made while the model was changing.
4. *Not shown.* Each version is tested and released if results are good. The post does not say whether a person or software decides. Staff also changed the reward partway through. That is changing the method, not approving one update.
5. *Not shown.* It says as often as every five hours, with no count.
6. *Not shown.* Edits kept rose 2.28 percent and dissatisfied replies fell 3.13 percent, with no error range or sample size.

**OpenClaw-RL: not shown.** Source: https://arxiv.org/html/2603.10165. 1 to 4. Met within the simulation: the loop trains after every 16 samples and keeps serving.
5. *Not shown.* No count of updates. 6. *Not shown.* The table gives the average number of sessions to reach a goal over five runs (10.3 with three simulated users together, 15.0 separately), without spread and without an unchanged copy in the table.

**MetaClaw: not shown.** Source: https://arxiv.org/html/2603.17187. 1 to 4. Met by design, in a simulation.
5. *Not shown.* No count. 6. *Not shown.* File tasks completed rose from 2.0 to 16.5 percent, with no error range. The full version also keeps written skills, so part of the gain may be notes.

**CLA-1: not shown.** Source: https://constructoragi.com/cla-1.html (December 2026).
1. Met on the maker's account: with its other memory cleared, it predicted new Finnish text 21 percent better after reading Finnish.
2 to 5. *Not shown.* The measured examples are reading and being told facts, not its own attempts. There is no count or log, and no statement on approval.
6. *Not shown.* There is no method, sample size or error range, which rule 6 requires.

**Fintan: not shown.** Sources: https://fintanlabs.com/research/models-can-learn ; https://huggingface.co/fintanlabs/Fintan-9B .
1. *Not shown for the workplace tests.* The released model uses a correction as a note at once and learns it into weights later. If a learning run fails its check, the material stays as a note. The workplace page does not say which of the two produced its result.
2. *Not shown.* It learned from corrections of its work, but also from rules it was told, and the shares are not given.
3. Met: results are given for each day of the six-day week. 4. Met if an automatic check is allowed (reading 2). 5. *Not shown.* No count.
6. *Not shown.* In one test it got 50.0 percent of 44 changed tasks right, and the model alone 0 percent. By my own calculation that gap is far beyond chance. But it cannot be credited to weights, and the learning method is supplied only in compiled form.

**opentruffle: not met.** Source: https://github.com/cgaspart/opentruffle/blob/HEAD/docs/benchmarks.md .
The one full night on real conversations (2026-12-22) ended with the update rejected, so the working model did not change. Conditions 1, 3, 5 and 6 fail so far. The planned trial needs seven trained nights.

**Self-Upgrading Embodied Agents: not met.** Source: https://arxiv.org/html/2611.31117 .
Condition 5 fails: one edit was kept in four nights. Condition 6 is strong (45.2 against 41.6 percent, with a 95 percent range that excludes zero). On condition 3, the main result comes from a separate test.

**KataGo's public run: turns on two readings.**
Sources: https://katagotraining.org/ ; https://katagotraining.org/networks/kata1/ ; the published scripts at https://github.com/lightvector/KataGo/tree/master/python/selfplay/distributed .
I judged one unbroken line, the networks named b28c512nbt, from 2024-05-02 to 2026-03-19, before outside networks were brought in.
1. Met. Networks and checkpoints can be downloaded.
2. Met. It trains on games the run's own networks played against themselves.
3. *Turns on reading 3.* If self-play is its work, met. If it is practice for later use by Go players, not met.
4. *Not shown on the strict reading.* The published scripts send each new network out automatically, checking every few minutes, and switch it on for self-play by default. A comment says that the test between old and new networks is not really used. That is strong evidence of no approval, but nothing shows that the live run used the scripts unchanged. People did step in at other points, such as new designs and a change of self-play network in 2026-04.
5. Met. My count of this line gives 191 networks.
6. Met. The rating rose from 13887.1 plus or minus 11.4 to 14096.6 plus or minus 12.3, and the site says the ranges are about two standard deviations. Both networks are rated in one shared pool.

**NELL: not shown.** Source: the text copy of the 2015 paper linked in the notes.
1. *Turns on reading 1 and on rule 1.* The reading modules are learned, but they are retrained from a stored collection of beliefs. For the published test, ten versions were each trained from a saved copy of that collection. What lasts from round to round is therefore clearly the notes, and less clearly the weights.
2, 3. Met. 4. *Not shown.* An automatic part decides which beliefs to keep, but people gave 85,088 negative judgments and filtered new relations by hand. 5. *Not shown*, for the reason under 1. It completed 886 rounds.
6. *Not shown.* No error range. The rise was not steady: round 166 scored fairly well and later rounds fell below it, which the authors put down to a burst of human feedback.

**LIFE: not met for stages 2 to 5.** The paper says that its self-improvement is in programs, tools and skills, without updating the base model after tasks. Its video-watching model was trained beforehand on public videos.

**BlenderBot 3x: not met.** Researchers ran three rounds of retraining and adjusted the filter between them.

**EvoLLM: not shown, not read.** I tried the preprint page (https://www.preprints.org/manuscript/202612.0411), its download link and its permanent link. The first two gave only a bot-protection notice, and the third led back to the same site. I did not try to get around it. Search summaries, which settle nothing, describe small models, 100 conversation events and automatic gating. I found no code.

### Stage 4

No candidate reaches it, because none clearly meets stage 3. The other conditions, in case that changes:

- **Composer: not shown.** Its users write their own instructions, so it is the live product best placed for this stage. But the post does not list what was fixed beforehand (condition 2), counts no requests by kind (3), and gives no effect on fresh tasks by kind (5). No logs, code or weights were released and no outside group has confirmed it.
- **CLA-1: not shown.** None of conditions 2 to 5 is documented, and nothing was released.
- **CerealBar: not met**, because stage 3 is not met. Users did write their own instructions, and code and data are released (https://github.com/lil-lab/clif_cb). But in the last round 88.7 percent of instructions named one card, so three different kinds would be hard to show.
- **OpenClaw-RL: not met.** The tasks came from a public list of math problems and scripted users. **MetaClaw: not met.** The authors wrote the tasks. **Fintan: not met.** The workplaces were written before the test. **Learning While Deploying: not met.** The eight tasks were chosen beforehand. **Self-Upgrading Embodied Agents: not met.** The tasks came from a prepared set.
- **opentruffle: not met.** Its owner's requests may be open, but no change has been adopted.
- **Tab, Decision Service, Monolith, Lyft, Lindsey, KataGo: not met.** Each has one fixed instruction.
- **NELL: not met.** People supplied the categories and relations, and filtered the relations it proposed.

### Stage 5

No candidate meets condition 1, which requires stage 4. On the other conditions:

- **KataGo** has no planned end on the pages I read. The b28 line never went more than 25 days between networks from 2024-05-02 to 2026-03-28, which is far more than 180 days. The run was active on 2026-12-16. If a person rules that stage 3 is met, the tests say to record it there with the remark "running with no set end." The networks used since August 2026 have a new design, so they are probably a new system under rule 1.
- **NELL** ran from January 2010 to at least November 2014 with an instruction to run forever. I did not establish whether it still runs.

## 3. Furthest result per stage

| Stage | Furthest result | Shown how | Narrow or general | Whose word | Still running? |
|---|---|---|---|---|---|
| 1 | ChatGPT memory; Claude memory | In regular use | General | Maker's account; any user can check | Yes, 2026-12-23 |
| 2 | Cursor's Tab; also Decision Service and Composer | Tab and Decision Service in regular use; Composer demonstrated | Tab and Decision Service narrow; Composer one field | Maker's account | Tab is still offered, but whether the retraining goes on is not shown. Decision Service: not established. Composer 1.5 is no longer in the model list |
| 3 | **None met on the strict reading.** Closest: Decision Service. Next: Monolith, KataGo | Decision Service and KataGo in regular use; Monolith in a live product | All narrow | Maker's account; KataGo's files let outsiders check | KataGo yes; the others not established |
| 4 | None. Best placed, but not shown: Composer | Not applicable | One field | Maker's account only | Not shown |
| 5 | None. Longest record: KataGo, on one fixed task | Not applicable | Narrow | Public files | Yes |

## 4. Errors and gaps found in the notes

1. **CerealBar.** The notes report that each round trains from scratch but do not see that rule 1 then makes each round a new system. They list it among the strongest for stage 3. On the tests as written it is not met.
2. **opentruffle.** The notes describe the first full night as if it were an ordinary nightly run. The project's file says that it was forced by hand.
3. **BlenderBot 3x.** The notes left the starting weights open. The paper answers it: OPT-175B.
4. **Decision Service.** The notes found no significance test. The paper does say that its replay against the editors' ordering becomes statistically significant. It also says outright that the model is a vector of weights.
5. **Monolith.** The notes missed the simulated test that does have error ranges.
6. **KataGo.** The notes said that the site is silent on approval of each network. The published scripts, which they do not mention, show automatic release by default. The notes also treat the run as one, when only a line of networks of one design can count as one system. They give 961 networks and I counted 960, a difference that changes nothing.
7. **NELL.** The notes say accuracy rose gradually. They leave out that round 166 beat several later rounds.
8. **Fintan.** The notes said it was unclear whether the workplace system used notes. The model page shows that the released version uses both notes and weights, which makes the doubt stronger.
9. **Cursor.** The notes do not mention that SpaceX bought Cursor (announced 2026-08-14) and that the product is now called Grok Build, or that Composer 2 and 2.5 were built from Kimi K2.5, while the March post is about Composer 1.5 and does not say what that was built from. Both affect "is it the same system, and does it still run?"

## 5. Readings a person should rule on

1. **Does a small learned table or linear model count as "the model"?** The definition says a very large set of numbers called weights.
   - *Yes, any learned numbers that turn input into output:* Lyft and Lindsey pass condition 1 but still fail to show condition 6.
   - *No, size matters:* Lyft and Lindsey drop out, and Decision Service may too, since its size is not given.
2. **Does an automatic check that can reject an update break "no person approves"?**
   - *It does not break it:* no person decides, and people may design the method beforehand. I used this reading. It covers Fintan, opentruffle and Self-Upgrading Embodied Agents, and Composer if software makes its decision.
   - *It does:* the person's standard stands between experience and change. Those systems fail condition 4. No stage 3 result changes today, because each of them falls short elsewhere.
3. **Is self-play "at work"?**
   - *Yes:* KataGo passes condition 3. If its published scripts are also accepted as the record for condition 4, **stage 3 is met**: in regular use, narrow, checkable from public files, still running with no set end.
   - *No, it is practice before use:* KataGo is ordinary training, and stage 3 is not met.
4. **Is the system the weights, or the whole learning setup?** This is CerealBar's question.
   - *The weights, as rule 1 says:* not met.
   - *The whole setup:* only condition 4 is left, where the paper describes no approval but does not rule it out.
5. **How strictly is the 95 percent standard applied?** This matters most for stage 3.
   - *A stated error range or test, against an unchanged copy:* Decision Service and Monolith are not shown. I used this reading, because the rules say never to round up.
   - *A very large gap at very large scale is enough:* **Decision Service meets stage 3**: in regular use at the time, narrow, maker's account, current status unknown. Monolith would still need condition 2.
6. **Is a base model "an earlier saved version of the same model"?** This decides BlenderBot 3x at stage 2, and no other result.
7. **Does a fixed release schedule prove "at least three changes"?** I accepted it where the source says that updates run continuously in live service (Decision Service, Monolith, Lyft). I did not accept it where the source gives only a possible pace or a short run without a count (Tab, Composer, Learning While Deploying). A looser reading would pass condition 5 for those three, but each would still lack others.
