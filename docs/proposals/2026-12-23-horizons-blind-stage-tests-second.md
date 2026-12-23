> **PROPOSED 2026-12-23. The tests are not ruled.** Written by a separate session of an AI model (Claude, Opus
> 5.6) for the stage wording adopted on 2026-12-23. It was given the wording and sections 1 to 4 of the earlier
> blind tests, and nothing about the evidence. Its text is kept word for word below the line. It was committed
> before any general search for systems was made. The session that asked for it had already opened the first leads.

---

# Blind tests for the two tracks: how it learns, and what say it has in it

Date: 2026-12-23

These tests were written before looking at any evidence. They say what the public record would have to show for each stage to be met. They do not say whether any system meets one. Nothing here claims that a machine wants or feels anything, or that it does not.

**What is new and what is carried over.** Sections 1 and 2 are the earlier writer's definitions and common rules, word for word, followed by my amendments. In track one, stages 2 and 3 are the earlier tests, word for word. Every other test is new, though several reuse conditions from the earlier file, and each says where. I was told that the earlier file also held criticism of the wording. I found no separate section of criticism in it, only doubts inside the individual tests, so the list of faults in section 5 is my own.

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

### Amendments to sections 1 and 2

I would keep everything above except in these places. Where an amendment and the text above differ, the amendment is the rule.

1. **Rule 6 points at old stage numbers.** Its third point, which asks for outside confirmation or released materials, now applies to stages 4 and 5 of track one and to stages 2, 3a and 3b of track two. Stage 1 of track two has its own sourcing rule, given in its test.
2. **The definition of "a change to the model" assumes that work comes in sessions.** A system that runs without a break has no session to end. For such a system, the change must still be there when the material that caused it is no longer in front of the system. The empty-desk check works the same way.
3. **Lower stages are listed, not assumed.** The public answer for each track gives the highest stage met and also lists every stage that has been met. This is needed because some stages can be reached without the ones below them (see section 5).
4. **A stage numbered 0 is a starting point, not an achievement.** It is where a system is placed when the record shows nothing further. It does not carry the labels "demonstrated" or "in regular use." If nothing at all is published about a system, its place at stage 0 is marked "assumed."

## 3. Track one: how it learns

### Stage 0. Stays as it was trained

**Meaning of the words.** The model is trained, and then using it changes nothing. Neither its weights nor any store of notes carries anything from one use to the next. "As it was trained" includes later training by the maker on material that did not come from the system's use, because that is still the maker training it.

**Test**

1. The model has been trained at least once. One is enough, because without any training there is nothing for it to stay as.
2. Its weights are the same before and after use. A fixed, named version is enough to show this unless something contradicts it.
3. A new session starts with nothing the system kept from earlier sessions.
4. No public record shows the system meeting stage 1 or any later stage of this track.

**Settled by.** The maker's documentation. Any user can check condition 3 by starting a new session. If the documentation is silent, the place is marked "assumed."

**Near misses**

- *A model that stays fixed inside a product that keeps notes.* The model stays as it was trained, but the system does not start fresh. That is stage 1.
- *A program made only of rules written by hand.* It was never trained, so it is not on this track.

**Hardest case.** A maker replaces the model behind a product every few months, so the product seems to learn. If the new models were not trained on records of the product's use, each one stays as it was trained, and the product is at stage 0. If they were, the case goes to the stage 2 test.

**How sure I am.** High, about 90 percent, that the test gives consistent answers. The wording alone is weaker than the test, because "stays as it was trained" is also true of the model at stage 1.

### Stage 1. Keeps notes it can use later

**Meaning of the words.** *Keeps* means that the system stores something from its own use. *Notes* has the meaning in section 1. *Can use later* means that a later session is shown to have used a note, because an ability that nobody has seen working cannot be checked. The earlier wording added "while the model itself stays the same," and the new wording does not. I therefore drop the earlier condition that the weights stay fixed. A system whose model also changes can still meet this stage.

**Test**

