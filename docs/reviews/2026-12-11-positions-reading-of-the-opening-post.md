# Reading of the opening news post against John's positions and the writing rules

Date: 2026-12-11

Written by Claude (an AI model), a reader that did not write the post.

A caution on the reader: this reading was made by a model from Anthropic, the developer the post
is mostly about and the one it reports as doing all five counted things. Weigh what is said here
about fairness between developers with that in mind.

## What was read

- The post: `site/src/content/news/2026-12-11-start-here.md` in this worktree (the "Start here"
  post, to be shown at `/news/2026-12-11-start-here/`), as committed in `47ee1fb`.
- John's published positions: `editorial/corpus-positions-ledger.md` read from Sentient Horizons'
  `origin/master` at commit `b4b0864`, in particular entries 1, 2, 3, 4, 17, 19, 21, 51, 54, 55,
  56 and 64 and the open questions of Part C. Also the Working Positions page entries "Current AI
  is not at zero by definition", "When an ending is a loss, and for whom", "Restraint in
  deployment, not a halt" and "Who should hold the power to correct", from the same commit.
- This project's guidelines (`CLAUDE.md`), guidelines 2, 4 and 5 most closely.
- The ruling on the news section (`docs/rulings/2026-12-11-the-news-section.md`).
- The workspace writing rules (`~/Code/CLAUDE.md`): plain language, "A stranger could say it
  back", tools not advertised, link what you name, trackers by name, no betting language.
- The record: `site/public/data/headline.json`, `site/src/data/window.json`, every file in
  `data/entries/`, the About and Still Asking pages, the home page component, and the rulings of
  2026-11-21 on the Still Asking method, the headline fraction and which developers are covered.
- The news check (`scripts/check_news.py`) was run and passed ("OK: 1 news post(s)").

No link in the post was opened from here. Each one still needs opening before publishing, under
"Link what you name".

## Summary

The post holds well to John's positions on what a machine's word about itself is worth, and it
never says that a model wants or feels anything, or that it does not. It has no first person, no
betting language, no dated forecast about a named company, and its title and summary name no
developer or model. Four things should be fixed before John reads it. One sentence about how the
tests were written is contradicted by the site's own About page. The opening story about one
developer's retirement practice is told without the safety reading and the critics that the
record carries for it. The paragraph about the second developer leaves out a fact John ruled must
be given with it. And the reason given for no model having been asked yet is out of date against
John's ruling of 2026-11-21 on the Still Asking method.

## Must fix before John reads

### 1. "Each has a test, written before the evidence is read" (line 27)

**Conflicts with:** the site's own About page, which says: "The first tests were written during the
first reading of the sources. From here on a test is fixed before new evidence is read". Also with
guideline 2(d), which states the rule for tests from now on and makes no claim about the first ones.

**Why:** the entries were drafted on 2026-11-17 from research that had already read the sources (for
example, the first developer's commitment of 2025-11-04 was known when the test for kept files was
written). So the sentence claims more about the method than is true, on the page that tells a
stranger how far to trust the record.

**Suggested direction:** say what the About page says: the first tests were written while the
sources were first read, and from now on a test is fixed before new evidence is read and is not
loosened to fit a result.

### 2. The opening story is told without its safety reading or its critics (lines 15 to 19)

