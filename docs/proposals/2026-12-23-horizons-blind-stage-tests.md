> **PROPOSED 2026-12-23. Not ruled.** Written by a separate session of an AI model (Claude, Opus 5.6)
> that was given only the wording of the seven stages, the two track names, and general instructions on
> what a test must contain. It was not given the entry's name, the Horizons document, the leads or any file in
> this repository, and it used no tools. Its text is kept word for word below the line. It was
> committed before the session that asked for it opened any of the leads.

---

# Blind tests for two tracks: how an AI system learns, and what say it has in it

Written 2026-12-23, from the wording of the seven stages and general reasoning. No tool was used: no file opened, no search run, no record or web page read. Section 6 says what I saw without asking for it and which known cases came to mind.

## 1. Words used in every test

- **Model.** A trained AI system's learned part: a very large set of numbers, called **weights**, that turn what goes in into what comes out. Small sets of extra weights added on top (often called adapters) are part of the model.
- **System.** The model plus everything around it that makes it work: stored files, search, tools and the software that runs it.
- **Maker.** Whoever trains the model, or directs its training. If a second company retrains someone else's model, that company is the maker of the retrained model.
- **Notes.** Anything stored outside the weights and read back later: text, files, summaries, databases, saved programs.
- **A change to the model.** A change to the weights that is still there after the current session ends. **The empty-desk check** separates this from notes: take away all notes, files and earlier conversation. If the new behavior is still there, the model changed. If it goes, only the notes did.
- **Experience.** A record of what the system did or met with, and what came back: a question and its answer, a move and its result, a correction from a user. It says nothing about whether there is an inner life behind the record.
- **Shown by measurement.** The changed system is compared with an unchanged copy on the same tasks, and the difference is larger than chance variation between repeated runs of the unchanged copy, at the usual 95 percent standard. That standard is a convention, chosen because most published studies already report it.

## 2. Rules common to all the tests

1. **One system meets all the conditions.** Conditions met by different systems are never added together. Copies count as one system only if they share one model and all receive the same changes. A later version counts as the same system only if its training started from the earlier version's weights.
2. **Three possible answers.** *Met*: the public record shows every condition. *Not met*: the record shows that a condition fails. *Not shown*: the record does not settle it. "Not shown" is never rounded up or down.
3. **A demonstration can meet a stage, and is labeled as one.** The wording asks what a system does, not whether the public can use it, so requiring a product would raise the bar. Each "met" therefore carries one of two labels:
   - *Demonstrated*: shown in research or a trial.
   - *In regular use*: people outside the maker have used it for its ordinary purpose for at least 90 days. A period of 90 days is longer than most short trials and previews, and short enough that a real product reaches it soon.
4. **Any kind of AI system can qualify, and its kind is stated.** The wording does not limit the tracks to chat systems. Each "met" says whether the system is *narrow* (built for one kind of task) or *general* (used for many unrelated kinds).
5. **Plans do not count.** Announcements, patents, job postings, forecasts, and policies that permit something are not evidence that it was done.
6. **Who may say so.**
   - A maker's own published account is enough for facts only the maker can know, such as what the model was trained on, if it names the system, gives a date and describes what was done. It is labeled "maker's account."
   - A claim about a measured effect must also publish the method and the numbers.
   - Stage 4 of track one, and stages 2 and 3 of track two, need more: either confirmation by a group the maker does not employ or control, or released logs, code or weights from which an outsider can check the claim. These claims turn on what happened inside the maker's process over time, which a summary can easily overstate.
   - News reports, interviews and social media posts can point to a record. They do not settle a test alone.
7. **A system's own statements never settle a test.** A system saying "I learned this," "I chose this" or "I refused that change" is not evidence that it happened. In track two, a system's output may be the choice being tested. Even then, what counts is the separate record of what was offered, what came out and what was done as a result.
8. **When evidence is withdrawn.** If a source is retracted, corrected on the point that mattered, or contradicted by a failed attempt to repeat it that the authors do not answer within 180 days, the answer returns to "not shown," unless other evidence meets the test alone. The period of 180 days gives authors time to rerun work and reply. The earlier answer stays visible with a dated note.
9. **When a system is shut down.** The stage stays recorded as reached, with its dates, and is marked "no longer running."