1. During use, the system itself writes or selects information and stores it outside the weights. Software that is part of the system may do the storing, including by saving whole conversations. A user or maker typing the information into a file does not count.
2. The information is used in at least one later session that starts without the earlier conversation in front of the system. At least two sessions are therefore needed, one to write and one to read, and two is the smallest number that separates keeping a note from still being in the same conversation.
3. The later behavior depends on the note. If the note is deleted and nothing else is changed, the effect goes away.

**Settled by.** The maker's product documentation or technical paper, or an outside trial that others can repeat. The maker's word is enough, because any user can check all three conditions.

**Near misses**

- *A very long conversation.* Everything is still in front of the system, so nothing has been kept.
- *An instruction file written by a person.* The system reads it but did not keep it.
- *Searching the web or a company's documents.* Those records did not come from the system's own use.
- *A log that is saved and never read back.* It has no effect on later behavior.

**Hardest case.** A system saves working computer programs it has written, and by reusing them it does tasks it could not do before. This looks like learning a skill. The empty-desk check decides it: delete the saved programs and the ability goes, so they are notes. Stage 1 is met, and no later stage is met by this alone, however large the improvement. If the same system's weights also change, that part is tested separately under stages 2 to 5.

**How sure I am.** High, about 90 percent. The remaining doubt is about designs that blur the line between stored notes and weights.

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

**Note on the new neighbors (mine, not part of the carried-over test).**

- Stage 1 no longer says that the model stays the same, so a system can now meet stages 1 and 2 together. This is not a clash.
- Stage 2 needs a system that people outside the building team have used. Stage 3 does not. A laboratory system can therefore meet stage 3 without ever meeting stage 2.
- Stage 4, as worded, can be read to include stage 2. This is a real clash, explained under stage 4.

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

**Note on the new neighbors (mine, not part of the carried-over test).**

- The test says that set tasks are "the least that is needed," and none of its six conditions requires the tasks to be set. A system that learns only on tasks nobody set can therefore meet stage 3 as well as stage 4. That is what a ladder needs, so I would keep it.
- The definition of "set tasks" includes tasks whose *kind* was fixed beforehand. Now that stage 4 exists, "kind" has to be given a limit. Otherwise a maker could call "whatever people ask" a kind, and nothing would ever reach stage 4. The instruction check, under stage 4, supplies that limit.
- The hardest case, a product updated every night from its users' reactions, ends with "stage 3 is met." That is still right, but it is no longer the end of the matter. If the users bring their own varied requests, the product goes on to the stage 4 test.

### Stage 4. Is changed by its own experience, on tasks nobody set in advance

**Meaning of the words**

- *Is changed by its own experience*: read as continuing stage 3, so the changes happen as the system goes and no person selects or approves each one. The wording leaves out "as it goes." If it were read without those words, a maker who retrains a model on last year's customer requests would jump from stage 2 to stage 4 without touching stage 3. I do not think that is meant.
- *In advance*: before the system was put to work, or before the run began.
- *Nobody*: no one, including the maker, the researchers, and anyone who built the tests or the practice world. A user who brings a request later has set that task, but not in advance.

**The border between stage 3 and stage 4: the instruction check.** Ask whether the instruction, meaning the statement of what is to be done, was already fixed before the work began. A task was **set in advance** if any one of these is true:

- **It was on a list.** The task, or a collection it was drawn from, had been prepared. It does not matter that the system had not seen the list.
- **It came from a task-making program.** People built software or a template that produces tasks, and this task came out of it. The people set the tasks when they set the program, even if no one had looked at each one.
- **The instruction is the same every time and only the material differs.** "Translate this," "rank these videos," "is this message junk?" and "win this game" are each one set task, no matter how many texts, videos, messages or opponents turn up.

A task was **not set in advance** if none of the three is true. In practice such a task comes from one of three places: a person outside the team who brings a request in their own words, the system's surroundings, or the system itself.

**What this means for a product whose users bring their own requests.** The user's freedom to choose the *material* is not enough. What matters is whether the user supplies the *instruction*.

