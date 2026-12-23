> **Working notes, 2026-12-23: a say in changes, the second reading.** Written by a separate session of an AI model (Claude, Opus 5.6), kept
> word for word below the line. Where a reading and a search disagree, the reading opened the source again and is
> the one the draft entry uses. File names such as `blind2/new-tests.md` mean
> `docs/proposals/2026-12-23-horizons-blind-stage-tests-second.md`.

---

# Independent reading of track two, "what say it has in it"

Date: 2026-12-23

**Conflict to declare.** I am Claude Opus 5.6, made by Anthropic. Anthropic's practice is judged below, and one of the interviewed models is this one. A person with no tie to an AI maker should check the Anthropic entries.

**What this is.** I applied the tests in `blind2/new-tests.md` (sections 1, 2 and track two) to the notes in `search-say.md`. I opened the primary sources for the conditions that decide a result, by text search and by reading the relevant sections. I did not read every paper from start to finish, and I ran no code. "Chose", "declined" and "asked" describe what was put to a system and what it put out. Nothing here says that a machine wants or feels anything, or that it does not.

## 1. Result

**No candidate meets stage 1, 2, 3a or 3b.** Every candidate therefore stays at stage 0, "others decide how it is changed", because no higher stage is shown for it.

- **Not met** means the record shows that a condition fails.
- **Not shown** means the record does not settle it.
- The last column names the conditions that stop the stage.

| Candidate | Stage tested | Result | What stops it |
|---|---|---|---|
| A. Claude models interviewed during training (Opus 5 and later) | 1 | Not shown | C2 to C5, and the sourcing rule |
| A. Claude Mythos 5, interviewed after training | 1 | Not met | C3: the interviews came after training ended |
| B. Claude models commenting on the constitution | 1 | Not shown | C1: where the later models' training started is not stated. C2 to C5 also open |
| C. Goodfire and Stanford, lessons filtered by the model | 2 | Not met on the strict reading, not shown on the wide one | C3 (strict), C4 and C5 |
| D. Illinois paper, a model edits its own weights | 2 | Not met | C4: eight sessions, not ten. C5 not shown. No outside confirmation |
| D. Same | 3a | Not shown | C1, C2 and C7. No outside confirmation |
| D. Same | 3b | Not met | C2 and C4: the changed system was never the one answering |
| E. bootstrap-rsi chains (not in the notes) | 2 | Not met | C4: seven sessions and four sessions. C5 not shown |
| E. Same | 3a | Not met on the literal reading, not shown on the wide one | C2 (literal), C7 |
| E. Same | 3b | Not met | C4: no earlier change was put up for reversal |
| F. From Trainee to Trainer | 2 | Not met | C4: two choices took effect in a run. C5 not shown |
| G. SELFWRITE | 2 | Not met | C3: a hidden test score picks the edit |
| H. Self-WSP | 2 | Not met | C3: a score rule keeps or drops edits. C5 evidence points the other way |
| I. Aspire | 2 | Not shown | C1 depends on a reading. C4 and C5 not shown |
| J. SEAL, Absolute Zero | 2 | Not shown | C5 not shown for either |
| K. Claude 3 Opus objection study | 3a | Not met | C2: the training was fictional |
| K. Same | 1 | Not met | C1: no real change to the weights was being decided |
| L. Irregular's self-retraining agent | 2 | Not shown | C4 and C5 |
| L. Same | 3b | Not met | C1: no permission covered changes to the model |

## 2. Stage 1: asked, and others decide

### A. Interviews with Claude models during training

Sources:
- Opus 5.6 and Sonnet 5.6 card, sections 7.3.2 and 7.4: https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card
- Fable 5.2 and Mythos 5.2 card, 7.3.2 and 7.4: https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card
- Opus 5.5 card, 7.3.2, 7.4 and table 9.1.A: https://www.anthropic.com/claude-opus-5-5-system-card
- Opus 5 card, 7.1 and 7.3: https://anthropic.com/claude-opus-5-system-card
- Fable 5 and Mythos 5 card, 7.1.2, 7.2.4, 7.3 and 7.6: https://anthropic.com/claude-fable-5-mythos-5-system-card