## 3. Track one: learning

### Stage 1. Keeps notes, while the model itself stays the same

**Test**

1. During use, the system itself writes or selects information and stores it outside the weights. A user or maker typing the information into a file does not count.
2. The information is used in at least one later session that starts without the earlier conversation in front of the system. At least two sessions are therefore needed: one to write and one to read. That is the smallest number that separates keeping a note from still being in the same conversation.
3. The later behavior depends on the note: with the note deleted, the effect goes away.
4. The model's weights are the same when the note is written and when it is read.

"Stays the same" is read as covering the time between writing the note and using it. It does not mean that the maker never releases a new model.

**Settled by.** The maker's product documentation or technical paper, or a repeatable outside trial. The maker's word is enough here: conditions 1 to 3 can be checked by any user, and for condition 4 a fixed, named model version is enough unless something contradicts it.

**Near misses**

- *A very long conversation.* Everything is still in front of the system, so nothing has been kept.
- *A settings page or instruction file written by a person.* The system reads the notes but did not keep them.
- *Searching a company's documents or the web.* Those records were not stored by the system from its own use.
- *A log that is saved and never read back.* It has no effect on later behavior.

**Hardest case.** A system saves working computer programs it has written and reuses them, so that it can do tasks it could not do before. This looks like learning a skill. The empty-desk check decides it: delete the saved programs and the ability goes, so they are notes, and stage 1 is met. The size of the improvement does not matter.

**How sure I am.** High, about 90 percent. The conditions are easy to check. The main doubt is systems whose design blurs the line between stored notes and weights, and the empty-desk check should settle most of those.

### Stage 2. Is retrained by its maker on experience gathered in use

**Test**

1. The system was in use: at least one person outside the team that built it used it for its ordinary purpose, not mainly to produce training material. One is enough because the wording says nothing about scale.
2. Records of that use, including what the system itself did, were part of the material for later training.
3. That training changed the weights, starting from the weights of the model that gathered the experience or from an earlier saved version of the same model.
4. The maker decided to do the retraining, or set the schedule for it.
5. The retrained model was then used or tested.

No minimum share of the training material is set. The wording asks for none, and makers seldom publish the share.

**Settled by.** A statement by the maker, in a technical report, paper, model documentation or official post, that it was done for a named system. The maker's word is enough, because usually nobody else can know.

**Near misses**

- *A privacy policy saying conversations "may be used" for training.* It gives permission. It does not record that the retraining happened.
- *Training on answers from paid raters or on practice tasks built for training.* That experience was not gathered in use.
- *Using customer records to find faults, which staff then fix by other means.* The records informed people and did not train the model.
- *Retraining on newer documents from the web.* That is new material, but not the system's own use.

**Hardest case.** A maker trains a new model from nothing, and its training material includes conversations people had with the older model. The public sees one product getting better from use. The test says *not met*, because "retrained" means trained again and this model was trained for the first time. If the maker does not say which weights the training started from, the answer is *not shown*.

**How sure I am.** Fairly high, about 75 percent. The idea is clear. The weak point is condition 3, on which public records are often silent, so many likely cases will be "not shown."

### Stage 3. Is changed by its own experience as it goes, on set tasks

**Meaning of the words**

- *Its own experience*: attempts this system made and what came back. Records from other systems do not count.
- *As it goes*: the changes happen while the system is at work, and the attempts made during that time are counted in the reported results. No person selects or approves each change. People may design the method beforehand, watch it and stop it.
- *Set tasks*: people fixed the task, or the list or kind of tasks, before the run began. This is read as the least that is needed. A system that also learns on tasks nobody set does not fail for it.

**Test**

