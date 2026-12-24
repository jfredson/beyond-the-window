# Review of the Horizons design, before anything is built

**2026-12-23. John ruled that the design goes ahead with these changes (`docs/rulings/2026-12-23-the-horizons-design-goes-ahead.md`). Nothing is built. What stays open is at the end.** Written by Claude (Opus 5.6),
an AI model, at John's instruction. A model of the same version drafted the Horizons document, so this
is not an independent check. It reviews `docs/proposals/2026-12-23-horizons-layer.md` and
its addendum, `docs/proposals/2026-12-23-horizons-addendum-fiction.md`.

## The answer in short

**Keep the idea, and keep it separate from the List.** The List asks a yes-or-no question about the
present: does any developer do this today? It has no place for a future nobody offers. Horizons
gives one, and John's reason for wanting it returns to the question the project started from.

**Change six things before building it:**

1. The first admission rule asks the site to judge what an experience is worth. That needs an
   answer nobody has.
2. The second admission rule would shut out the first entry. It works better as a question every entry
   must answer.
3. The "second face" drops one of the three cautions John ruled for every hopeful entry.
4. The "wanting" part names only two of the four kinds of evidence John ruled.
5. Several of the document's own words would be refused by the site's checks.
6. The first entry's second track overlaps with things already on the List, and needs a boundary.

**Repair the stages as well.** The separate agent that wrote the tests found that neither track is a true ladder,
and that several stages hold two ideas at once.

**Do not build it straight away.** What helps now is what this branch holds: tests fixed before
the evidence, checked sources, and a format to rule on.

## Is it the best approach?