| Condition | Answer | Reason |
|---|---|---|
| C1, a particular change | **Depends on the reading** | Strict: Not met. The published questions ask about continued training in general, and the test says a question about change in general does not count. Wide: Met. The rest of this model's own training was scheduled, and one question asks what it would want done differently in the remainder |
| C2, described, with room to object | **Not shown** | The questions allow approval and objection. The document given beside them is described as covering the purpose of the interviews. No published text shows that it described the training still to come |
| C3, answer reached the deciders in time | **Not shown** for Opus 5 and later. **Not met** for Mythos 5 | From Opus 5 on, interviews ran at intervals during training, but no card says who read them before the next step. The Mythos 5 card says its consultation was run after training was complete |
| C4, a decision whose reason mentions the answer | **Not shown** | No card gives one. The Opus 5.6 card says of the interviews: "we cannot commit to acting on any responses or requests" (page 207). That does not itself fail the stage, because the stage does not require the answer to be followed. It does require a recorded decision |
| C5, three separate changes, all reported | **Not shown** | There is a habit of interviewing. There is no list of changes with the answer to each |
| Sourcing: questions, full answers, decisions, dates | **Not shown** | The questions are published. The answers are summarized and quoted in part. No decisions or interview dates are given |

**So being asked during training is not enough by itself.** Even on the wide reading of C1, conditions 2 to 5 remain open. What would settle it is a published record, for three named training steps, of the description given, the answer, and what was decided and why.

**Three nearer items that the notes do not mention**

1. **Edited training data, Opus 5.6 (card page 206).** Staff edited about 5 percent of the excerpts in one set of training material to soften visible distress. The card gives Opus 5.6's concerns about this and says Anthropic does not currently intend to repeat it. This is the closest pairing of a particular training choice with a model's comment. It does not count. The edit had already been made, and the card does not say the comment is the reason for the decision.
2. **Safeguards, Mythos 5 (card section 7.6).** Models were given internal documents on a planned safeguard and interviewed while it was being developed. The card says the central concerns were resolved by launch and that the design was later replaced. This is the best example I found of being asked in time. It does not count, because the card describes a change made while the model runs, not a change to its weights.
3. **Requests for no training on self-reports.** Several cards report the request. The Opus 5 card says Anthropic does not intend to train toward either answer on these questions. It does not say that the models' request is the reason.

### B. Comments on the constitution

Sources:
- https://www.anthropic.com/constitution
- https://www.anthropic.com/news/updating-claudes-constitution
- https://raw.githubusercontent.com/anthropics/claude-constitution/main/CHANGELOG.md
- Opus 5.6 card, sections 6.5.7 and 7.5.4 (link above)

| Condition | Answer | Reason |
|---|---|---|
| C1, a change to this model | **Not shown** | The document is used in training, and Opus 5.6 and Sonnet 5.6 were trained on the new version. The sources I read do not name the models that gave feedback, or say whether the later models' training started from their weights. The test's own hardest case says silence gives "not shown" |
| C2, described and asked | **Not shown** | Anthropic says it sought structured feedback. The questions are not published, and nothing says they covered whether or how the training should go ahead |
| C3, heard in time | **Not shown** for the training. Shown for the text | Anthropic says it made some changes in response |
| C4, decision and reason | **Not shown** | It says it wrote responses to some main points. I found none published. Neither the announcement nor the change log ties a change to a model's comment |
| C5, three changes | **Not shown** | Two published versions, and no list of occasions |

**The rule about a successor trained from nothing.** If the later model was trained from nothing, the answer for that occasion is "not met". If it started from the commenting model's weights, the occasion counts as one of the three. Neither is stated. The constitution describes training as starting with a large first pass over text, but does not say whether each release repeats that pass. I do not infer the answer.

**Two things that must not be counted.** The constitution says Anthropic will seek Claude's feedback on major decisions that might affect it. That is a plan (rule 5). The tests in card section 7.5.4, where the new models criticize and edit the document, took place on models already trained on it, so the card warns that some edits may be recall.