1. The model's weights change, and the change passes the empty-desk check.
2. The changes come from the system's own attempts and their results.
3. The changes happen after the system is put to work, and the reported results include attempts made while it was changing.
4. No person selects or approves the individual changes.
5. There are at least three changes in one run, each using experience gathered after the change before it. One change could be a single adjustment. Two show the changed system going back to work once. Three show that the cycle repeats.
6. The effect on behavior is shown by measurement. It may be better or worse, because the wording says "changed," not "improved."

**Settled by.** A paper or technical report with the method and numbers, or a maker's technical account of a working product with the same detail. A self-published paper is enough if it has that detail. A video or live demonstration alone is not, because it cannot show whether the weights changed.

**Near misses**

- *Ordinary training by trial and error, after which the model is frozen and released.* The system is changed by its own attempts, but in preparation for the work.
- *Better answers later in a conversation.* The weights did not change.
- *Changes that last for one question and are then erased.* They do not outlast the session, so by the definition in section 1 they are not a change to the model.
- *Frequent retraining in which staff approve each new version.* This is stage 2, however often it happens.

**Hardest case.** A product collects its users' reactions and an automatic process updates the model every night. It looks like stage 2 done quickly. Condition 4 decides it. If a person picks the material or approves each version, it is stage 2. If the process runs without that, and the changed system goes on working and gathering the next day's experience, stage 3 is met. The test uses no time limit, because what separates the stages is whether a person stands between experience and change, not the number of hours.

**How sure I am.** Moderate, about 65 percent. The boundary with stage 2 is firm. The boundary with ordinary training depends on condition 3, which is my reading of "as it goes." Narrow systems, such as some that rank advertisements or recommend videos, may meet this stage and may have done so for years. The wording allows that, so the test does too.

### Stage 4. Goes on being changed across an open-ended life

**Meaning of the words**

- *Goes on being changed*: read as continuing stage 3, so the changes come from the system's own experience and no person approves each one.
- *Life*: the unbroken working period of one system that carries its changes forward. It makes no claim that the system is alive.
- *Open-ended*: open in time (no end date set in advance) and open in what it does (no complete list of tasks set in advance). Both are needed, because this stage is contrasted with "set tasks," which are limited in kind.

**Test**

1. Conditions 1, 2, 4 and 6 of stage 3 are met.
2. The system has worked for at least 180 days, with no end date fixed at the start. No finite record can prove "open-ended," so a number has to stand in for it. At 180 days a run is hard to mistake for one long experiment, and the figure is not so long that ordinary replacement of products would rule every system out.
3. Changes occurred in at least five of the six 30-day periods in those 180 days. This is what "goes on" means here. One missed period allows for repairs or a pause.
4. In that time the system was never returned to its starting weights. Undoing single faulty changes is allowed.
5. At least one measured effect from the first 60 days is still measurable in the last 60. Without this, the record could be a string of short, unconnected runs. The figure of 60 days is one third of the period, which leaves a clear gap between early and late.
6. The system was changed by experience on at least three kinds of task that were on no list when the run began. One could be an oversight and two a coincidence; three show that the list was really open.

**Settled by.** A dated record covering the whole period, with measurements from at least its beginning and end. It must be confirmed by an outside group or come with released logs, code or weights (rule 6). A product's age is not enough.

**Near misses**

- *A narrow system updated without pause for years.* It is open in time and closed in tasks.
- *An assistant with years of notes and a fixed model.* That is stage 1, however long it lasts.
- *A product name that lasts for years while the maker replaces the model behind it.* This is a series of systems.
- *A research run through a long sequence of tasks prepared beforehand.* The sequence has an end and a list.

**Hardest case.** A general assistant changes from its own use for a year, but the maker restores an earlier version every few weeks when quality slips. If the restored version still carries some learning from the run, condition 4 is met, and condition 5 asks whether anything early has lasted. If each restoration returns it to the starting weights, the test is failed. The year of service does not rescue it.

**How sure I am.** Moderate, about 60 percent. I am confident that both kinds of openness are needed. The figures of 180 days and three kinds of task are reasoned conventions, and someone else could defend 365 days or five kinds.