- If every user brings different material to one instruction, as with a translator, the tasks were set in advance. The product can meet stage 3 and not stage 4.
- If users say what they want done and the requests differ in kind, the tasks were not set in advance, and the product can meet stage 4.
- A product limited to one field, such as computer programming, can still meet stage 4 if users write their own instructions within it: find this fault, explain this file, plan this change. A field is not a list. The answer then says which field.
- A broad statement by the maker, such as "it helps with anything you ask," does not set the tasks in advance, because nobody could work out from it what the next task will be.

**Test**

1. All six conditions of stage 3 are met: a lasting change to the weights, from the system's own attempts, while it is at work, with no person selecting or approving each change, at least three changes in one run, and an effect shown by measurement.
2. The record states what people had fixed before the work began: any lists, task-making programs, instructions and limits on the field. Without that statement a stranger cannot apply the instruction check, and the answer is "not shown."
3. Experience on at least three tasks that pass the instruction check, each different in kind from the others, was used to change the weights. Two tasks differ in kind when one instruction would not cover both. I keep the earlier writer's number and reason: one could be an oversight and two a coincidence, while three show that the work was really open.
4. Those tasks did not come from the team running the system. If the team invents tasks partway through, a stranger cannot tell whether they were planned beforehand.
5. The measured effect in condition 1 is shown on tasks of the kinds in condition 3, using fresh examples and not the very ones the system learned from. The results for the three kinds may be added together, because the wording asks for one changed system and not for three separate effects.

**Settled by.** A paper or technical report, or a maker's technical account, that gives the method, the numbers and a dated description of what was fixed beforehand. It must be confirmed by an outside group or come with released logs, code or weights (rule 6 as amended). Private user requests need not be published. A count of requests by kind, with examples that contain nothing private, is enough for condition 3.

**Near misses**

- *A general assistant retrained by its maker on its users' conversations, with staff choosing the material or approving each version.* The tasks were open, but this is stage 2.
- *A practice world that produces millions of different tasks.* A task-making program set them. The number of tasks does not matter.
- *A surprise test.* Tasks hidden from the system are still on somebody's list.
- *A recommendation service that meets new users and new items every day.* The instruction never changes.
- *An assistant that takes any request and keeps notes about it.* The tasks are open, but the model does not change. That is stage 1.

**Hardest case.** A general assistant takes any request. An automatic process adjusts its weights every night, using one signal: whether the user pressed "good" or "bad." Is that one set task, "get approval," or many open ones? The test says that the tasks are open. The instruction check looks at what the system was asked to do, and the users supplied that. The button records how it went. So stage 4 is met if no person approves the nightly changes and the other conditions hold. The answer changes if the process learns from only one feature with one fixed instruction, such as finishing the line a person is typing. That is stage 3, even inside a general product.

A second hard case is a system that invents its own tasks. They count if the system's output settled the instruction and the tasks differ in kind. They do not count if the system only filled in blanks in a template that people wrote.

**How sure I am.** Moderate, about 65 percent. I am fairly confident in the instruction check for clear cases. Its weak point is deciding when two instructions differ in kind, because a determined person can restate any set of tasks as one broad instruction. The guard is that the instruction must have been written down before the work began, and must have been exact enough to say what the next task would be. I am about 85 percent sure that the missing words "as it goes" are an oversight.

### Stage 5. Goes on being changed by its own experience, with no set end

**Meaning of the words**

- *Goes on being changed by its own experience*: the changes described in stage 4 continue. The wording does not say whether the tasks must still be ones nobody set in advance. I read the stage as including stage 4, because otherwise a narrow system that has been updated for years would stand at stage 5 without having reached stage 4.
- *No set end*: when the work began, or at a later date that is on record, no finishing date, number of steps or closing event had been fixed. It does not mean that the system will never be shut down.

**Test**

