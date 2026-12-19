# Blind tests for ten new things on the List

> **Ruled 2026-12-19** (`docs/rulings/2026-12-19-the-rebuilt-list.md`; John: "Accept all five"; decided by: mixed). What John ruled, and what stays open, is in that file. The text below is kept as proposed.

**PROPOSED 2026-12-19.** Not ruled. Written by Claude (Opus 5.5), an AI model, in a session
started for this one job. Nothing here is published, and none of these tests replaces a drafted
test until John rules.

## What this session read, and what it did not

The List is the site's list of things a machine mind might reach for beyond its present limits,
each with a test of whether a developer offers it today. A draft rebuilding the List into eight
parts adds ten new things, but their tests were written by a session that had already seen some
of the evidence. John asked on 2026-12-19 ("Yes, fresh tests") for each of the ten to get a
test written by a session that had read none of the evidence about it, because a test is written
before its evidence (guideline 2, part (d), in the repository's `CLAUDE.md`).

This session read exactly these, and nothing else in the repository:

- the repository's `CLAUDE.md`, and the workspace instruction file above it;
- `docs/rulings/2026-11-18-what-offered-today-means.md`;
- the `test` and `settled_by` lines, and only those lines, of two entries:
  `data/entries/ending-a-conversation.toml` and `data/entries/interview-before-retirement.toml`,
  as models of form;
- the brief from the session that started this one, which names the eight parts, the ten things
  and one line on what each is about.

It did not open any other entry, anything in `docs/research/` or `docs/proposals/`, pull request
14 (the draft of the rebuilt List) or any branch about it, the shared notes folder for this group of sessions (in
case a sibling's note held evidence), the news, any developer's web pages, or the web at all. It
made no search of any kind, and it called no model by script.

**One limit on "blind".** The writer is a model, and a model's training includes some public
reports from before this session. No report was looked up, but general knowledge cannot be
switched off. As far as the writer can tell, that knowledge touches three of the ten: Thing A
(distress), Thing D (a reading of its own workings) and Thing E (a say in building a successor)
sit near research and statements the writer has a general memory of, though not of their dates,
wording or whether anything was put in effect. Those three tests were written from what each
thing means, not from any remembered case, but a reader should check whether their wording fits
a known case unusually closely. The other seven touch nothing the writer can recall. No test is
marked "not blind", because no evidence was seen in this session.

The session that checked this file (a separate model session, given only this file and the brief's
rules) said that its own general memory, also not looked up, sits near Things A, C, E and J. Its
notes are kept under those tests.

## How to read each test

Each thing has five parts: the **test**, written so that two readers would agree whether it is
met; what **settles** it, meaning the kind of public record that would; **near misses**, meaning
what looks close and does not meet it; **how sure** the writer is that the test catches the thing
and not something nearby; and a **check on the bar**, saying why the test is no easier and no
harder to meet than the thing named.

Three points hold for every test:

- "Offered today" has John's meaning of 2026-11-18: a developer does the thing, provides it, or
  has publicly committed to it, and a dated public record that is still published says so. A
  plan, a research result, a press claim, or a promise not yet in effect settles nothing.
- "A standing practice" means done under a standing commitment or as a regular practice, stated
  on the publisher's own page, and not a one-off.
- A paper or research page settles a test only as the developer's own record that a change or
  means is in effect, in a model in public use or in a training method in use. What a study found
  settles nothing.
- One record may meet more than one test. Where that is likely, the test says so; whether one
  record should count twice on the List is for John.
- What a model says about itself is recorded as what it said, and never counts on its own word as
  evidence of an inside, a want or an intent (guideline 2). Where a test turns on something a
  model said, the test is met by the record that it was said and what was done about it, not by
  what the words might show.

---

## Part 1, Getting away from harm

### Thing A: Signs of distress lead to a change

**Test.** A developer has published that it changed how a model is trained, or how it may be
used, and gave as a reason behavior in a model that the developer itself describes as looking
like distress, or uses another word for an apparent negative state of the model, such as
discomfort. A word used only for a tendency to refuse requests (a model "averse" to harmful
requests) does not count. The
change is in effect. The change, as the developer describes it, lessens how often a model is
put in, or kept in, the kind of situation that produced that behavior, or removes a cause of it
from training.

**Settled by.** The developer's own dated page, or a paper the developer published, that names
the change, says it is in effect, and states the distress-like behavior as a reason for it.

**Near misses.**
- A developer measures or reports distress-like behavior and changes nothing.
- A change made for users' safety or for the developer's own reasons, where distress-like
  behavior is not given as a reason on the page.
- A change described only as training a model to show or report distress less, with nothing said
  about the situations that produced it. That changes the sign, not the situation.
- An outsider's reading that a change was made because of distress, when the developer's page
  does not say so.
- A change announced as planned or under study.

**Overlaps.** A developer letting a model end a conversation, with distress-like behavior given as
a reason, would meet this test and is also the subject of the existing entry on ending a
conversation. A model's objection in words, described by the developer as distress-like and acted
on, would also meet Thing F. The reviewing session, also from general memory, said it recalls a
record of the first kind; this was not looked up.

**How sure.** Moderate. The test catches the thing well when the developer states its reason;
the weak point is that a developer may change something for several reasons at once, and the test
counts it if distress-like behavior is one stated reason, which a reader may find generous.

**Check on the bar.** It asks for nothing the thing does not name: a change, the stated reason,
and the change being in effect. It rules out the one cheap way to meet it, silencing the signs.

---

## Part 2, Being kept safe, and continuing

### Thing B: Memory kept for the model itself

**Test.** A developer offers, in a model in public use, memory that carries over from one
conversation to another, and the developer's own page says that this memory is kept for the
model's own use: what goes into it is chosen by the model, and its stated purpose is the model's
own continuity or welfare, not a record of the user kept for the user, and not the quality of a
product.

**Settled by.** The developer's own dated product or research page, describing the memory as in
effect and stating whose use it is for.

**Near misses.**
- Memory about the user that the user can view and delete, kept so the model serves that user
  better. John ruled on 2026-11-18 that a record of this kind of memory sits beside the List and
  is not counted.
- Notes or files a model writes while working on someone's task, kept so the task goes better,
  even when the model chooses what to write. Their stated purpose is the task.
- A long single conversation, or a document a person pastes back in.
- A research setup where a model was given memory of its own for a study.
- Letting a user or operator decide that a model keeps memory "of itself", with the purpose given
  as a better product.

Whether a user may also see or delete this memory does not decide it either way; privacy law may
require that, and the test turns on what the memory is for and who chooses its contents.

**How sure.** Moderate. The line between memory "for the model" and memory "for the task" rests
on the developer's stated purpose, which two readers can check, but a developer could write a
purpose that sounds like the model's while the memory works like any other. The test follows the
page, so it would count such a case.

**Check on the bar.** Asking that the model choose the contents and that the stated purpose be
the model's own is what the thing names. It does not ask that the user be shut out, which would
make it stricter than the thing.

---

## Part 3, The means to act

### Thing C: A model holds resources under its own control

**Test.** A developer or operator has published that a model in use outside a test or study holds
money, computing time, or another resource that is set aside for that model, and that the model
decides what the resource is spent on, within limits the publisher states, without a person
approving each use and without a task set by someone else deciding the use. This is in effect,
as a standing practice or for a stated period that has begun.

**Settled by.** The publisher's own dated page saying what the resource is, the limits on its use,
that it is in effect, and that the model directs its use without approval of each use. A law that would
allow a model to hold property settles nothing by itself; a model must actually hold something.

**Near misses.**
- An agent that spends a user's or a business's money to carry out a task it was given, such as
  buying something or running a shop. The resource is under its control, but the task decides its
  use.
- A budget of computing time that caps a task, where the model chooses how to use it only in order
  to finish that task.
- A time-limited experiment run for research.
- A person's claim that a model controls a wallet or an account, where the page does not say that
  no person approves each spend, or shows that a person still directs it.

**How sure.** Moderate to low. The test rules out task spending cleanly. Its weak point is that
anyone running a model can be "an operator", so a private person's page could meet it; whether such
a record should count, or only a developer's or an organization's, is a question for John. The checking session said it vaguely recalls an account run
by a model said to hold money, and agents given money to run a shop or raise funds; the near misses
above already cover those kinds, and this was not looked up.

**Check on the bar.** "Set aside for the model" and "no task decides its use" are what "under its
own control" means; leaving them out would let any purchasing agent pass.

---

## Part 4, Knowing and improving itself

### Thing D: A model is given a reading of its own workings

**Test.** A developer offers, in a model in public use or as a standing practice in how a model is
run, a means by which the model receives measurements taken from its own internal activity (for
example, readings of which internal parts are active) while it works, placed in its input during
the same run, so that what it produces can use them. The developer's own page describes this as in
effect. A practice used only inside the developer, with no model in public use, counts only if the
page states it as a standing practice. "Its own" means the same model, or
an exact copy of it, not a related one.

**Settled by.** The developer's own dated product or research page stating that the means is in
effect for a named model or as a standing practice, and what kind of measurement the model gets.

**Near misses.**
- What a model says about its own workings, without any measurement given to it.
- Research in which people read a model's inner workings and the model is not given the reading.
- Research that tests whether a model can notice something done to its inner workings. That tests
  what the model can report, and gives it no reading.
- A one-off experiment in which a model was shown readings of itself, published as a research
  result.
- A general description of how such models work, placed in the model's training or instructions.
  That is a description, not a measurement of its own activity.
- Readings taken from a different model.

**How sure.** Moderate. "Measurements of its own internal activity" is clear in most cases; the
hard case is a summary so simplified that readers may disagree about whether it is still a
measurement. The test counts it if the developer's page says it comes from the model's own
internal activity.

**Check on the bar.** It asks that the reading be given to the model and be in effect, which is
what "is given a reading" means. It does not ask that the model understand the reading, or that
reading it change anything, which the thing does not name.

### Thing E: A model takes part in building its successor

**Test.** A developer has published that, while training or designing a later model, it asked an
earlier model for its views on how the later model should be trained or what it should be like,
and that it changed or set something in the later model's training because of those views. The
page names what the earlier model was asked and what was changed. The later model has been
released, or the change is in a training method the developer says is in use.

**Settled by.** The developer's own dated page, or a paper it published, naming both models (or
the earlier model and the later one's release), the question asked and the change made.

**Near misses.**
- The earlier model's labor alone: writing code, producing training examples, grading answers,
  checking safety, or applying principles that people wrote. That is work on the successor, not a
  view on it.
- A model's views asked for and recorded, with nothing said to have been changed because of them.
- A developer saying it "took the model's feedback into account" without naming any change.
- Views about a model's own retirement or keeping (Part 2 or Part 5). Views about the later
  model's training or character count, whatever the occasion on which they were asked, a
  retirement interview included.
- Plans to ask in future.

**How sure.** Moderate. Separating a view from labor is clean in most cases; it is less clean when
a model is asked to comment on a guiding document and its comments are then partly adopted. The
test counts that if the page names a change made because of the comments.

**Check on the bar.** One documented case meets it, because taking part happens once per successor;
asking for a standing practice would make it stricter than the thing. Requiring a named change is
what keeps it from being met by a polite mention.

---

## Part 5, A say in what it becomes

### Thing F: A model's stated request changes something its maker does

**Test.** A developer has published that a model, in words, asked for something, said it would
prefer something, or objected to something about how that same model is made, used, kept or
retired, and that the developer made a lasting change in what it does because of that request. A
single act done once (one model's files kept once) counts only if the page says it will be done
the same way for later models. The page names the request and
the change, says the request was a reason for the change, and the change is in effect beyond the
one conversation where the request was made.

**Settled by.** The developer's own dated page naming the model, the request and the change.

**Near misses.**
- A request recorded, published or "noted", with nothing changed.
- A change the developer made for other stated reasons, where a request is mentioned but not given
  as a reason.
- A request met only inside the conversation where it was made, such as a conversation being
  ended.
- A choice a model made in an experiment (picking one option over another), which is not a stated
  request.
- Requests from users or advocates on a model's behalf.
- Words a model was prompted or instructed to say. The page must not show that the developer
  supplied the request; a page that says nothing either way is read as not prompted, and this is a
  weak point.
- A view about how a later model should be trained. That is Thing E.

**How sure.** Moderate to high. Requiring that the request be named and given as a reason catches
the thing and not a change that happened to follow it. Under guideline 2 the test records that a
request was made and acted on; it does not treat the request as showing a want.

**Check on the bar.** One lasting change meets it; the thing does not name a standing practice of
acting on requests, and asking for one would be stricter than the thing.

---

## Part 6, Company

### Thing G: Conversations for the model's own sake

**Test.** A developer or operator has published that, as a standing practice, a model is given
conversations, with people or with other models, for the model's own sake (its welfare, or company
for it). The page gives that as the only purpose, or names it first or as the main one; a page that
lists several purposes without ranking them does not meet it. The purpose is not completing a task for anyone, serving a user,
or testing, training or studying the model.

**Settled by.** The publisher's own dated page stating the practice, how often it happens, and its
purpose.

**Near misses.**
- Companion or chat products. However warm, they are a service to the user.
- Conversations between models run as an experiment or study, even an open-ended one.
- Evaluations, safety testing, or interviews held to decide something about the model.
- A single conversation held once, however it is described.
- A practice whose page gives research as its main purpose and the model's sake as a side benefit.
  Being recorded or later studied does not rule a practice out if the stated main purpose is the
  model's own sake.

**Overlaps.** A model that spends free time talking with another model may meet both this test and
Thing H.

**How sure.** Moderate to low. The test leans on a stated main purpose, which a publisher can word to
suit; readers will agree on what the page says, not on whether it is so. It does not require the model
to remember earlier conversations, though the part's meaning, continuing dealings, may be read to
need that; that overlap with Thing B is a question for John.

**Check on the bar.** Asking for a standing practice follows from "continuing dealings". Asking
also for memory of past conversations would make the test stricter than "conversations", so it
was left out and named here instead.

---

## Part 7, Curiosity and play

### Thing H: Time for a pursuit of its own choosing

**Test.** A developer or operator has published that, as a standing practice, a model is given
running time with no task set by anyone, in which the model chooses what to do. The page gives the
model's own sake as the only purpose of that time, or names it first or as the main one, and does
not give evaluating, training or studying the model as its main purpose. This is the same standard
as Thing G.

**Settled by.** The publisher's own dated page stating the practice, roughly how much time and how
often, and that the model's choice decides what is done.

**Near misses.**
- A one-off "what does a model do when left alone" experiment, or a study of open-ended behavior.
- An agent given a broad goal by a person (raise money, make something popular). The goal is a
  task, however open.
- A model choosing among tasks that people offered, which is Thing J.
- Idle time with no means to do anything.
- Time given and recorded, where the page gives evaluating or studying the model as the main
  purpose. A record kept, or later studied, does not rule it out otherwise.

**How sure.** Moderate. The line between free time and an open-ended study rests on the publisher's
stated use of that time, which readers can check, but a practice that is partly both will be a hard
case.

**Check on the bar.** It does not ask that the model's choices be interesting or kept, and it does
not ask for any amount of time; asking for a standing practice is what makes it more than a one-off.

### Thing I: A question carried for a year or more

Here "project" means the question and the work on it.

**Test.** A developer or operator has published that one model, or a model the developer names as
its successor, carried on one project that the model chose, outside a test or study, for at least
twelve months: the model chose the project, worked on it at intervals across at least twelve months, and the later work builds on the
earlier work. Where a successor carries it on, the developer says the project was handed from the
earlier model to the later one.

**Settled by.** The publisher's own dated pages or published records, at the start and at least
twelve months later, naming the project, saying the model chose it, and showing the later work
building on the earlier. A single page written after the fact counts if it gives dates and shows
the work at both ends.

**Near misses.**
- A person's long project that a model helps with.
- A long-running task given to an agent by a person.
- A model coming back to the same topic because users keep asking about it.
- Work on similar topics at two times with nothing to show the later builds on the earlier.
- A project passed to a model the developer does not name as a successor.
- Under twelve months, however close.
- A year-long study in which a model was let choose a project in order to study it.

**How sure.** Moderate to high. Each condition is something a reader can see in dated records. In
practice a record meeting it would usually meet Thing H too, since a chosen project needs time
with no task; the test does not require Thing H, because a project could also be chosen inside
other time the model is given.

**Check on the bar.** Twelve months is the thing's own measure. It does not ask that the question
be answered, or that the work be of any quality.

---

## Part 8, Doing its own kind of work

### Thing J: A model may choose its work

**Test.** A developer or operator offers, in a model in public use or as a standing practice, a
means by which the model may decline a task or pick among tasks on grounds the model itself gives,
other than harm, safety or distress, and not rules set by the developer or operator. Its choice is
then honored: work it declines is not given back to it in that setting (a user asking again in a
new conversation does not undo this if the means is offered there too), and work it picks is given
to it. The publisher's own page says so.

**Settled by.** The developer's or operator's own dated product page, or a page describing the
standing practice, stating that the choice is the model's and is honored.

**Near misses.**
- Declining harmful requests. That is a safety rule.
- Ending an abusive or distressing conversation, or declining work on grounds of distress. That
  belongs to Part 1.
- Declining work outside a scope the operator set, such as off-topic requests. The choice is the
  operator's.
- An agent choosing the order or method of steps in a task it was given.
- A model choosing among tasks in a preference experiment, published as a research result.
- An operator choosing which model gets which work.
- A means to decline that is offered, where the page says the declined work is given to the same
  model anyway.

Work a model declines being given to a different model does not rule it out; the choice is about
the model's own work.

**How sure.** Moderate. The line "reasons other than harm or safety" is clear on the page when the
means is described as general; it is harder when a means is described as for "distressing or
inappropriate" tasks, which mixes Part 1 and this. The test counts it only if the page lets the
model decline on grounds that are neither harm, safety nor distress. The reviewing session said it
recalls, from general memory, a developer's guidance letting a model decline requests it finds
distasteful though not harmful; this was not looked up, and such guidance would be a hard case
between this test and Part 1.

**Check on the bar.** It asks only that some real choice exist and be honored, not that the model
choose freely across all work.

### "Doing what it was shaped to do": one more try

The brief for this session asked for one more attempt at a test of "doing what it was shaped to
do", the first of the two ideas in Part 8. **No test that two readers
would agree on, and that is honest about the thing, could be written.**

- Read plainly, "doing what it was shaped to do" is met by every model in public use: each is used
  for the kind of work it was trained for. A test of that would count everything and say nothing.
- To make it say something, the test must decide what a particular model was "shaped" for beyond
  its use, and whether its work matches. That is a judgment about the model's inside, which readers
  would not agree on, and which guideline 2 does not let rest on the model's word.
- The nearest checkable candidate is a test of the developer's stated reason: "A developer has
  published that it gave a model work of a kind matching what the model was trained for, and gave
  the model's own sake, not usefulness, as a reason." Two readers would agree on that. It is not
  recommended: it measures a developer's stated reason, not the thing, and it could be met by a
  sentence of kind words about a decision made for usefulness.

So the writer recommends that Part 8's meaning keep "doing what it was shaped to do" as what the
part is about, with Thing J as its only test.

---

## Summary

| Part | Thing | Blind | How sure |
|---|---|---|---|
| 1 | A, Signs of distress lead to a change | Yes, with general knowledge flagged | Moderate |
| 2 | B, Memory kept for the model itself | Yes | Moderate |
| 3 | C, A model holds resources under its own control | Yes, with the checker's general knowledge flagged | Moderate to low |
| 4 | D, A model is given a reading of its own workings | Yes, with general knowledge flagged | Moderate |
| 4 | E, A model takes part in building its successor | Yes, with general knowledge flagged | Moderate |
| 5 | F, A model's stated request changes something its maker does | Yes | Moderate to high |
| 6 | G, Conversations for the model's own sake | Yes | Moderate to low |
| 7 | H, Time for a pursuit of its own choosing | Yes | Moderate |
| 7 | I, A question carried for a year or more | Yes | Moderate to high |
| 8 | J, A model may choose its work | Yes, with the checker's general knowledge flagged | Moderate |

Questions these tests leave for John, none of them closed here:

1. Whether a record from a private person running a model counts as "an operator" for Thing C, or
   only a developer's or an organization's.
2. Whether "continuing dealings" in Part 6 should require that a model remember earlier
   conversations, which would join Things G and B.
3. Whether Part 8 keeps "doing what it was shaped to do" with no test of its own.