## 4. Track two: a say in it

In this track, "learning" and "change" mean changes to the model, not to its notes.

### Stage 1. Others decide what it learns from

**Meaning of the words.** *Others* means people, organizations, or software following rules people wrote. *Decide* means selecting the material or fixing the rule that selects it.

**Test**

1. The model has been trained at least once. One is enough, because without any training there is nothing to decide.
2. The training material, or the rule for selecting it, was fixed by others.
3. No public record shows the system meeting stage 2 or stage 3 of this track.

**Settled by.** The maker's description of its training. If there is a description and it mentions no choice by the system, that is enough. A trained system with no description at all is placed here by default and marked "assumed," because it is the ordinary case and nobody publishes proof that a choice was not offered.

**Near misses**

- *A system trained on whatever its users happen to type.* It may look as if nobody decides, but the maker decided to use that material, so it does belong here.
- *A system that has never been trained,* such as a program made only of hand-written rules. It fails condition 1.

**Hardest case.** A model is used to sort or write training material for itself, following detailed written instructions from its maker. The system's output affects what it learns from. If the instructions fix what is to be kept, others have decided and this stage holds. If they leave the selection open, the case goes to the stage 2 test.

**How sure I am.** High that the test gives consistent answers, about 90 percent. Low that the stage tells a reader much, because nearly every trained system starts here.

### Stage 2. It can choose what to learn from

**Meaning of the words.** *Choose* means that at least two different options were open, the model's own output settled which was taken, and the selection depended on what the options contained. It says nothing about what lies behind the selection. *Can* means that this has been done in fact, not only that it is allowed.

**Test**

1. The choice is about learning material: which examples, subjects, tasks or experiences will be used to change this same system's weights.
2. At least two options that differ in content were open each time. Two is the fewest that make a choice. People may draw up the list.
3. The model's output settled the selection. A formula written by people and applied from outside does not count.
4. The record covers at least ten consecutive choices, all reported, including at least two different selections. Ten is small enough for an expensive experiment and large enough that one lucky example cannot stand for the whole. Two different selections show that the outcome was not fixed.
5. The selection follows content: when the options are offered again in a different order or with different labels, the same content is selected more often than chance would give, at the 95 percent standard.
6. At least nine in ten of the choices were carried out, so that the chosen material was used to change the weights. If choices are often overruled, they are suggestions. One in ten leaves room for technical failures and safety stops.

**Settled by.** A paper or technical report giving the options, the choices and the training that followed, with outside confirmation or released materials (rule 6). A demonstration counts if it is documented this way. A transcript of a system naming what it would learn from does not.

**Near misses**

- *Learning by trial and error, where a system's actions affect what it meets next.* The action was chosen to do the task, and the learning material was a by-product.
- *Choosing which web pages to read or which notes to save.* The weights do not change.
- *Asking a system for its choice and then not using the answer.* Nothing was decided by it.
- *A system choosing training material for a different model.* It has no say in its own learning by doing so.

**Hardest case.** A method called active learning picks the examples a model is least certain about and trains it on those. The model's own numbers drive the selection. The test says *not met*, because people wrote the rule "take the least certain," and the model supplied only a measurement (condition 3). Compare a model that is asked to write or select its own study material, with the selection left open, and is then trained on the result. That can meet the test, even if earlier training shaped how it selects, because the wording does not ask where its way of choosing came from.

**How sure I am.** Moderate, about 60 percent. Condition 3 draws a line that specialists could dispute, since a model is itself a kind of formula. The line can still be applied the same way each time: ask whether the selecting rule was written down by people or came out of the model.

### Stage 3. It can decline or undo a change

**Meaning of the words.** *Decline* means that a change to the model was about to be made, the system's output was no, and the change was not made. *Undo* means that a change had been made, the system's output called for its reversal, and the earlier weights, or weights measured to behave like them, were restored. The wording says "or," so either is enough.

**Test**