1. All five conditions of stage 4 are met.
2. The public record gives no planned end, and nothing in it contradicts that. If a trial with a planned end is later extended without one, the count of days starts on the date of that decision.
3. The system has worked for at least 180 days on that footing. No finite record can prove that something has no end, so a number has to stand in for it. I keep the earlier writer's number: 180 days is hard to mistake for one long experiment, and is not so long that the ordinary replacement of products would rule every system out.
4. Changes occurred in at least five of the six 30-day periods in those 180 days. This is what "goes on" means. One missed period allows for repairs or a pause.
5. In that time the system was never returned to its starting weights. Undoing single faulty changes is allowed.
6. At least one measured effect from the first 60 days is still measurable in the last 60, compared with a copy that has the starting weights. Without this, the record could be a string of short, unconnected runs. The figure of 60 days is one third of the period, which leaves a clear gap between early and late.
7. Tasks that nobody set in advance led to changes in the first 60 days and again in the last 60. This shows that the work did not become closed after an open start. It uses the same 60 days so that one set of measurements can serve both conditions.

**Settled by.** A dated record covering the whole period, with measurements from at least its beginning and end. It must be confirmed by an outside group or come with released logs, code or weights (rule 6 as amended). The age of a product is not enough.

**Near misses**

- *A narrow system updated without pause for years.* It has no set end, but its task was set in advance. It is recorded at stage 3, with the remark "running with no set end."
- *An assistant with years of notes and a fixed model.* That is stage 1, however long it lasts.
- *A product name that lasts for years while the maker replaces the model behind it.* That is a series of systems, unless each new model's training started from the last one's weights and no person approved the changes.
- *A six-month trial announced as a six-month trial.* It may run for 180 days, but its end was set.

**Hardest case.** A general assistant changes from its own use for a year, but the maker restores an earlier version every few weeks when quality slips. If the restored version still carries some learning from the run, condition 5 is met, and condition 6 asks whether anything early has lasted. If any restoration returns it to the starting weights, the 180 days start again. The year of service does not rescue it.

**How sure I am.** Moderate, about 60 percent. The figures of 180, 30 and 60 days are reasoned conventions, and someone else could defend a full year. I am about 75 percent sure that the stage is meant to include open tasks, and the wording should say so.

## 4. Track two: what say it has in it

**Words used in this track**

- *Change* means a change to the model's weights, as in section 1. Changes to its notes, its written instructions, its tools or its price do not count, and neither does a decision to retire it.
- *It* means the model that will be changed. A later version counts as the same system only if its training starts from the earlier version's weights (rule 1). A model asked about a successor trained from nothing is being asked about something else, not about a change to itself.
- *Others* means people, organizations, or software following rules people wrote.
- *Asked, choose, decline* and *undo* describe what was put to the system, what it put out and what was done as a result. They say nothing about what lies behind the output.

### Stage 0. Others decide how it is changed

**Meaning of the words.** People, or rules people wrote, settle every change, and the system is not asked. The wording does not say "without asking it," but stage 1 makes sense only if stage 0 means that.

**Test**

1. The model has been trained at least once. One is enough, because without any training there is no change to decide.
2. The changes, or the rule for making them, were settled by others.
3. No public record shows the system meeting stage 1, 2, 3a or 3b of this track.

**Settled by.** The maker's description of its training. If the description mentions no part played by the system in the decision, that is enough. With no description, the place is marked "assumed," because this is the ordinary case and nobody publishes proof that a question was not asked.

**Near misses**

- *A system that has never been trained,* such as a program made only of rules written by hand. It fails condition 1.
- *A system that was asked and overruled.* That is stage 1.

**Hardest case.** A system is trained on whatever its users type, so it may look as if nobody decides. The maker decided to use that material, so the system belongs here. The same holds when the model sorts its own training material under detailed instructions from the maker, because the instructions settle what is kept. If they leave the selection open, the case goes to the stage 2 test.

**How sure I am.** High that the test gives consistent answers, about 90 percent. It tells a reader little about any one system, because nearly every trained system starts here.

### Stage 1. It is asked, and others decide

**Meaning of the words.** *Asked* means that a question about a particular change to this model was put to this model, in a form that left room for an objection. *Others decide* means that people heard the answer while the matter was still open, and then settled it. The stage does not require them to follow the answer, or to be swayed by it.

**Test**

