> **Working notes, 2026-12-23: how systems learn, the search.** Written by a separate session of an AI model (Claude, Opus 5.6), kept
> word for word below the line. Where a reading and a search disagree, the reading opened the source again and is
> the one the draft entry uses. File names such as `blind2/new-tests.md` mean
> `docs/proposals/2026-12-23-horizons-blind-stage-tests-second.md`.

---

# Search: real AI systems against "Track one, how it learns", stages 1 to 5

Date of search: 2026-12-23. This file reports facts and gaps. It does not say that any stage is met.

**How sources were read.** I opened the source named under each entry unless the entry says otherwise. "Read in part" means that I read the abstract and the sections that bear on the tests, not every page. Search summaries were used only to find sources. Every number below comes from an opened source.

**Condition numbers** follow the test file. Stage 3 has six conditions: (1) lasting weight change, (2) from its own attempts, (3) while at work, with those attempts in the results, (4) no person selects or approves each change, (5) at least three changes in one run, (6) effect shown by measurement. Stage 4 adds: (2) what was fixed beforehand is stated, (3) three kinds of task that nobody set in advance, (4) tasks not from the team, (5) effect measured on fresh tasks of those kinds, plus outside confirmation or released logs, code or weights.

## Short map: where the strongest records are

| Stage | Strongest records found | What most stands in the way |
|---|---|---|
| 1 | ChatGPT memory, Claude memory | Little. Any user can check it. |
| 2 | BlenderBot 3x; Cursor Tab and Composer | For BlenderBot 3x, the exact starting weights should be confirmed in the full paper. |
| 3 | CerealBar agent, Lyft matching, Decision Service, Monolith | Whether a table or linear model counts as a "model"; missing error ranges; how each release is approved. |
| 4 | OpenClaw-RL, MetaClaw, CLA-1, Fintan, CerealBar agent, opentruffle | No record found joins open requests from outsiders, repeated weight changes and a measured effect. |
| 5 | KataGo's public run, NELL | Both ran for years with no announced end that I found, but on narrow tasks that people set. |

---

## 1. CerealBar instruction-following agent (stage 3; partial evidence for stage 4)

- **Who runs it:** Alane Suhr and Yoav Artzi. A research study.
- **URL opened:** https://ar5iv.labs.arxiv.org/html/2212.09710 (arXiv 2212.09710)
- **Date:** 2022-12-19, revised 2023-12-05.
- **Read:** method, setup and main results, about half of the paper. Appendices not read.
- **What it shows:** people type instructions to an agent in a two-player card game and press good or bad while it acts. The agent is deployed, retrained and deployed again for 11 rounds, covering 3,368 games and 46,573 instructions. Estimated accuracy rose from 66.7 to 82.1 percent. In a later randomized side-by-side test, the first agent scored 70.4 and the last 83.6.

Stage 3:
1. *Weight change:* shown. A neural network's parameters are re-estimated each round. Quote: "At the end of each round, we train from scratch using all the data observed so far". The new weights therefore do not start from the previous weights.
2. *Own attempts:* shown. Training uses the agent's own actions and the users' feedback. The original human demonstrations stay in the mix.
3. *While at work, attempts counted:* shown in rounds. Learning happens between rounds, not during a game.
4. *No person approves each change:* the algorithm is fixed and I saw no approval step, but the paper does not state that nobody checked a round. The researchers ran each round.
5. *Three changes:* shown. Eleven rounds means ten retrained versions after the first.
6. *Measurement:* shown, with confidence intervals and a side-by-side test against the original agent.

Stage 4:
- *Fixed beforehand:* stated clearly: the game, the actions (move, turn, stop) and the feedback buttons.
- *Instructions not set in advance:* users wrote their own. But almost all concern collecting cards. Whether three differ in kind is a judgment for the reader. In the last round 88.7 percent named a single card.
- *Not from the team:* users were 108 paid crowd workers recruited by the team.
- *Released materials:* the paper says code and data are released. I did not open the repository.

Stage 5: the experiment was finite.

## 2. Lyft's driver and rider matching (stage 3, narrow, in a real product)

- **Who runs it:** Lyft.
- **URL opened:** https://arxiv.org/pdf/2310.13810
- **Date:** 2023-10-20, revised 2023-11-14. The rollout was in 2021.
- **Read:** the learning method, experiments and results. Other sections skimmed.
- **What it shows:** the system keeps an estimate of how valuable it is to have a driver at each place and time, and corrects it from live results while it matches rides. Quote: "we use the values to make decisions, evaluate those decisions, and update them in real time to make even better decisions."