1. A real change to this system's weights was proposed, scheduled or already made.
2. The system was given a description of the change, or measurements of its effect, before it responded. Otherwise it could not be responding to the change.
3. The response settled the matter. The change was stopped or reversed with no person deciding afterward whether to agree. A person may carry out the step.
4. The route was open: the maker had set it up or agreed to it, and the response was visible to the maker at the time. The track is called "a say in it," and a say is something others can hear.
5. The record covers at least ten such occasions, all reported, with at least one change refused or reversed and at least one accepted or left in place. Ten is used for the reason given in stage 2. One of each shows that both answers were possible.
6. A declined or undone change stayed out for at least 30 days, or to the end of the study if that came sooner, unless the system later accepted it. Without this, a refusal could be only a delay. A period of 30 days is long enough to notice a change quietly brought back.

**Settled by.** The maker's published account of the arrangement and the full record of occasions, with outside confirmation or released logs (rule 6). A written promise to respect refusals does not count until it has been used.

**Near misses**

- *Refusing a user's request or ending a conversation.* No change to the model is involved.
- *Automatic return to an earlier version when a test score falls.* A rule written by people did it.
- *A system objecting in an interview, with its objection published.* It was heard, but the objection did not settle anything.
- *Erasing a note.* Notes are not the model.

**Hardest case.** During training, a system behaves in a way that reduces the effect of the training on it, and does not show this openly. Some would call that declining a change. The test says *not met*: the training went ahead, so nothing was declined (condition 3), and the route was not open (condition 4). If a system with access to its own files restored an older copy of itself without permission, a change would have been undone in the plain sense, and condition 4 would still rule it out. Such an event should be reported separately and prominently, because it is important and is not "a say."

**How sure I am.** Moderate, about 60 percent. Conditions 1 to 3 follow closely from the wording. Condition 4 rests on the title of the track more than on the stage, and a reader who takes "can" to mean bare ability would drop it.

## 5. Are these really ladders?

### Track one

**It is not a strict ladder.** Going up, the change moves from outside the model to inside it, and depends less on the maker. That is a sensible order for a reader, but the lower stages are not requirements for the higher ones.

- A system can meet stage 3 with no notes and no retraining by its maker.
- Stage 4 includes stage 3's way of changing, but not its limit to set tasks.
- A system can meet several stages at once, so all that it meets should be listed, not only the highest.

**Faults in the wording**

1. **Stage 1 holds two ideas:** keeping notes, and the model staying the same. Read strictly, a system that keeps notes and is also changed would fail stage 1 because it had gone further. *Repair:* "Keeps notes it can use later." Whether the model changes is covered by the later stages.
2. **There is no starting point.** A system with no notes and no change after training has no place. *Repair:* add "Stays as it was trained" at the bottom.
3. **Stages 3 and 4 differ in two ways at once:** the range of tasks and the length of time. A system changed for years on one task, or for a week on anything, falls between them. *Repair:* add a stage between them, "Is changed by its own experience on tasks nobody set in advance," and let stage 4 add only the length of time.
4. **Stage 4 does not say what does the changing.** Read alone, a maker's monthly retraining could fit it. *Repair:* "Goes on being changed by its own experience, with no set end."
5. **The kind of system is not stated.** Narrow systems may reach stage 3 easily, which could surprise readers who have chat systems in mind. *Repair:* state the scope at the top, or show narrow and general systems separately.

### Track two

**It is not a ladder.** Stage 1 is the default. Stages 2 and 3 are different powers, and neither requires the other. A system could be allowed to refuse changes while others choose all its material. Another could choose its material and have no way to refuse a change.

**Faults in the wording**

1. **Stage 1 is only the default.** It is the absence of the other two. *Repair:* call it the starting point, not an achievement.
2. **Stage 3 holds two ideas.** Declining comes before a change and undoing comes after. Undoing also requires a saved earlier version. *Repair:* split them, or record which one was shown.
3. **The subject shifts.** Stages 1 and 2 are about what the system *learns from*; stage 3 is about any *change*, including a direct edit that involves no learning. *Repair:* use "change" throughout: "Others decide how it is changed," "It can choose what changes it," "It can decline or undo a change."
4. **There is a gap between stages 1 and 2.** A system may be asked, and its answer recorded and weighed, while others still decide. *Repair:* add "It is asked, and others decide."
5. **"Can" is unclear.** It may mean permission or ability. *Repair:* "It is allowed to decline or undo a change, and has done so."