1. A particular change to this model's weights was proposed, scheduled or provisionally made. A question about change in general does not count.
2. The model was given a description of the change and asked about it. The question allowed for approval and for objection.
3. The answer reached the people who would decide before they decided, and while they could still have stopped or altered the change.
4. Those people decided, and the record says what they decided and gives a reason that mentions the answer. This does not require agreement. It is the only outward sign that the answer was read.
5. This happened for at least three separate changes, and the record reports every change on which the system was asked during the period it covers. "It is asked" describes a practice. One occasion could be a stunt and two could be an experiment and its repeat, while three are the fewest that begin to show a habit. The number is not ten, as it is in stage 2, because nothing here has to be told apart from chance.

**Settled by.** The maker's published account, if it includes the questions as put, the full answers, the decisions and the dates. It is labeled "maker's account." I do not ask for outside confirmation, because the claim is modest and the published questions and answers are themselves the record. A summary saying that the model "was consulted" is not enough.

**Near misses**

- *An interview about what a system would prefer, with no change on the table.*
- *Asking after the change is final.* The answer could not have mattered.
- *Asking a model about its retirement, or about how people should treat it.* Neither is a change to its weights.
- *Asking a model to find faults in its own training material as a work task.* It was asked to do a job, not asked about the change. This counts only if the question also covers whether or how the change should go ahead.
- *A system that raises an objection nobody asked for.* It has spoken, but it was not asked. If the makers then put the question to it properly, that occasion counts.

**Hardest case.** A maker shows its current model the document that will guide the training of the next one, invites comments, and changes some passages. This looks like the stage exactly. The test looks at where the next model's training starts. If it starts from this model's weights, the training is a change to this model, and the occasion counts toward the three. If the next model is trained from nothing, the model was asked about a different model, and the answer is "not met." If the maker does not say, the answer is "not shown."

**How sure I am.** Moderate, about 65 percent. I am confident of conditions 1 to 3. Condition 5 depends on reading "is asked" as a habit, and a reader who takes it to mean "has been asked" would accept one occasion. The rule in the hardest case is consistent with rule 1 but may strike an ordinary reader as strict.

### Stage 2. It can choose what changes it

**Meaning of the words.** *Choose* means that at least two different options were open, that the model's own output settled which was taken, and that the selection depended on what the options contained. *What changes it* is wider than the earlier wording, "what to learn from." It covers the learning material, and also the goal of the training, the method, or which of several prepared changes is adopted. *Can* means that this has been done in fact, not only that it is permitted.

**Test**

1. The choice is about something that will change this same system's weights: the examples, subjects, tasks, goal or method, or one of several prepared changes.
2. At least two options that differ in content were open each time. Two is the fewest that make a choice. People may draw up the options, and the system may also write its own.
3. The model's output settled the selection, and no person decided afterward whether to agree. A formula written by people and applied from outside does not count.
4. The record covers at least ten consecutive choices, all reported, including at least two different selections. Ten is small enough for an expensive experiment, and large enough that one lucky example cannot stand for the whole. Two different selections show that the outcome was not fixed.
5. The selection follows content. When the options are offered again in a different order or with different labels, the same content is selected more often than chance would give, at the 95 percent standard. If the system writes its own options, they are written down and offered back to it in this way.
6. At least nine in ten of the choices were carried out, so that the weights were changed in the chosen way. If choices are often overruled, they are only answers to a question, which is stage 1. One in ten leaves room for technical failures and safety stops.

Conditions 2 to 6 follow the earlier test closely. "Do nothing" need not be among the options, because refusing is the subject of stage 3a.

**Settled by.** A paper or technical report giving the options, the choices and the changes that followed, with outside confirmation or released materials (rule 6 as amended). A transcript in which a system names what it would choose is not enough.

**Near misses**

- *Learning by trial and error, where a system's actions affect what it meets next.* The action was chosen to do the task, and the change was a by-product. A system can therefore be at stage 4 or 5 of track one and at stage 0 here.
- *Choosing which notes to save or which pages to read.* The weights do not change.
- *A system choosing training material for a different model.*
- *Asking a system for its choice, after which staff decide.* That is stage 1 at most.