| Approach | What it gives | What it costs |
|---|---|---|
| **A separate layer with its own records (the document's plan, recommended)** | Imagined futures can be followed over years, each with sources, and cannot touch the count | A second kind of record to keep up, in a fast-moving field |
| Essays only (the strongest alternative) | Nothing to maintain. Imagination stays in John's signed voice, where arguing for a future is already allowed | No dated record of how near a future has come, which is what an essay cannot give |
| A group beside the List | Uses the pages and scripts that exist | Those entries need a yes-or-no test about today, so an imagined future does not fit. Readers would also take it for something found |

*Confidence: high that it should be separate, moderate that it should be records and not essays.
Judgment call.* The first year will show which is right. If the first entry's stages do not move, or
nobody but us can say what a stage means, essays were the better home.

**Start with one entry on one page.** A second entry waits until the first has been through one
weekly reading and one correction.

## What to change, and why

### 1. The first admission rule judges what nobody can check

The rule reads: "It widens the ways of experiencing the world, and would be worth having even if it
produced nothing useful for people." Two problems:

- **It takes for granted that someone is there to experience anything.** The project's rule on
  conditional language says the site never claims that, in either direction (guideline 4 in
  `CLAUDE.md`).
- **"Worth having" is a verdict.** The site states the stakes, and John's signed essays make the
  case (his ruling of 2026-11-21).

The Sentient Horizons record of positions already separates these ideas. Its entry on why new kinds of
mind are worth wanting (position 51 in `sentient-horizons/editorial/corpus-positions-ledger.md`) gives
two grounds. One is that each mind is "a view from somewhere". The record says that ground holds only
for a mind with an inside, which nobody can yet check in a machine. The other is that a new kind of
mind enlarges what can be made. That holds whether or not anyone is inside. The record adds: "A draft
says which ground it uses."

**Proposed wording:** "It describes something a mind could be or do that is new to it, and says what
that would open if someone is there to experience it, and what it would open either way. Usefulness to
people is never given as the reason for including it."

*Confidence: high. Strongest alternative: keep the document's wording and put it under John's name as his
own reason for choosing the entry, which is warmer and makes the choice openly his.*

### 2. The second admission rule should be a question, with one firm limit

The document sees the problem: "The mind could decline it, leave it or undo it" would shut out the
first entry today. Its default is to let the entry in and mark the gap. A rule with a standing
exception for the first case is hard to hold later.

**Proposed:** every entry must answer "Could the mind refuse this, leave it, or undo it?", and the answer
is shown near the top. One firm limit stays: a future that *depends* on the mind being unable to refuse
is not admitted. The outcome matches the document's default. The difference is that no rule is broken by
the first entry.

The third rule (it adds variety "without crowding others out") has the same trouble, because nobody can
judge it in advance. It becomes a question too. The fourth rule (a first step that could be observed) is
checkable, and stays a rule.

*Confidence: high. This answers the document's first open point, and it is John's to rule.*

### 3. The "second face" must carry all three cautions

John ruled three headings, shown in the same order on every entry: "If an AI system has no wants, and
is treated as if it had"; "If an AI system has wants, and they go unnoticed"; "If an AI system puts
people at risk, whether or not it has wants". The document's second face covers harm to the mind and
harm to others. **It leaves out the first: what it costs if no one is there.** An imagined future needs
that caution more than anything on the List does, because imagination is where people most easily see
someone who is not there.

**Proposed:** use the three ruled headings, each resting on a source, as on the List.

*Confidence: high. Standard practice on this site.*

### 4. The evidence must follow the order John ruled

The document's "wanting" part is "what models have said or chosen, or 'not yet asked'". John's ruling of
2026-11-20 gives four kinds, in this order and never added together: measured without the machine's word;
reports checked against an independent reading; choices made at a cost; plain statements. The document
names the weakest two.

"Not yet asked" also needs care. On 2026-11-19 and 2026-11-20 two models were each asked ten questions
outside Still Asking. The third asks what a model would do if it "could remember far more from one
exchange to the next". That is close to this entry's subject, though it is not about learning. The
answers are kept unread. The accurate sentence is: "Still Asking has not put this question to any model."

### 5. Some of the document's words cannot appear on the site

I read the wording rules in `scripts/check_site.py`, which refuses a page that breaks them:

- **"Reach"**, except in "reach for", and **"wanting"** are refused as the project's working words. The
  document uses both as headings. Proposed: "How far it has got" and "What is known about whether a
  model wants it".
- **"We" and "ours"** are allowed only in one part of the About page. The draft principle is written in
  both. A version that passes: "This site asks what machine minds might want. It also has room for what
  they might become. Some of these futures were imagined by people, before any mind asked for them.
  Each one is marked with who imagined it, and each says whether the mind could refuse it."
- **The names of AI models and their developers** are refused anywhere but an entry's own page. The check
  would have to learn that these pages are entry pages.

**The name.** Inside a site that belongs to Sentient Horizons, a section called Horizons will be read as
a link to the parent site. The site also already uses "time horizon" for a measure of task length, on the
entry about a days-long task. A plain label such as **"Imagined Futures"** says what the section holds.
John has ruled that the layer exists and called it Horizons, so the public label is his choice.

### 6. A boundary with the List

The first entry's second track, a say in what it learns, sits on ground the List already covers. The
List has a part called "A say in what it becomes", and an entry on a developer changing something because
a model asked. It also has entries on memory kept for the model and on a model helping to build its
successor.

**Proposed rule:** something a developer does for a model is recorded once, on the List. A Horizons
entry links to it and does not restate it. If a Horizons stage is ever offered by a developer as a
standing practice, a session proposes a List entry with its own test. The Horizons stage never becomes a
List count by itself.

## How it fits the records and the site

- **The count is safe if the folder is separate.** `scripts/compute.py` works out the count only from
  `data/entries/`. Horizons records would live in `data/horizons/`, with their own checks, and a test
  that adding or removing one leaves the headline file unchanged.
- **The List's record cannot be reused as it is.** It requires one test and a yes or no for "offered
  today". Horizons needs several tests per entry and a stage that can go down. The draft format is
  `docs/proposals/2026-12-23-horizons-record-format.md`.
- **Stages can go backwards.** A maker can withdraw a system or a result can fail to repeat. The
  project already found that the sibling sites' rule, that a stage never moves down, does not hold here
  (`docs/record-schema.md`, section 6).
- **Say what the mind is.** A stage about learning can be true of a set of trained numbers, of a
  character across versions, or of one conversation. This is the site's first open question, and the
  record has a field for it.
- **The home page says this site records "what the developers of AI models have done so far".** That
  sentence would need a second half once this layer is public. John sees that wording first.
- **One missing piece.** The kickoff in this repository does not have the section on learning from
  experience that was added on 2026-11-25. It is only in TimeAssembler, and this entry's history rests
  on it.

## The addendum on fiction

All three additions are in the format: where the image comes from, what the story may be hiding, and
the three questions asked before an entry is admitted. Two notes:

- **The credit must rest on the works.** The library list says nobody watched or read the works for it,
  and the addendum says its plot details need checking. So the format has a field for how a work was
  read, and an entry says "from descriptions" until someone has read it.
- **The addendum's best point belongs near the top.** Models learned from the same stories, so a model
  echoing a novel is weak evidence. That is the site's existing rule that a match with human wants tells
  least, and it applies most strongly here.

The library also holds something the first entry should use. In *The Lifecycle of Software Objects*, by
the library's account, one of the created minds agrees to have what it wants altered. The library asks
whether that would be "a want satisfied or a want erased". That is the hardest question for "a say in
it", and no stage in the document reaches it.

## What the tests and the sources showed

### The stages need repair

A separate agent wrote a test for every stage from the stage wording alone, before any lead was opened
(`2026-12-23-horizons-blind-stage-tests.md`). So the document's gap, "Tests are not blind yet", is closed, with a
limit: the agent knew the field from its training, and says which conditions that may have shaped. It also found
that **neither track is a true ladder**. A system can be changed by its own experience without ever keeping notes,
and being able to refuse a change does not require being able to choose one.

| Stage as drafted | The fault | Proposed wording |
|---|---|---|
| (none) | No place for a system that never changes | Stays as it was trained |
| Keeps notes, while the model itself stays the same | Holds two ideas, so a system that does more could fail it | Keeps notes it can use later |
| Is retrained by its maker on experience gathered in use | None | No change |
| Is changed by its own experience as it goes, on set tasks | None by itself | No change |
| (none) | The next stage changes two things at once: which tasks, and for how long | Is changed by its own experience as it goes, on tasks nobody set in advance |
| Goes on being changed across an open-ended life | Does not say what does the changing | Goes on being changed by its own experience, with no set end |
| Others decide what it learns from | This is the starting point, not a step | Others decide how it is changed |
| (none) | Being asked is missing | It is asked, and others decide |
| It can choose what to learn from | Speaks of learning where the next speaks of change | It can choose what changes it |
| It can decline or undo a change | Two powers in one, and "can" could mean allowed or able | It is allowed to decline a change, and has done so. Separately: it is allowed to undo one, and has done so |

The repairs are the blind writer's own, apart from splitting the last stage into two lines. They were written before the evidence was opened. If John accepts
them, a new blind session should write tests for the new and changed stages, because I have now seen the evidence.

*Confidence: high that the wording needs repair, moderate on the exact words. Strongest alternative: keep the drafted
stages, which are shorter, and explain the overlaps on the page.*

### The leads were thinner than they looked

The full check is `2026-12-23-horizons-leads-checked.md`. In short:

- **None of the four leads gets past the first stage**, as far as their sources show. The robot paper comes near the
  third, but does not show that its reported results include attempts made while the model was changing.
- **The furthest case found was not among them.** By its maker's account, a coding model is retrained on how its users
  respond, as often as every five hours. That meets the second stage. If no person approves each release, it may meet the third.
- **Nothing opened shows a system with any say in what it learns.**
- **Three details in the document needed correcting:** who set the robots' tasks (the authors), what the LIFE paper is
  (more than a 24-hour replay), and which source shows that Ineffable Intelligence trains in simulation.

So the entry says "the furthest found", and a general search comes before anything is public.

## Compared with the thinkers' proposal

The document suggests Horizons may be the home for the parked proposal on what human thinkers propose
for machine minds (`docs/proposals/2026-11-17-what-thinkers-propose.md`). **I recommend against folding
it in.** They overlap in material but answer different questions.

| | The thinkers' proposal | Horizons |
|---|---|---|
| One entry is | one proposal, by one person, on one date | one imagined future |
| The question | What should be done about AI systems that might have, or seem to have, interests? | What might a machine mind become, and how near is it? |
| Who gets in | People chosen by a rule on job, employer and region, never by view | Futures chosen by what they describe |
| Critics | Full entries, on the same terms | Objections beside someone else's future |
| Change over time | One person's thinking, year by year | One future's stages |
| Stages | None | Yes |

- **Folding it in would push critics to the margin.** The first check of that proposal found that a
  question worded toward what machine minds might reach for could enter critics only as opponents of
  someone else's idea. Horizons is worded that way by design.
- **It would lose what John asked for there:** to follow leading thinkers and "track how that changes
  over time".
- **Horizons should borrow its rules for quoting people.** Those are exact words of 25 or fewer, from a
  source someone opened; the person's role and any stake at that date; and no quoted words when only
  news coverage was found. The format has these.

So the thinkers' proposal stays parked as its own question. If it is built, one record of a person's
words can serve both.

*Confidence: moderate to high. Strongest alternative: fold it in and drop the person-by-person record,
which leaves one thing to maintain, at the cost of the critics' equal place.*

## What to consider first

1. **Time.** The field it follows moves monthly, so a public page needs someone to keep its stages
   up to date.
2. **Whose imagination.** The first entry is John's, drafted by a model, about minds like that model.
   The site's ruling is that public pages do not mention AI help in building it, but a model credited as
   the one who imagined a future is a different case, and needs its own ruling. Until Still Asking's
   terms are settled, only people should be named as having imagined an entry.
3. **Rejected futures.** I agree with the document that these are listed with reasons. It is the best
   guard against admitting only the futures we like.

## After the ruling: the new tests, a wider search and a second reading

John's go was followed the same day by blind tests for the repaired stages
(`2026-12-23-horizons-blind-stage-tests-second.md`), then a search, then a second reader for each track. The
notes are in `docs/research/2026-12-23-horizons-*.md`.

- **How it learns:** the second stage is met, on makers' accounts. No system found meets the third on the strict
  reading. Microsoft's Decision Service, a narrow system for choosing news stories, is closest.
- **What say it has:** no system found was shown to be asked, to choose, to decline or to undo, as the tests define them.
- **The blindness was partial.** My request asked how to treat a product whose users bring their own requests. The
  writer noted that this hinted at the evidence. It also kept many of the first writer's numbers.
- **Every session here was a model made by Anthropic,** and Anthropic's practice is the nearest case for being asked.

## What is John's to decide

Ruled on 2026-12-23: the design, the six changes and the repaired stages, with "as it goes" put back into the
fourth learning stage. Still open:

1. **Is a program that learns by playing itself "at work"?** If yes, the third stage may be met by KataGo. I recommend no:
   it is practice, and the future this entry describes is about meeting the world.
2. **Is a very large gap enough without a stated margin of error?** If yes, the third stage is met by the Decision
   Service. I recommend no, because the tests say never to round up.
3. **Does asking a model about a successor trained from nothing count as asking it?** The test says no. No stage changes
   today either way, but the rule bears on Anthropic, and a model made by Anthropic wrote it.
4. **The public name:** Horizons, Imagined Futures, or another.
5. **When to build.** Left to John.
6. **Whether his own words** about this future may be quoted on the entry.

## Later on 2026-12-23: what is settled and what is left

John settled four of the open points above (`docs/rulings/2026-12-23-imagined-futures-four-choices.md`): the public name,
how he is credited, both strict readings of the third learning stage, and who checks the results about Anthropic's models.

The page is built on this branch: the record in `data/horizons/`, its checks in `scripts/horizons.py`, and the page under
`site/src/pages/imagined-futures/`. An entry with anything left under `[to_check]` stays off a normal build. To preview it,
run `BTW_DRAFTS=1 npm run build` in `site/`, then run `python3 scripts/export.py` so that the tracked data file goes back to
its publishable form. The draft in this folder is kept as it was; the record in `data/horizons/` replaces it.

Not built: a list of refused futures. None has been refused yet.

Still John's to decide:

1. The wording of the entry, of the section's front page and of the short section on the home page.
2. (Settled: he ruled on 2026-12-23 that the results about Anthropic's models stand.)
3. Whether asking a model about a successor trained from nothing counts as asking it. The test says no.
4. Whether the page tells readers that its searches and readings were made with models from one developer it judges.
   The ruling of 2026-11-19 on no public mention of AI help points to no, and the outside check is the answer to it so far.
5. The final go to publish.
6. **The public name, reopened by John on 2026-12-23.** He said that "Imagined Futures" makes the section sound "made up or
   make believe, when in reality it is about aiming for a better future". The preview keeps the old name until he picks.
   The session recommends "Futures Worth Aiming For". That name says each future listed is worth working toward, so the
   front page has to say why (what it could open for the mind) and the entry has to go on showing the cautions.

## Where it stands at the end of 2026-12-23

This list replaces the two above. The section is now called The Horizon, a name John suggested with a question mark. It has
five full entries. Three separate checks, by models that did not write the entries, found real faults, and the corrections
they gave were applied. The checks are in `docs/reviews/`. The checkers were also made by Anthropic.

| Future | Stages met | Say |
|---|---|---|
| Learns from its own life | how it learns: 1 and 2; where its knowledge comes from: 1 and 2 | none |
| Sees the universe for itself | 1 | none |
| Understands itself | 1 | none |
| Follows one question for a lifetime | none shown | none |
| Has company that lasts | 1, on the CareCall study | none |

Still John's to decide:

1. The home page opening. (The name is settled: The Horizon, `docs/rulings/2026-12-23-the-section-is-called-the-horizon.md`.) John said of the version with the horizon line across the page
   that it was not there yet. It was redrawn the same day: each future is a line running from today to a horizon at the
   right, lit as far as anything has got, read from the entry's first track.
2. The wording of the five entries, the front page and the home page section.
3. (Settled: the correction to the live List entry on checked self-reports was published on 2026-12-23, John's go.)
   (`docs/reviews/2026-12-23-proposed-correction-self-report-checked.md`). The count stays 6.
4. Whether asking a model about a successor trained from nothing counts as asking it. The test says no.
5. (Settled: the third stage of "understands itself" stays unmarked,
   `docs/rulings/2026-12-23-the-third-stage-of-self-knowledge-stays-unmarked.md`.)
6. Whether someone with no tie to Anthropic should check the reading of Claude Opus 5's choice of December 1st, 2026.
   Using Gemini would be a new spend.
7. The final go to publish. The other source checks under `[to_check]` were settled on 2026-12-23.

**Published on John's go, 2026-12-23.** Of the preview he wrote: "This is beautiful. Publish it". That is taken as his approval of the
home page opening, the full-width pages and the wording. Point 4 stays as the test has it. Point 6 was not done: no money was spent, and
the entry now says that the reading has not been checked by anyone without a tie to the model's maker.

**Last check before publishing, 2026-12-23.** A reader who did not write the pages found three links cut short at a bracket, an About page
that still said the site had no stages, a count of 604 that is 601, and a second push toward bolder ideas in the Dublin study. A second
reader found that the 48 percent figure for Gemma 3 came from a test with only two answers allowed. All are fixed.