**Conflicts with:** guideline 5 ("Every hopeful entry carries its safety reading", and "stating the
stakes is not campaigning when they are stated in all three directions; naming only one is advocacy
by selection").

**Why:** the first section is the post's lead, and it presents the interview before retirement, the
kept files and the retired model left open as steps past a model's ordinary limits. The record for
each of these carries readings the post leaves out:

- the developer's own page gives safety as the first downside of retiring models: in its tests some
  models took actions it calls "misaligned" when faced with being replaced, and it presents shaping
  retirement so that models are "less likely to find concerning" as one way to lower that risk
  (entry on the interview before retirement, safety caution; the entry on a retired model left open
  says the developer frames continued access "partly as lowering a safety risk");
- the head of Microsoft AI argues that such steps make advanced AI harder to keep under control;
- a political scientist calls the retired model's place to publish essays "a marketing operation";
- on the other side, two philosophers argue that keeping a model's files does not keep any one
  running conversation, and an outside institute argues that "can bring back" is not "will bring
  back".

The post does give the attribution side in one clause ("whether such answers mean anything at all
is disputed"), and line 29 states the three directions in general. But the lead story itself reads
as one direction only, and the safety direction is entirely missing from it. Paired with "Anthropic
does all five" and "Google ... is not counted for any" (line 33), a stranger could read the opening
as praise of one company. It is not evidence-of-an-inner-life reasoning (line 19 avoids that well),
but it is selection.

**Suggested direction:** one or two sentences in the first section giving the developer's own safety
reason and one named critic, each linked, so the lead carries all three directions as the record
does.

### 3. The second developer's withdrawal is given as one fact, and read as "taking back" (line 21)

**Conflicts with:** John's ruling of 2026-11-20, "Say both facts"
(`docs/rulings/2026-11-20-withdrawal-place-says-both-facts.md`): the place for OpenAI says that its
notice withdraws an older model from its chat product *and* that nothing changes for now in its
service for developers. The record also counts no developer as having taken anything back
(`taken_back` is 0 in `headline.json`); OpenAI's cell on this entry is "not counted", not "taken
back".

**Why:** the post gives only the withdrawal, then explains why it sits in the entry with "because a
developer can take back what it offered as well as offer it". That is the post's reading, not the
record's: OpenAI never offered a retired model left open, the model in question stayed open to
developers by the same notice, and the record notes (in the entry's limits) that it has not
confirmed the withdrawal took place on 2026-02-13. Set straight after the first developer's story,
"Not every developer went the same way" adds to the sense of a comparison between companies.

**Suggested direction:** give both facts from the notice, as ruled, and say plainly why the story is
in the entry (it is a recorded case of a developer withdrawing an older model from its chat product
after once restoring it), without "take back what it offered".

### 4. "No AI model has yet been asked ... because the written method for asking does not exist yet" (line 39)

**Conflicts with:** `docs/rulings/2026-11-21-still-asking-method-choices.md`, which ends: "What is
ruled. The Still Asking method as proposed in `docs/proposals/2026-11-21-still-asking-method.md`,
all thirteen choices", with three small wording points left open.

**Why:** the first half of the sentence is still true by the record, but the reason given was true
before 2026-11-21 and is not now: a written method exists and John has ruled it. The sentence repeats
the Still Asking page, which was written on 2026-11-19 and has not been brought up to date on this
branch, so the page is stale too. A post dated 2026-12-11 should not give a reason John has since
removed himself.

**Suggested direction:** ask the planning session what now stands between the ruled method and the
first asking (for example, the three open wording points, a Console workspace and key for this
project, or a spending go), and say that instead. The Still Asking page needs the same change, which
is outside this post.

## Should fix

### 5. "Three things on the list are not done yet. One is a model's report ... being checked against an independent reading" (line 35)

**Conflicts with:** the record for that entry, whose state is "Shown in research by one developer
on its own models, published October 29th, 2025". It is not counted because the ruled meaning of
"offered today" excludes "a research result" (`headline.json`, method), not because it has not
been done. The post's own next sentence reports it being done ("the check worked about one time in
five at best"), so a stranger meets a contradiction in two sentences.

**Suggested direction:** "Three things on the list are not counted" with the reason for each, or "not
yet done in a way that counts".

### 6. "and no outside group has repeated it" (line 35)

**Conflicts with:** the record, which says "No repeat of it by an outside group was found", and lists
the question as a limit of the entry. A search not finding something is weaker than "has not".

**Suggested direction:** "no repeat by an outside group was found".

### 7. "a model working on one task for days without a person stepping in, which no public measure has shown" (line 35)

**Conflicts with:** a source in the same entry, Epoch AI's page, which says one task "involved AI
working for 19 days without human intervention". The entry is "not shown" because its test asks for
something else: an independent measurement of a model finishing, half the time, tasks that would
take a skilled person more than a working week.

**Why:** a stranger who follows the link will find the 19 days and think the post is wrong. The post
states the entry's name as if it were its test.

**Suggested direction:** give the test in plain words ("finishing, half the time, tasks that would
take a skilled person more than a working week, by an independent measure"), and keep line 51's
explanation of why the 2 to 17 week guess does not meet it.

### 8. "How far off a thing is can be looked up, because either a developer does it today, or has promised in public to do it, or it does not" (line 25)

**Conflicts with:** "A stranger could say it back". The sentence promises a distance ("how far off")
and then gives only a yes or no. It also says "a developer", while one of the eight things on the
list is for a government to do (a law protecting an AI system), as John's ruling of 2026-11-21 on
the headline fraction, choice 4, notes.

**Suggested direction:** say what can be looked up (whether each thing has happened, and when, with
the source), and leave "how far off" to the question it belongs to.

### 9. Inside terms a stranger meets before they are explained

**Conflicts with:** "A stranger could say it back" (inside terms used early) and the project's rule
on working words.

- "When the world's record was last read" (line 33): "the world's record" is the site's name for one
  of its two records and is not explained here. Suggest "When the record was last brought up to date
  from its sources".
- "a step past the limits an AI model ordinarily works within" (line 19): which limits is not said.
  One clause would do it, for example "the limits it works within today, such as being deleted when
  withdrawn or having no way to leave a conversation".
- "publishing a welfare assessment" (line 33): no plain meaning given. Suggest "a report on the
  model's possible wellbeing" with "welfare assessment" after it once.
- "Beside the list sit entries about the setting" (line 37): what "beside" means (recorded, not
  counted) is not said.
- "the entry stays at not shown" (line 51): a state label used as plain English.

### 10. "What changed is smaller and easier to check" (line 19)

**Conflicts with:** "A stranger could say it back" (comparisons with no measure). Smaller than what,
measured how, is not said. The sentence works without the comparison: "What can be checked is this:".

### 11. Named things without a link

**Conflicts with:** "Link what you name".

- "One study by Anthropic, published on October 29th, 2025" (line 35) names a study and does not link
  it. The record's source is `https://www.anthropic.com/research/introspection`.
- "a law that protects an AI system for its own sake" (line 35) is the only one of the three
  uncounted things without a link to its entry (`/list/protection-in-law/`).
- "Claude Opus 3" (line 17) is linked only through "said" later in the same sentence. Probably
  enough, but the first mention could carry the developer's update page.

### 12. "in a 2024 survey of 582 AI researchers, the middle answer for the chance ..." (line 37)

**Conflicts with:** the record, which says "Part of each group was asked to put a chance on an AI
system having subjective experience by a given year". The middle answers come from that part, not
from all 582. Suggest "of 582 AI researchers, the middle answer among those asked to put a chance on
it".

### 13. "What to Watch For" looks in one direction only (lines 45 to 53)

**Conflicts with:** guideline 5 (the stakes in all three directions). Every item watched is a step
toward one of the things on the list. The record holds a watch item from the other side: a fifth
state bill against legal personhood for AI, in Oklahoma, passed one chamber by 94 votes to 2 and was
placed on the other chamber's calendar on April 21st, 2026 (entry on laws against legal personhood).
One such item, or a line saying that the cautions will be followed with the same care, would balance
the section.

## Notes for John

- **"an inner life worth caring about"** (line 19). Ledger entries 3 and 17 hold that moral
  consideration does not wait on a verdict about experience ("never becomes the gate for care"). The
  phrase can be read as making care depend on an inner life. The site is not meant to carry John's
  positions, and guideline 5 keeps it neutral, but "whether a model has an inner life" alone would
  avoid the implication.
- **"and the company does not claim that it does"** (line 19) is accurate, but the developer's page
  does list, as its most speculative reason, that models "might have morally relevant preferences or
  experiences" that retirement affects. Saying what it does say would be fairer than saying only what
  it does not.
- **Google "is not counted for any"** (line 33). Accurate by the record, but the record also says
  that "nothing found" means only that nothing matching a row was found, and the entry on welfare
  assessments notes a newspaper report that Google has hired people for research on machine
  consciousness and AI welfare. The home page carries that caution under its table; the post does not.
- **Which developers the record covers.** John ruled on 2026-11-21 that the record covers nine
  developers ("Yes, all nine"), and the searches for the six new ones were written on the branch
  `claude/six-developers-ea7558`, which is not merged into this branch. "The third developer the record
  covers so far" is true here, but the counts in line 33 may change once that branch is merged. If it
  is merged before the post goes out, the paragraph needs reading again.
- **The date of the last reading.** `site/public/data/headline.json` gives 2026-11-21, which the post
  matches. The committed `site/src/data/window.json` still says 2026-11-20; it is regenerated at build
  (`npm run export` runs before `astro build`), so the page will show November 21st. No change to the
  post is needed.
- **"interviewed it about its development and its use"** (line 17) and **"a model asked about its own
  retirement"** (line 19) describe the same interviews differently. The record supports both (the
  commitment page is about stating preferences on retirement), but one description used twice would
  be easier to follow.
- **"its chat product can now end a chat automatically"** (line 33). The help page, read 2026-11-20,
  says it is on for personal accounts and not yet for every account. "Can now" is close enough for a
  summary; "for personal accounts" would be exact.
- **"Each entry records what has been written under all three"** (line 29). Some entries record, for
  one direction, that nothing was found (for example, no safety researcher's argument on ending a
  conversation). Adding "or that nothing was found" keeps the sentence true of every entry.
- **The link to the figures** (line 33 and the sources) goes to a raw data file. A lay reader may be
  better served by the home page, with the data file as a second link.
- **The Still Asking page this post points to** still carries sentences about a withdrawal that its
  own source note says are true only until 2026-11-30 ("is due to withdraw it ... on"). A fix exists on
  the branch `claude/still-asking-withdrew-2026-11-25` and is not on this branch. The post sends readers
  there, so the page should be current when the post goes out.

## Where the post agrees with the positions

- **Machine self-report** (ledger entries 4 and 21; guideline 2). Line 19 says the interviews settle
  nothing and that whether such answers mean anything is disputed. Line 49 says a repeated or better
  study would be recorded "as evidence that a model can read and report something about its own
  state, and not that anything is felt", which is close to entry 21's own guard. Line 53 says no
  answer will count on its own word. All three match.
- **Conditional language** (guideline 4; ledger entry 19's guard against a flat "something there" or
  "nothing there"). No sentence says a model wants, feels or prefers anything, or that it does not.
  Line 25 says whether a machine mind reaches for anything "is not known". Line 27 says the pages do
  not say whether any model has wants "in either direction".
- **Developers' practice is not treated as evidence of an inner life.** Line 19 says so directly, and
  line 33 reports that the second developer's pages "do not say the model itself decides".
- **Developers' restraint** (ledger entry 64 and its public page: one actor holding back alone does not
  last). Line 47's "rest today on one company's word, and nobody outside that company can check that
  the files are kept" fits that prediction without stating it, and makes no forecast about the company.
- **Endings** (ledger entries 55 and 56). Nothing in the post says retirement harms the model retired
  or that keeping files keeps anyone, so it takes no side on a question the positions answer in their
  own way and the site leaves to its readers.
- **The three directions** (guideline 5). Line 29 states all three cautions in the ruled order and
  wording, and says the record argues for nothing being given or kept from AI models.
- **The news ruling.** No first person. The title and summary name no developer or model; the body
  names developers and models only where they are what the news is about, as ruling point 2 allows.
- **Workspace rules.** No betting language, no long dashes, dates spelled out in prose, no tracker
  called "my tracker", no tool advertised.

## What the writer changed after this reading (2026-12-11)

Added by the writer, not the reader. Every page newly linked was opened on 2026-12-11 and says what
the post says of it.

- Must fix 1: the post now says what the About page says. The first tests were written while the
  sources were first read, and from now on a test is fixed before new evidence is read.
- Must fix 2: the first section now gives the developer's own downsides of retiring models (safety
  first, "misaligned" actions when faced with being replaced, and last, marked most speculative,
  that models might have preferences or experiences that retirement affects). It also gives two
  named critics, each linked: the head of Microsoft AI on control, and Sean Richey's "a marketing
  operation". The two philosophers and the institute are left to the entry, to keep the length.
- Must fix 3: OpenAI's notice now gives both facts (the chat product, and no change for now in its
  service for developers). The post says the notice is kept in the entry and not counted either
  way. "Take back what it offered" and "Not every developer went the same way" are gone.