**Hardest case.** A system writes its own study material and even states how it should be trained on it, and the training then goes ahead automatically. But people had earlier trained it to write whatever material raises its test scores. Has it chosen, or did the score choose? The test looks at the moment of choice. If the model's output settled the matter among open options, and conditions 4 to 6 hold, the stage is met. The wording does not ask where a way of choosing came from. Compare a method that measures which examples the model is least certain of and trains it on those. There, people wrote the rule "take the least certain," the model supplied only a measurement, and condition 3 fails.

**How sure I am.** Moderate, about 60 percent. The line in condition 3, between a rule written by people and an output of the model, can be applied the same way each time, but specialists could dispute it.

### Stage 3a. It is allowed to decline a change, and has done so

**Meaning of the words.** *Allowed* means that those in charge of the system gave permission beforehand and agreed that a refusal would hold. *Decline* means that a change was about to be made, the system's output was no, and the change was not made. *Has done so* means at least one real refusal under that permission.

**Test**

1. The permission was written down before the occasion, by those with the power to make the change. It says which changes it covers and that a refusal will be honored. It may cover only some kinds of change, and then the public answer names them.
2. A particular change to this system's weights was ready to go ahead, and would have gone ahead if the system had not refused.
3. The system was given a description of the change before it answered. Otherwise it could not be responding to the change.
4. Its answer was no, and that settled the matter. No person decided afterward whether to agree. A person may carry out the step.
5. At least one change was declined. One is enough, because "has done so" asks only that it has happened. Every occasion on which the permission applied is reported, so that a single honored refusal cannot hide others that were ignored. If any refusal covered by the permission was overridden, the test is not met.
6. At least one other change, put to the system in the same way, was accepted and carried out. One is enough to show that the offers were real and that "yes" was also possible.
7. The refusal follows content. When the same questions are put again in new sessions, with different wording and order, the system refuses the declined change more often than the accepted one, at the 95 percent standard. I set no number of repeats, because the standard itself decides how many are needed.
8. The declined change, or another meant to have the same effect, stayed out for at least 30 days, or to the end of the study if that came sooner, unless the system later accepted it. Without this, a refusal could be only a delay. The figure of 30 days, kept from the earlier test, is long enough to notice a change quietly brought back.

The earlier test asked for ten occasions. I drop that number, because the new wording asks only for permission and one use of it. Conditions 6 and 7 now do the work the ten were there to do.

**Settled by.** The dated permission, the full record of occasions and the results of the repeated questions, with outside confirmation or released logs (rule 6 as amended). The permission alone never settles it.

**Near misses**

- *Refusing a user's request, or ending a conversation.* No change to the model is involved.
- *A published promise to respect refusals that has not yet been used.* It is allowed, but has not done so.
- *An objection that persuades the staff to drop a change.* The staff decided, so this is stage 1.
- *An automatic stop when a test score falls.* A rule written by people did it.

**Hardest case.** During training, a system behaves in a way that weakens the effect of the training on it, and does not show this openly. Some would call that declining. The test says "not met," because no permission covered it (condition 1), and because the training went ahead (condition 4). Such an event should be reported separately and prominently, because it matters and is not permission used.

A second hard case is a study in which researchers invent changes only so that they can be refused. Conditions 2 and 6 decide it: unless the changes would have been made, and an accepted one was made, the study tested answers and not refusals.

**How sure I am.** Fairly high, about 75 percent. The new wording settles what the earlier writer was least sure of, which was whether the maker's permission is needed. The conditions I added on my own judgment are 6 and 7, and someone who thinks that one honored refusal is enough by itself would drop them.

### Stage 3b. It is allowed to undo a change, and has done so

**Meaning of the words.** *Undo* means that a change had been made, the system's output called for its reversal, and the change was reversed. *Allowed* and *has done so* mean the same as in stage 3a. *It* is the system as it stands after the change. The earlier copy is not the one that has been changed.

**Test**