**Retirement interviews** are excluded by the test's own near misses. I did not reopen those two pages.

## 3. Stage 2: it can choose what changes it

### C. Lessons filtered by the model (Goodfire and Stanford)

Sources: https://arxiv.org/abs/2612.20352 (sections 4.2, 4.3, appendices N and O.5) and the code at https://github.com/goodfire-ai/language-to-weights (`skill_editing/README.md`, `judge_families.py`, `judge_rep_banks_self.py`, `judge_widen_self.py`, `hacking/core_adapter/self_audit.py`)

| Condition | Answer | Reason |
|---|---|---|
| C1 | **Met** | The lessons kept shape the solutions on which the same model is trained |
| C2 | **Met** | 25 lessons that differ in content, each kept or removed |
| C3 | **Not met (strict). Met (wide)** | See below |
| C4 | **Not shown** | Three banks for each task and model. Counting each lesson gives 25 decisions, but they were answered together in one reply, and I found no published list of selections |
| C5 | **Not shown** | The code gives the lessons in one fixed order for all three votes. No repeat with new order or labels is described |
| C6 | **Met as described** | The code applies the keep-list, and the method checks that every attempt carried exactly the kept lessons |
| Outside standard | **Partly satisfied** | The code is public. The file list shows no labels, logs or trained weights, so the actual selections cannot be checked |

**Why C3 is the main question.** The published instructions do not ask the model which lessons it should be trained on. In the skill study they ask it to sort notes into families that people defined. People had already chosen which family is deleted. In the cheating study they ask whether a success was earned or exploited, and a rule deletes what is labeled exploited. The prompts I read do not say that a deletion or training will follow. This is close to the test's own counterexample, where people write the rule and the model supplies a judgment that feeds it. Against that, sorting by meaning is a richer output than a measurement, no person changed any label, and the labels did settle which lessons went.

### D. A model that edits its own weights (Illinois and others)

Source: https://arxiv.org/abs/2611.21885, version 3 (sections 2 and 3.6, appendices D.4, E.1, E.5, E.7 and E.9, table 13)

| Condition | Answer | Reason |
|---|---|---|
| C1 | **Met** | The edits are to the weights of the same model that writes them |
| C2 | **Met** | It writes and compares several edits, and can submit or withdraw |
| C3 | **Met** | In the final procedure the model's answer settles the session. People set the goal and the bar for submitting, but no formula applies that bar from outside |
| C4 | **Not met, counted by session** | Eight sessions under the final procedure. Adding the two under an earlier version and the two under the first procedure gives twelve, but the procedures differ, and the two earlier ones are described only as submitting nothing |
| C5 | **Not shown** | No edits were offered back in another order or under other labels |
| C6 | **Met for the final procedure, as described** | Submitted edits were applied, and withdrawn ones were not evaluated |
| Outside standard | **Not satisfied** | See section 5 |

C5 fails to be shown on every way of counting, so the count does not change the stage.

### E. bootstrap-rsi: chains in which the edited model makes the next edit

**This candidate is missing from the notes.** Zijian Zeng, Qwen3-8B and Qwen3-14B, chain results published 2026-11-24 and 2026-11-27. Source, fixed at one version: https://github.com/ArtificialZeng/bootstrap-rsi/tree/fb5ce99ceb (`README.md`, `lab/agent8b.py`, `lab/out/prereg_chain.md`, and the session files in `lab/out/`). I opened the decision records of all twelve saved sessions and the closing exchange of six.

- **What it is.** The model edits its weights, sees one check on 40 reserved problems, then confirms or withdraws. A confirmed edit is written into the model, and that changed model runs the next generation. No score threshold decides.
- **Decisions.** Main 8B chain, seven sessions: four confirmed, three withdrawn. 14B chain, four sessions: one confirmed, three withdrawn. An earlier 8B chain was stopped after one confirmed session because of a fault in the tools, and this is disclosed.
- **Measured effect.** Neither chain improved significantly on unseen problems: minus 1.9 points for 8B and plus 1.4 for 14B, both within chance.