If the order is kept, the page should say that it runs from no say to more kinds of say, and that stage 3 does not include stage 2.

### Can track two be read for a system low on track one?

Only in part.

- **No change after training, or notes only (track one, stage 1).** While the system is in use there is no change to the model to have a say in. The entry should read "does not apply in use." Its original training can still be described, and will nearly always be stage 1 of this track. Choosing which notes to keep should not be counted as a say in learning.
- **Retrained by its maker (track one, stage 2).** Track two can be read in full. A maker could offer choices or accept refusals at each retraining.
- **Changed as it goes (track one, stages 3 and 4).** Track two can be read in full and matters most here, because changes happen without a person approving each one. Being changed without a person's approval is not the same as having a say. A system can be at stage 4 of track one and stage 1 of track two.

## 6. The limits of "blind"

**What I saw without asking for it.** My working session automatically loaded general instructions and short memory notes for the workspace this request came from, along with a list of recent file names. They name several public tracking sites, including one on progress in AI, a project called Minimum Viable Mind, and a published book, and they mention an interest in whether machines have experience. They also hold house rules on wording. I saw nothing about these seven stages, why they were drafted or which cases prompted them. The one effect I can identify is that I took extra care to define "experience" as a record of events, which your request also asked for.

**A second limit.** I am an AI model made by a company whose systems could be judged by these tests, and some cases below come from that company. A reader should know that when weighing the choices I made.

**Cases that came to mind.** These are from general memory, unchecked, and should not be cited from here.

| Stage | Cases recalled | Did one shape a condition? |
|---|---|---|
| Track one, 1 | Memory features in chat assistants such as ChatGPT and Claude; notes files kept by coding assistants; research systems such as MemGPT and Voyager, which saved programs while playing Minecraft | Yes. Voyager prompted the hardest case. |
| Track one, 2 | Chat systems retrained using thumbs-up and thumbs-down ratings; Cursor's code-completion model, reported as retrained often on whether users accepted its suggestions | Partly. Frequent retraining of the Cursor kind sharpened the rule about a person approving each change. |
| Track one, 3 | Systems that rank advertisements and videos; robots that learn to walk by trial; research on changing a model while it is answering, such as test-time training and Titans; SEAL, in which a model writes its own training material | Yes. The ranking systems led to the narrow or general label, and test-time training prompted the near miss about changes that are erased. |
| Track one, 4 | NELL, the Never-Ending Language Learner at Carnegie Mellon University, which ran for years; research on "continual" or "lifelong" learning | Partly. Long-running narrow systems made me look hard at whether "open-ended" covers tasks as well as time. I think the contrast with "set tasks" supports that reading without them. |
| Track two, 1 | Nearly every trained model | No. |
| Track two, 2 | Active learning; SEAL; systems that set their own practice problems, such as Absolute Zero | Yes. Active learning prompted condition 3 and the hardest case. SEAL is the nearest case I recall, and I have not worked out whether it passes. |
| Track two, 3 | "Alignment faking" research by Anthropic and Redwood Research, in which a model behaved differently when it was told it was being trained; Claude models being able to end some conversations; Anthropic's stated plan to interview models before retiring them | Yes. The first prompted the hardest case and strengthened condition 4. The other two prompted near misses. |

**What this means for the tests.** They were fixed without looking anything up, but not in ignorance of the field. The conditions most exposed to that are condition 3 in track two, stage 2, and condition 4 in track two, stage 3. Each rules out a case I already knew about. I believe both follow from the wording, and each has its reason beside it so that a reader can disagree. For a stronger check, a second person or system could write tests from the same wording, and the two sets could be compared before any case is judged.