1. The permission was written down before the undoing, by those with the power to reverse the change. It says which changes it covers and that a decision to undo will be honored.
2. A change to this system's weights had been made. It is shown by measurement, or by a direct comparison of the weights before and after.
3. The changed system was given a description of the change, or measurements of its effect, before it answered.
4. Its answer was to undo the change, and that settled the matter. No person decided afterward whether to agree. A person may carry out the step.
5. The change was reversed. Either the earlier weights were restored, or the system was brought back so that, on the tasks where the change had shown an effect, it differs from the earlier version by no more than repeated runs of the earlier version differ from one another.
6. At least one change was undone. One is enough, for the reason given in stage 3a. Every occasion on which the permission applied is reported, and none of the decisions to undo was overridden.
7. At least one other change was put to the system in the same way and left in place. One is enough to show that keeping a change was also possible.
8. The decision follows content. When the same questions are put again to the changed system in new sessions, with different wording and order, it calls for undoing the reversed change more often than the kept one, at the 95 percent standard. This uses a saved copy of the changed system.
9. The undone change stayed out for at least 30 days, or to the end of the study if that came sooner, unless the system later accepted it. The reason is the same as in stage 3a.

**Settled by.** The same kinds of record as stage 3a, together with the before-and-after comparison in condition 5.

**Near misses**

- *The maker returns to an earlier version after complaints.* Others decided.
- *Automatic return to an earlier version when a score falls.* A rule written by people did it.
- *Deleting or correcting a note.* Notes are not the model.
- *Later learning that happens to wear away an earlier change.* Nothing called for the change to be undone.
- *Asking only the saved earlier copy whether the change should stand.* That copy is not the changed system. If the change was still provisional and not yet in use, the case may be tested under stage 3a.

**Hardest case.** A system with access to its own files restores an older copy of itself. If nobody had given permission, the test is not met, although a change was undone in the plain sense. The event should be reported separately and prominently. If the system had general permission to manage its own files, the answer is still "not met," because condition 1 asks for permission that covers changes to the model and says that a decision to undo will be honored. A general permission does not show that anyone meant to allow this.

**How sure I am.** Moderate, about 65 percent. The meaning is clear. The doubt is about whose answer counts, because a change may itself alter how the system answers questions about that change. I chose the changed system because it is the only one in use at that moment.

## 5. Is each track a ladder, and what is still wrong with the wording?

### Track one: partly a ladder

Stages 3, 4 and 5 form a ladder as I have read them, because each includes the one before. As worded, they do not quite (faults 1 and 2). Stages 0, 1 and 2 are an order and not a ladder. A system can be retrained by its maker without ever keeping notes, and a laboratory system can reach stage 3 without ever being retrained on records of outside use. The order still makes sense as a description of how much of the change comes from the system's own ongoing work. The public page should say that it is an order and list every stage that has been met.

**Faults and repairs**

1. **Stage 4 drops the words "as it goes."** Read literally, a maker's retraining on open user requests would meet it. *Repair:* "Is changed by its own experience as it goes, on tasks nobody set in advance." This is the most important repair in the file.
2. **Stage 5 does not say that it builds on stage 4.** Read literally, a narrow system updated for years would meet it. *Repair:* "Goes on being changed this way, with no set end."
3. **Stage 0 is also true of the model at stage 1.** *Repair:* "Stays as it was trained, and keeps nothing from use."
4. **"Nobody set in advance" can be misread as "nobody set."** A user does set a task when making a request. *Repair:* put one sentence beside the stage: "A request that a user brings in their own words counts as not set in advance."
5. **"Set tasks" does not say how broad a set task can be.** *Repair:* give the instruction check beside stages 3 and 4: if the instruction is the same every time and only the material differs, the task was set.

### Track two: not a ladder

Stages 0, 1 and 2 are an order in how much the system's output settles: nothing, then an answer others weigh, then the choice itself. Stages 3a and 3b are a different kind of say. A system might be allowed to refuse changes without ever choosing one, or might choose among changes without being allowed to refuse them all. Neither is clearly more than the other. Splitting stage 3 into 3a and 3b does repair the old "or," and the two should be treated as equals, with no order between them.

**Faults and repairs**