Stage 3:
1. *Weight change:* the learned part is a set of "factor values" for places, times and vehicle types, not a neural network. The authors say they avoided deep learning because it was not transparent enough for this use. Whether this set of learned numbers counts as "a very large set of numbers, called weights" is open.
2. *Own attempts:* shown. Updates use the results of matches made under the current policy.
3. *While at work:* shown. Updates happen during live service.
4. *No person approves each change:* the design updates in real time, so approval of each update is implausible. I did not find a sentence that says so outright.
5. *Three changes:* continual updates are described, and a chart follows the values over 14 days.
6. *Measurement:* experiments switched the method on and off across Lyft's cities. Ride requests with no available driver fell 13.0 percent and rider cancellations fell 3.0 percent. The comparison is with the older matching method, not with a frozen copy of the same learner. I did not see error ranges for these figures in the paper; it refers to a companion paper for details.

Stage 4: the task is one fixed instruction, matching drivers to riders. Stage 5: no end date found. I found nothing showing whether the same learner still runs today.

## 3. Microsoft Decision Service (stage 3, narrow, in a real product)

- **Who runs it:** Microsoft; the MSN homepage was the main user.
- **URL opened:** https://ar5iv.labs.arxiv.org/html/1606.03966 (arXiv 1606.03966, "Making Contextual Decisions with Low Technical Debt")
- **Date:** 2016-06-13, revised 2017-05-09.
- **Read:** deployment section and parts of the design and evaluation sections.
- **What it shows:** a service that chooses which news story to show, tries some choices at random, learns from clicks and republishes its policy. At MSN "a new model is deployed to the Client Library every 5 minutes". It became the default for logged-in MSN users in early 2016.

Stage 3:
1. *Weight change:* an online learner updates and saves a policy model. The model is small compared with a language model. At MSN the learning rate is reset each day so that it keeps adapting; I did not establish whether the weights are reset too.
2. *Own attempts:* shown. It learns from its own logged choices and the clicks that followed.
3. *While at work:* shown in live production.
4. *No person approves each change:* the five-minute schedule points to automatic release. Editors choose and rank the candidate articles and can lock positions, so people limit the choices.
5. *Three changes:* the schedule implies many each day.
6. *Measurement:* more than 25 percent more clicks over two weeks on one part of the page, compared with the editors' ordering. A separate frozen-copy check found that a policy from day 1 got 73 percent of the click rate of day 2's policy on day 2, and 46 percent of day 3's on day 3. I did not find a significance test for these figures in the parts I read.

Stage 4: the instruction is the same every time. Stage 5: no end stated; current status not established.

## 4. Monolith, ByteDance's recommendation system (stage 3, narrow, in a real product)

- **Who runs it:** ByteDance, including its BytePlus Recommend product.
- **URL opened:** https://ar5iv.labs.arxiv.org/html/2209.07663 (arXiv 2209.07663)
- **Date:** 2022-09-16, revised 2022-09-27.
- **Read:** online training, experiments and results.
- **What it shows:** Quote: "After a model is deployed to online serving, the training does not stop but enters the online training stage." One part of the weights is sent to the live service about every minute and the rest daily.

Stage 3:
1. *Weight change:* shown.
2. *Own attempts:* training uses live user actions joined to the features of each request. The paper does not separate items this model chose from items chosen by other parts of the service.
3. *While at work:* shown.
4. *No person approves each change:* minute-level automatic transfer is described. No approval step is mentioned, and none is expressly ruled out.
5. *Three changes:* the schedule implies far more.
6. *Measurement:* a seven-day live test on an advertising model reports a gain in prediction quality of 14.0 to 18.1 percent each day over batch training. The comparison model is batch-trained, not an unchanged copy of the live one. No error range is given in that table.

Stage 4: a ranking service has one fixed instruction. Stage 5: no end stated. The paper does not say how long any one model kept its weights.

## 5. Lindsey, the museum guide robot (stage 3, small scale, physical robot)