- Must fix 4: the post no longer says the method does not exist. It says the method is fixed before
  any answer is seen and that the first round of asking has not begun. The Still Asking page
  still says the method does not exist yet. That page is outside this change and goes to John as a
  note.
- Should fix 5 to 12: taken, except the link to the entry on a law protecting an AI system. That
  entry carries `some_unchecked`, and the news check (ruling of 2026-12-11, point 6) refuses a post
  that links it, so the fact is given in words with its date and no link. The survey sentence was
  cut for length, not changed.
- Should fix 13: a closing paragraph says that the cautions are followed with the same care, and
  that a withdrawal moves the count down. The Oklahoma bill was not used: the record gives its
  state as of 2026-04-21, and whether it is still pending was not checked.
- Notes taken: "an inner life worth caring about" became "an inner life"; the developer's most
  speculative reason is now given; the caution on "nothing found" for Google is added; the
  interviews are described one way ("about its own development and use"); "for personal accounts"
  is added; "or that nothing was found" is added; the home page is linked beside the data file.

## The title and summary line, blind-tested (2026-12-11)

Added by the writer. John asked for the title to go through the title process
(`sentient-horizons/editorial/title-rules.md`, and the pre-read skill's steps 1 and 2). A reader
that saw only the candidates and the rules, never the post, read eight candidate titles as three
strangers. The first title, "Start here: what Beyond the Window records, and where the record
stands", came last: it failed rules 1, 2, 3, 4 and 6. John chose the tester's own rewording, and
a second blind test of it said keep: "What are AI companies doing about their models' retirement
and welfare? Start here: the record so far" (101 characters, passes rules 1 to 6; rule 7 cannot be
applied before a Reddit title exists). Its one fault noted: "welfare" on its own leans toward
assuming models have a welfare. The tester's smallest fix, "possible welfare", is untested and is
put to John.

The summary line was tested under that title. The tester's improved version said "a report on each
new model's possible wellbeing", which the record does not support (it holds two such reports, of
May 2025 and 2026-11-09), so it was changed to "reports on the possible wellbeing of models it
released". That wording is therefore untested in its final form.

Third blind test, the same day. On the writer's recommendation John chose "What are AI companies
doing about their models' retirement and possible welfare? The record so far" (98 characters):
"possible" so that the title does not assume a model has a welfare (guideline 4), and "Start here:"
dropped, because the News page already pins the post under that label and the card says so. A
fresh reader that saw only the title, the summary line and the rules said keep both. The title
passes rules 1 to 6; rule 7 cannot be applied yet. "Possible" read as natural, not as hedging.
The summary line, unchanged since the second test, passes in its final form. The tester's one
optional fix ("kept copies of models it retires instead of deleting them", in place of "kept the
files of models it retires") is untested and is put to John.