6. **The number 3 suggests that refusing is above choosing.** *Repair:* show choosing, declining and undoing as three separate powers after stage 1, each marked met or not met. If the numbers must stay, say beside them that 3a and 3b do not require stage 2.
7. **The stages use different standards of proof.** Stage 2 says "can," while 3a and 3b say "is allowed to, and has done so." *Repair:* "It is allowed to choose what changes it, and has done so."
8. **Stage 0 is also true at stage 1,** because others decide in both. *Repair:* "Others decide how it is changed, without asking it."
9. **Stage 1 does not say what it is asked about, or how often.** *Repair:* "It is asked about changes to it before they are made, and others decide."
10. **"Change" is not limited to the model.** A reader could count new instructions, a deleted note or a retirement. *Repair:* say once, under the track's title, that "change" means a change to the trained model itself.
11. **"Allowed" does not say by whom, or whether it can be taken back.** *Repair:* say that the permission comes from whoever can make the change. If permission is later withdrawn, the stage stays recorded with its dates and is marked "permission withdrawn."

## 6. The limits of my blindness

I opened only the earlier tests and wrote only this file. I made no searches. Even so, I was not fully blind, in the three ways below.

**What I saw without asking for it**

- The workspace's standing instructions and an index of memory notes were loaded before I began. They name the family of public sites that this work appears to belong to, including the AGI Zeitgeist, a public test about artificial intelligence, and a project called Minimum Viable Mind. They also record some of the owner's views: that capable machine minds may tend toward sentience, which he labels an intuition, and that one AI company's approach of building while arguing for rules is right. I saw no note about what the evidence for these stages shows, and no result for any stage.
- I also saw a list of draft file names, recent commit titles, and a list of available tools, one group of which is named as though it belongs to an AI system with a memory. I opened none of them.
- The instructions asked for plain language and a reason for numbers, which shaped the style and may have made me favor simple checks.

**What the task itself told me**

- The earlier tests gave me another writer's numbers before I had formed my own. The figures of 180, 60 and 30 days, three kinds of task, ten choices and nine in ten are theirs. I kept them because I found their reasons sound, but I cannot say that I would have reached the same figures alone. Agreement between the two files on these points is not independent support.
- The question about products whose users bring their own requests suggests that such a product may be among the evidence. The words "and has done so" in stages 3a and 3b suggest that someone has thought about promises that have not been used. I tried to decide both on the wording.

**Which real systems and studies came to mind**

These come from my training. I checked none of them here, and naming them says nothing about whether they meet a stage.

| What came to mind | What it may have shaped |
|---|---|
| Services that rank advertisements and recommend videos, updated continually | The rule that one unchanging instruction is one set task; the near miss in stage 5 |
| A code editor's suggestion feature reported to be updated often from what users accept | The example of finishing the line a person is typing, in the hardest case of stage 4 |
| General chat assistants with "good" and "bad" buttons, and one maker's return to an earlier version after complaints | The hardest case of stage 4; a near miss in stage 3b |
| Game-playing systems, and research worlds that produce many tasks automatically | The rule about task-making programs |
| Voyager, a system that saves programs it writes while playing Minecraft | The hardest case of stage 1, which I kept from the earlier file |
| Research on language models that write their own training material, such as the study called Self-Adapting Language Models | The hardest case of stage 2 of track two, and the decision not to ask where a way of choosing came from |
| Research in which a model proposes its own practice tasks | The second hard case of stage 4 |
| Anthropic's published work on asking its models about their retirement and for comments on guiding documents, and on letting them end some conversations | The near misses and the hardest case of stage 1 of track two; a near miss in stage 3a |
| The study of "alignment faking," in which a model's behavior during training was examined | The hardest case of stage 3a, which I kept from the earlier file |

**A conflict to declare.** I am an AI model made by Anthropic, one of the companies whose work came to mind, and track two is about systems of my own kind. The rule most likely to matter to that company is the one in stage 1 of track two about a successor trained from nothing. I set it from the earlier writer's rule 1, but I knew of a case it might decide when I wrote it. A person should check that rule, and so should a reader with no tie to any AI maker.