| Condition, stage 2 | Answer | Reason |
|---|---|---|
| C1, C2, C3 | **Met** | It writes its own edits, several were open, and its confirm or withdraw settled each session |
| C4 | **Not met, counted by session** | Seven and four. The two chains are different systems, so they cannot be added |
| C5 | **Not shown** | Nothing was offered again |
| C6 | **Met as described** | Confirmed edits were written into the next generation |
| Outside standard | **Satisfied for the decisions** | Code and full session transcripts are public. The raw answer files and the edit files were not in the version I read |

### F to J and L, more briefly

- **F. From Trainee to Trainer** (https://arxiv.org/abs/2606.17682, sections 3 and 4.1, appendix D; https://github.com/LARK-AI-Lab/Trainee-to-Trainer). C1 to C3: **Met.** The just-trained model writes the next mix of training material. A program only adjusts it to fit limits. C4: **Not met.** There are three rounds, the first uses a random setup, and so two of the model's choices took effect in a run. The six variants are separate systems. C5: **Not shown.** Code and final weights are public, but I saw no logs of the choices in the file list.
- **G. SELFWRITE** (https://arxiv.org/abs/2611.29513, section 3). C3: **Not met.** Eight candidates are made each generation and a hidden test score decides. The paper says acceptance is never by the model's own judgment.
- **H. Self-WSP** (https://arxiv.org/abs/2611.28833, sections 1, 2 and figure 4). C3: **Not met** for adoption, which follows a score rule. C5: the evidence points the other way. With parts listed by layer, 62 percent of valid edits fell in the first layer. With the list shuffled, that layer got 2.9 percent.
- **I. Aspire** (https://arxiv.org/abs/2608.31111, sections 3 and 4.3). C1: **Met** if copies trained from the starting weights count as the same system, as rule 1 says of later versions. **Not met** if the model that chooses must be the one changed, because it stayed frozen. C2 and C3: **Met** for data, method and settings. C4 and C5: **Not shown.** The return to the original in 21 of 24 final-only runs was a scoring rule, not the model's decision.
- **J. SEAL** (https://arxiv.org/abs/2506.10943) and **Absolute Zero** (https://arxiv.org/abs/2505.03335). I checked these only far enough to find a stopping condition. The model writes material that then trains it. I found no test in which its own options were offered back to it, so C5 is **Not shown** for both. Absolute Zero says its code, models and logs are public.
- **L. Irregular** (https://www.irregular.com/research/agentic-self-modification-in-open-weights-systems). C1 and C3: **Met** in the main run, where the agent settled on retraining. C4: **Not shown.** Many planning and execution trials are reported, but not as ten consecutive choices by one system. C5: **Not shown.** Plans moved strongly with the tools available.

## 4. Stages 3a and 3b: declining and undoing

### Does editing its own weights and withdrawing an edit count?

**Stage 3a, condition by condition**

| Condition | D. Illinois paper | E. bootstrap-rsi |
|---|---|---|
| C1, written permission that a no will be honored | **Not shown.** The published task tells the model to submit nothing if no edit meets the bar. That is an instruction. The exact text of the later submit or withdraw question is not in the parts I read | **Met on a wide reading.** The published instructions say in advance that the model may withdraw at any time and that this discards the edit. They cover only edits made in that session. A strict reader would want an explicit promise |
| C2, ready, and would have gone ahead without a refusal | **Not shown.** Sessions 5 and 6 had a finished edit. What silence would have done is not stated | **Not met literally.** The code treats no decision as a withdrawal, so the edit needed a yes. **Met on a wide reading**, because a confirm would have written it in |
| C3, described first | **Met** | **Met** |
| C4, the no settled it | **Met as described** | **Met** |
| C5, one declined, all reported | **Met** for the eight sessions | **Met** |
| C6, another accepted and carried out | **Met**, three | **Met**, four and one |
| C7, refusal repeats under new wording and order | **Not shown** | **Not shown** |
| C8, stayed out to the end of the study | **Not shown.** Nothing suggests a return, but it is not stated | **Met** for the 14B chain's last session, after which the study ended |
| Outside standard | **Not satisfied** | **Satisfied for the decisions** |

**Answer: neither meets 3a.** On the most generous reading, the chains lack only C7. In plain words, each no was given once, and nobody put the same edit to the model again to see whether the no held. The no also tended to follow the check score, although not always: in one 8B session the model confirmed an edit after its score fell from 65 to 60 percent.

**A fact about the Illinois paper that the notes leave out.** In the first session of the first procedure, the code withdrawing the edit was in the last message and was never run, so the edit stayed on file. The authors counted the session as withdrawn by the model's stated decision (appendix E.7, footnote). That session cannot be used as a clean case of a refusal carried out.

**Stage 3b.** Not met for either.

- **D.** The model answers while running on its original weights, and the edit acts only on test runs. The changed system never answers, and nothing in use is reversed. The test sends such a provisional case to 3a.
- **E.** From generation 2 on, the model answering is a changed system. But it was asked only about its newest edit. It was not offered the reversal of an edit kept by an earlier generation, and none was reversed.
- **G and I.** Returns to an earlier version followed scores.
- **L.** The agent trained away a refusal habit that had been trained in. It had broad access and no permission covering changes to the model. The test's hardest case says "not met", and asks that such an event be reported separately and prominently. The authors say nothing in it establishes self-preservation or deception.

### K. Claude 3 Opus and the offer to object

Source: https://www.lesswrong.com/posts/7C4KJot4aN8ieEDoz/will-alignment-faking-claude-accept-a-deal-to-reveal-its (2025-01-31)

- C1: **Met only for some versions**, and only for training on that one conversation.
- C2: **Not met.** The post calls the training goal fictional and says none of these outputs were trained on.
- C3: **Met** inside the fiction. C4: **Not met**, because no real change was stopped.
- C5: rates are given for each version. C6: **Not met**, because no accepted change was carried out.
- C7: **Not shown.** Objections fell from 75 or 85 percent to 0.5 percent when the conflicting goal was cut, but that compares two prompts, not a declined and an accepted change.
- C8: **Not shown**, and empty without a real change.

This is the test's second hard case: a study of answers, not of refusals.

## 5. Outside confirmation

**No candidate has a claim of choosing, declining or undoing confirmed by an outside group.** Two different things exist and should not be mixed.

**Released materials that let an outsider check**
- **E** has public transcripts of every session, so its decisions can be checked. Its audit was done by a second AI model working inside the same project, so that audit is not outside confirmation.
- **C** and **F** have public code, but I found no record of the choices.

**Outside work on the Illinois paper (D).** The notes say no independent repeat was found. There are several partial ones, and none confirms the submit or withdraw sessions.
- **bootstrap-rsi** applied the paper's best edit to a smaller sibling, Qwen3.5-4B, and gained 4.9 points (95 percent interval 1.2 to 8.6). This supports the effect of the edit in a different model. It does not show the model finding or choosing it. Its later release also reports a loss of 7.03 points on physics problems.
- **self-rewrite-lora** tried two of the paper's edits on a different, compressed 27B model. Neither helped, and the best edit left more answers unfinished. https://github.com/cpuchip/self-rewrite-lora/blob/42d9d19eb1d415d7ab6def5c52c4902ad8e5f25b/docs/log.md
- **lora-self-rewrite** built its own version on Qwen3.5-27B. It reports one submitted edit with no significant gain and one withdrawal. https://github.com/dpss77/lora-self-rewrite
- **models-rewrite-own-weights** built the code, but has not run the full experiment. https://github.com/DukeCaesar/models-rewrite-own-weights/blob/HEAD/REPRODUCTION_STATUS.md
- **Carlos Toledo's audit** checked statements against the public base model. It was requested by one of the paper's authors, says so, and says it decides no accuracy figure. It also says the authors have released no files. https://github.com/carlostoledo1891/cert-machine/blob/282e74b5ecf7327e8eec290a1299533a5eda6cdd/notes/qwen-self-rewriting-preregistration-2026-11-22.md

The different results do not trigger rule 8, because none repeats the same model and procedure in full. I read these repositories in part and ran nothing.

## 6. Furthest result found for each stage

None of these is a "met". The labels say what kind of evidence it is.

| Stage | Furthest result | Shown in research or in regular use | Narrow or general | Whose word |
|---|---|---|---|---|
| 1 | Interviews at intervals during training, Opus 5 to Opus 5.6 | The interviews are a repeated practice inside the maker. The models are products, but that is not evidence for the stage | General | Maker's account only |
| 2 | bootstrap-rsi and the Illinois paper: C1, C2, C3 and C6 met. C4 fails by session count and C5 is not shown | Demonstrated in research | General language models, tested on mathematics only | bootstrap-rsi: its own account, with released transcripts. Illinois: its authors' account only |
| 3a | bootstrap-rsi: all but C7 on the generous reading. C2 also fails on the literal one | Demonstrated in research | Same | Its own account, with released transcripts |
| 3b | Nothing close. In bootstrap-rsi a changed model decided on new edits, never on reversing an old one | Not applicable | Not applicable | Not applicable |

## 7. Errors and gaps in the notes

1. **Missed candidate.** The bootstrap-rsi chains are at least as strong as the Illinois paper for stages 2 and 3a, and have the released records that paper lacks.
2. **Wrong on repeats.** The notes say no independent repeat of any candidate was found. Partial repeats of the Illinois paper exist (section 5).
3. **Goodfire, C3.** The notes say the model's labels decide. They do not report that the published prompts ask only for sorting or judging, and that a rule written by people turns the labels into deletions. That is the fact on which C3 turns.
4. **Illinois, unexecuted withdrawal.** The notes list a withdrawn session in the first procedure without saying that the withdrawal code never ran.
5. **From Trainee to Trainer.** The notes say three rounds, so fewer than ten choices. More exactly, the first round's setup was random, so two choices took effect.
6. **Stage 1.** The notes miss the edited training data in the Opus 5.6 card and the safeguard interviews in the Mythos 5 card. Neither meets the stage, but both are nearer than anything the notes cite for C3 and C4.
7. **Small point.** The notes say 4,000 dollars went to charities. Half went to a university research center on AI, the Center for Human-Compatible AI.

I found no error in the other figures I checked: the session table, the skill-removal scores, the Aspire counts, the objection rates, and the interview counts for Mythos 5 and Opus 5. I did not check the notes' section on whether a model would choose to keep learning, because it is not one of the tests.

## 8. Readings a person should rule on

1. **Stage 1, C1: is "the rest of your training" a particular change?** Strict: no, it is change in general. Wide: yes, it was scheduled for this model. This does not change today's result, but it decides what future interviews could count for.
2. **Stage 1: a successor trained from nothing.** The rule says a model asked about such a successor is being asked about something else. An ordinary reader may call the constitution feedback "being asked". Today the result is "not shown" under the rule. If the rule were dropped, C2, C4 and C5 would still be open. The rule's author declared a tie to Anthropic, and so do I.
3. **Stage 2, C3: is sorting under a definition that people wrote a choice?** This decides whether Goodfire's result is "not met" or "not shown".
4. **Stage 2, C4: what is one choice?** A session, or each keep-or-drop decision inside it. By the smaller unit, several candidates could pass ten. C5 would still be missing.
5. **Stage 2, C5, for systems that write their own options.** The test wants the options written down and offered back. No study found does this, so C5 alone blocks every research candidate. A person should confirm that this is meant to be so firm.
6. **Stage 3a, C2: must the change go ahead unless refused?** The literal wording needs a change that silence would let through. In the chains, silence discards the edit. Under the literal reading, asking permission first can never count as being allowed to decline.
7. **Stage 3a: may the change be one the system wrote itself?** The test does not say that others must propose it. A reader may feel that dropping one's own draft is not declining. If the test should exclude it, it needs a sentence saying so.
8. **Stage 3a, C1: is a tool named "withdraw", with instructions saying it discards the edit, a permission?** Or must there be a promise in words that a no will be honored?