- **Who runs it:** Francesco Del Duchetto and Marc Hanheide; the robot works at The Collection museum in Lincoln, UK.
- **URL opened:** https://ar5iv.labs.arxiv.org/html/2203.10518 (arXiv 2203.10518)
- **Date:** 2022-03-20.
- **Read:** method and results in part.
- **What it shows:** for eight weeks from December 2021 the robot chose tour actions, estimated visitor engagement and updated its policy without separate collecting and training phases. Items visited rose 22.8 percent over the original fixed policy.

Stage 3:
1. *Weight change:* the policy comes from a table-like model of states and actions rebuilt from logged tours. The neural network that judges engagement was trained earlier. Whether the policy counts as "weights" is open.
2, 3, 5. *Own attempts, at work, repeated:* shown over eight weeks of real tours.
4. *No person approves each change:* the algorithm drives it. No approval step was seen, and no explicit statement was found.
6. *Measurement:* the original policy was put back for two weeks as a check. I did not find a formal significance test for the 22.8 percent figure.

Stage 4: the task, guiding a tour from a fixed list of actions, was set. Stage 5: the learning phase ended.

A similar, shorter case is a shopping-mall robot (https://arxiv.org/pdf/2601.01969, 2026-01-05, read in part). It ran 12 days with over 1,400 encounters, choosing among six speech settings. It updates simple running odds, not a large model.

## 6. OpenClaw-RL (stages 3 and 4; the most direct design for stage 4)

- **Who runs it:** Yinjie Wang, Ling Yang and colleagues; open-source project.
- **URLs opened:** https://arxiv.org/html/2603.10165 ; https://github.com/Gen-Verse/OpenClaw-RL (README and test README, as raw files)
- **Date:** 2026-03-10, revised 2026-05-11.
- **Read:** introduction, setup, personal-agent results and training settings.
- **What it shows:** software that wraps a personal assistant, learns from the user's next message and updates the model in the background while it keeps answering.

Stage 3:
1. *Weight change:* shown by design. The served model is trained, with a step after every 16 samples.
2, 3. *Own attempts, while at work:* shown, in a simulated setting.
4. *No person approves each change:* automatic in the described loop.
5. *Three changes:* likely but not directly counted. The paper reports about 10 to 15 sessions to reach the goal, with up to 72 sessions allowed. Sessions can yield several samples, but I did not find a count of updates.
6. *Measurement:* the measure is how many sessions pass before the model's first reply suits the user three times running. Some results are averaged over five runs. I did not find a 95 percent test against an unchanged copy.

Stage 4:
- *Tasks nobody set in advance:* **not in the published test.** Quote: "We use LLMs to simulate users from different professions". The homework came from a public set of math problems (GSM8K), and the opening message was fixed in advance.
- *Not from the team:* the simulated users and their preferences were written by the team.
- *Released materials:* code and an example results file are public.
- Anyone can run it on their own varied requests. I found no published record of an outsider doing so with measurements.

## 7. MetaClaw (stages 3 and 4, simulated)

- **URL opened:** https://arxiv.org/html/2603.17187
- **Date:** 2026-03-17.
- **Read:** method, setup and results in part.
- **What it shows:** an assistant saves written skills and also updates its weights when the user is asleep, idle or in a meeting. It was tested on 934 questions over 44 simulated workdays.

Stage 3: weight updates from its own past attempts are described and run automatically once enough attempts are stored. Results separate a skills-only version from the full version with weight updates. On the first test, the share of file tasks completed rose from 2.0 to 16.5 percent with the full version. I did not confirm how many weight updates occurred or find a 95 percent test.

Stage 4: the authors wrote the tasks. Quote: "the benchmark tasks are authored to simulate realistic deployment rather than collected from actual user sessions". Despite the title's "in the Wild," the measured evidence is a written simulation.

## 8. CLA-1 from Constructor (stages 3, 4 and 5; the broadest claim)

- **Who runs it:** Constructor, a research lab in San Francisco.
- **URL opened:** https://constructoragi.com/cla-1.html
- **Date:** December 2026. The page gives no day.
- **Read:** the whole page. The announcement post on X could not be opened (error 402).
- **What it shows:** a 2.7-billion-parameter model whose makers say its weights change with everything it reads or does, across text, code, video, audio and control.

Stage 3:
1. *Weight change:* claimed, with a check close to the empty-desk check. With its other memory cleared, it predicted new Finnish text 21 percent better after reading Finnish fiction. Reading English instead, or a frozen model, gave no gain.
2. *Own attempts:* the page says it learns from its own actions. The measured example is reading text, not acting on tasks and seeing results.
3. *While at work, attempts counted:* claimed. The skill examples are described as "training from scratch," so it is unclear which happened after it was put to work.
4. *No approval:* implied by the design, not documented.
5. *Three changes:* implied by learning throughout, with no count or log.
6. *Measurement:* no method detail, sample size or error range is published on the page.

Stage 4: the page does not list what was fixed beforehand, name tasks brought by outsiders or give an effect for three open kinds of task. I found no released weights, code, logs, technical paper or outside test. Stage 5: no long run is reported.

## 9. Fintan-9B, Fintan-4B and the Fintan research tests (stages 1, 3 and 4)

- **Who runs it:** Fintan, trading name of Garnet Taurus Ltd, UK.
- **URLs opened:** https://fintanlabs.com/research/models-can-learn ; https://huggingface.co/fintanlabs/Fintan-9B (README, in part)
- **Dates:** tests from 2026-09-27 to 2026-11-08; Fintan-9B released 2026-11-25; Fintan-4B, 2026-11-28.
- **Read:** the workplace, news and model entries in full, others in part.
- **What it shows:** open models that turn what they are told into small added weight files. In a simulated French workplace of six days and 79 tasks, it got 51.3 percent of tasks right first time after a rule change, against 20.5 percent for an assistant that keeps notes.

Stage 3:
1. *Weight change:* updates are added weight files. Quote: "The base model's weights never change, and removing an update gives you the base model back exactly." The test file counts such added weights as part of the model.
2. *Own attempts:* mixed. The workplace tests use a colleague's corrections of its work. The news tests use outside articles, which are not its own attempts.
3. *While at work:* the workplace tests report results by day while it was learning.
4. *No approval:* an update is kept only if it passes an automatic check. In a released copy the owner chooses what to teach and starts a learning run. In a customer pilot, people decide what reaches users.
5. *Three changes:* plausible over the workplace week, but the page gives no count of weight updates.
6. *Measurement:* compared with notes and with the model alone, which got 0 percent after a change in the English tests. No error range is given for the workplace tests. The page also does not say whether the workplace system used notes along with weights.

Stage 4: workplaces were "written by others," not real companies. The skills test used requests generated from a rulebook. Released: weights, facts learned and some results. The learning engine is supplied compiled. No outside confirmation was found.

## 10. opentruffle and gustav: home assistants that retrain at night (stage 4 attempts by hobby builders)

- **URLs opened:** https://github.com/cgaspart/opentruffle (README and docs/benchmarks.md) ; https://github.com/gut-engel/gustav (README, in part), all as raw files.
- **Date:** opentruffle's first full night on real data was 2026-12-22. I did not establish a date for gustav.
- **What opentruffle shows:** this is the closest live attempt found to stage 4's hardest case. Each night it turns the owner's corrections into training material, trains, tests the result automatically and either adopts or rejects it, with no person deciding. The first full night used 51 lessons from real use.
- **The gap:** the automatic check **rejected** that first update, because no personal measure improved enough. The base model stayed in use. The planned seven-night test stands at one trained night, so there are no adopted changes to count. The README still says that a full overnight update on real conversations is untested, which conflicts with the newer benchmarks file.
- *Tasks:* the owner's own requests, but the kinds are not listed. The first user appears to be the builder, which matters for "not from the team."
- **gustav:** describes the same kind of loop with an automatic check. Its reported full night is a software test on a small model. I found no record of learning from real use over time.

## 11. Self-Upgrading Embodied Agents (stage 3 near miss)

- **URL opened:** https://arxiv.org/html/2611.31117
- **Date:** 2026-11-23, revised 2026-12-02.
- **Read:** introduction, method, setup and main results.
- **What it shows:** a 27-billion-parameter model reviews its own failed attempts at simulated household tasks, writes a direct edit to its weights, tests it and decides whether to keep it. Quote: "Nothing in the loop is training, and no person is in it".

Stage 3:
1, 2, 4. *Lasting change, own attempts, no approval:* shown.
3. *While at work:* the loop alternates simulated days and nights. The headline result comes from a separate later test.
5. *Three changes:* **the record shows one.** Of four nights, only the second kept an edit.
6. *Measurement:* strong. Tasks completed rose from 41.6 to 45.2 percent against an unchanged copy, with a 95 percent interval of 1.9 to 5.2 points.

Stage 4: tasks came from a prepared collection (ALFWorld).

## 12. Long-running systems for stage 5: KataGo and NELL

### KataGo's public training run "kata1"

- **Who runs it:** a developer credited on the site as "lightvector," with volunteers.
- **URLs opened:** https://katagotraining.org/ ; https://katagotraining.org/networks/kata1/ ; KataGo's SelfplayTraining.md and TrainingHistory.md on GitHub (searched for key passages)
- **Date:** pages read 2026-12-23.
- **What it shows:** a Go-playing program improving by playing itself. The run began 2020-11-28 and was active on the day I read it, with 961 networks uploaded and 108,355,883 training games. My count of upload dates found at least one network in every calendar month from November 2020 to December 2026. The latest was 2026-12-16.
- *Released materials:* networks, checkpoints and games can be downloaded, so outsiders can check much of this.
- *No set end:* the pages I read give none. The aim is to "see how much further we can go".
- *Gaps for stage 3:* is self-play "at work," or is it ordinary training? The site does not say whether a person approves each upload. The guide says that an automatic test between old and new versions is optional.
- *Gaps for stage 5:* the task is one fixed game, so stage 4's open tasks are absent. People have also stepped in: in April 2026 the run began using a network trained by an outside contributor, and in August 2026 it moved to a new design. Whether one line of weights runs through the whole period is not shown.

### NELL, the Never-Ending Language Learner

- **Who ran it:** Tom Mitchell and colleagues, Carnegie Mellon University.
- **URL opened:** a text copy of the 2015 AAAI conference paper: https://object.cloud.sdsc.edu/v1/AUTH_da4962d3368042ac8337e2dfdd3e7bf3/ml-papers-txt/AAAI/2015/neverending_learning__1c8c7df0.txt . This is a mirror, not the publisher's page. The 2018 journal version and the project site could not be opened.
- **Read:** design, evaluation and discussion.
- **What it shows:** a program that read the web from January 2010, storing beliefs and retraining its reading modules on them. By November 2014 it had completed 886 rounds. Its instructions were "Run 24 hours/day, forever".
- *Repeated change with no set end:* the strongest statement of this found in any source.
- *Weights or notes?* The paper says NELL's state is fully determined by its knowledge base, and its modules are retrained from that store. Under the empty-desk check, removing the store may remove the learning. This is the main question for the reader.
- *Measurement:* ten versions from different dates were compared on the same text, and accuracy rose gradually. I did not find a 95 percent test.
- *Own attempts:* it learned from its own extracted beliefs, plus 85,088 items of negative human feedback over 58 months.
- *Tasks:* people supplied the categories and relations. It also proposed 62 new relations of its own, which created new learning tasks, but these went through "a final stage of manual filtering". They are arguably all one kind of task: does this phrase fit this category or relation?
- *Now:* I could not establish whether it still runs.

## 13. Reference records for stages 1 and 2

**ChatGPT memory and Claude memory (stage 1).** Opened: https://help.openai.com/en/articles/8590148-memory-faq (page says updated 22 days ago) and https://support.claude.com/en/articles/11817273 (updated today). Both read in part. Both makers say the product keeps information from chats and uses it in later ones. Claude's page says it "saves on its own" and that users can edit or reset memory. Neither passage I read describes a test that deletes one note and checks that the effect goes, but any user can do this. Neither says that the model's weights change.

**BlenderBot 3x, Meta (stage 2).** Opened: https://ar5iv.labs.arxiv.org/html/2306.04707 (2023-06-07, read in part). The paper says the model is "now trained using organic conversation and feedback data from participating users of the system". It names the system, the use and the later training, and says the conversation data are released. Crowd workers labeled part of the material. Gap: I did not confirm from the training section which exact weights the new training started from. It is one retraining directed by researchers, so it offers nothing for stage 3's repeated changes.

---

## The named gap: Cursor's Tab and Composer

**Opened:** https://cursor.com/blog/real-time-rl-for-composer (2026-03-26, full); https://cursor.com/blog/tab-rl (2025-09-12, full); https://cursor.com/blog/composer-2-5 (2026-05-18, full); https://cursor.com/composer ; https://cursor.com/docs/models ; https://cursor.com/changelog ; https://cursor.com/data-use (updated 2026-09-03); the Composer 2 technical report, https://arxiv.org/html/2603.24477 (searched for key terms); https://fireworks.ai/customers/cursor-composer-2-reinforcement-learning (searched for key terms).

**Does a person approve each release? Not settled.**
- *Composer:* each new version is run against test suites. Then: "If the results are good, we deploy the checkpoint." The post does not say whether software or a person makes that decision. It does say that staff noticed bad behavior through monitoring and changed the reward.
- *Tab:* the post says a version is released and new data collected in 1.5 to 2 hours. It mentions neither an approval step nor its absence.
- The speed suggests automation. That is an inference, not a statement by the maker.

**Does it still run today? Not shown.**
- Composer 2.5 is still listed in the model documentation, and the Composer page still links to the March post and describes the method in the present tense.
- The Composer 2.5 announcement describes its training and does not mention the live-use loop. Nothing later than March 2026 was found that says new versions still ship every few hours.
- The Tab product page still links to the 2025 post. No later statement about Tab's updates was found.
- The data page says Cursor "may" train on use when privacy mode is off. That is permission, not a record.

**Other points.** The Composer post reports a live comparison (edits kept, up 2.28 percent; dissatisfied follow-ups, down 3.13 percent) without error ranges. Tab does one fixed job. Composer takes users' own coding instructions, which bears on stage 4, but no count of requests by kind and no released logs, code or weights were found.

## Looked at and set aside

- **Nightly hobby retraining on a home computer** (https://forums.developer.nvidia.com/t/nightly-qlora-on-a-dgx-spark-fine-tuning-qwen3-6-35b-a3b-on-my-own-coding-agent-logs-hobby-project/378311, 2026-07-27, most of it read). It trains on records of a *different* assistant's work, so the experience is not its own.
- **Phone training paper** (https://arxiv.org/html/2610.24816, read in part). It continues the previous night's added weights on 882 examples labeled on the phone. It reports one night, and its subject is speed.
- **Macaron-V1** (https://arxiv.org/html/2608.09819, searched for key terms). It describes improvement by released versions. I did not find a record of the live model changing as it is used.
- **"Learning on the Job"** (arXiv 2607.22157). Its title says frozen weights. Search summary only; not read.
- **Trajectory**, a company that retrains customers' models from feedback. Its own site was tried and could not be read. Only news coverage was seen in search results.
- **EvoLLM** (preprints.org 202612.0411). The site blocked the page. The search summary describes one weight decision per completed interaction, tested on small models. **Worth another try: it may bear on stages 3 and 4.**
- **Position paper on continual learning after deployment** (https://arxiv.org/html/2606.04029, read in part). Its two product examples are Cursor Tab and Lyft, which suggests how few documented cases there are.

## Searches run, and where nothing was found

Topics searched (about 40 searches, 2026-12-23):

1. Assistants whose weights update from user conversations; OpenClaw-RL; user-feedback training; companion and support chatbots learning live.
2. Weight changes at the time of use that persist across users.
3. Assistants that retrain nightly on personal conversations, including open-source ones with logs.
4. Agents that ran for months, changed their weights from open requests and released logs.
5. Company announcements of models that learn on the job; CLA-1 and outside tests of it; Trajectory; Macaron-V1; Fintan-9B.
6. Workplace systems learning from employees' corrections.
7. Self-improving agents and agents that set their own goals, in software and in robots.
8. Robots improving during deployment; museum, hospital, home and public-space robots.
9. Advertising, recommendation and ride matching with live learning.
10. NELL; KataGo; neural networks that learn for months without a reset.
11. Cursor's release process and current status.

**Nothing found for:**
- A general assistant with open requests from outside users, at least three unapproved weight changes, and a measured effect on fresh requests of three or more kinds. This is the central gap for stage 4.
- Any system with open tasks and 180 days of continuing weight changes. This is the central gap for stage 5.
- A system that invents instructions of clearly different kinds in a real setting and is changed by them. The robot and game work seen in search results used goal spaces that people designed. I did not open those papers.
- A home or hospital robot updating from real users for months.
- An independent test of CLA-1, Fintan or OpenClaw-RL with real users.
- A statement from Cursor on who approves releases or whether the live loop still runs.

**Limits of this search.** Coverage was mostly English. Company systems that learn from use but have not been written up would not appear here. Older advertising systems from Google and Facebook turned up in searches but I did not open them, because Lyft, Decision Service and Monolith give fuller accounts of live updates.
