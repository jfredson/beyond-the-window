# Check of two Horizon entries: "sees the universe for itself" and "follows one question"

Checked 2026-12-23 by an AI model (Claude Opus 5.6, made by Anthropic) that wrote none of the entries, tests or judgments. It shares a maker with their writers and with some of the systems judged. Each stage was judged before the two judgment files were read. Nothing but this report was changed.

Below, "Universe" is `data/horizons/sees-the-universe-for-itself.toml` and "Question" is `data/horizons/follows-one-question.toml`.

## Verdict on every stage

| Track | The entry says | This check says |
|---|---|---|
| Universe, how it sees | first stage met | Agree. Second stage: Remote Agent not shown, all others not met. Third and fourth: not met |
| Universe, what say it has | none | Agree |
| **Question, how long it can stay** | **first stage met** | **Not shown.** Second stage not shown; third and fourth not met |
| Question, what say it has | none | Agree |

### The three points to rule on

**(a) A satellite that plans its own pictures of the Earth: not met.** Section 2 of the tests says that a satellite pointed at the ground does not count as away from Earth. That decides Autonomous Sciencecraft and Dynamic Targeting. But the public wording, "Working away from Earth, it plans for itself what to look at next", does not carry that exclusion, and an ordinary reader would say an orbiting satellite is away from Earth. The test and the wording do not fit. The entry explains the exclusion only under `limits`. Fault 3 gives a repair. Widening the test instead would be a new ruling, and would not by itself pass either case: Autonomous Sciencecraft worked from a ranked list, and three linked steps were not shown for Dynamic Targeting.

**(b) The ten-week study: not shown for the first stage.** Condition 4 reads: "The notes mattered: without them, a copy repeats finished work or does reliably worse." No copy ran without notes. The paper says that removing the fixed form of its records was "briefly attempted" and "measurably degraded decision quality". It gives no figures, that is a change to the form and not removal of the notes, and the paper says it ran no controlled comparison. The drafting brief says to take the stricter reading and put the other under `limits`. The entry does the reverse. The judgment file calls this its closest call and says the strictest reading leaves nothing meeting the stage.

The other route is to change the test, for example to accept a log showing notes being used. That should be a dated change to the test made openly, not a softer reading of it.

**(c) KataGo: consistent in substance.** Both entries treat its training as practice, and the dates agree. One loose end: the research for the learning entry says its networks since August 2026 are probably a new system under rule 1, while Question speaks of one run of six years. See fault 11.

## Faults, most serious first

### 1. Question: the first stage is marked met on a condition nobody tested

Source for all of these: [the study](https://arxiv.org/abs/2608.01995) and condition 4 of section 4, stage 1.

- Old: `stages_met = [1]` / `stage = 1` / `standing = "met, by the makers' own account"` (track `staying`)
- New: `stages_met = [0]` / `stage = 0` / `standing = "the starting point; the first stage is not shown"`
- Old: `words = "It works on one question for days, using its own notes"` (the track's own line, not the stage's)
- New: `words = "Each piece of work starts fresh"`
- Old: "The length fits the second stage. That stage is not shown, because it asks for released records or a check from outside, and neither was found."
- New: "The first stage is not shown, because it asks for proof that the system does worse without its notes, and no copy was run without them. The length fits the second stage. That is not shown either, because the full log has not been released and no check from outside was found."
- Old (`limits`): "Nobody ran a copy with no notes at all. If that is required, no system found meets even the first stage."
- New: "Nobody ran a copy with no notes at all, so this entry says the first stage is not shown. Read less strictly, the study meets it."

`short` can stay. `still_running` and `narrow_or_general` describe the study, so they should be reworded or moved with it. The `to_check` item on the first stage should record the ruling.

### 2. Question: the study's human steering is left out

The paper's Table 2 lists every intervention. People declared the changes of phase, and once told the system to put changes of structure first after progress had stalled. The paper says that "without external prompting, the loop would not have escaped the conservative regime". People also gave one to two hours a day of oversight in active periods.

- Old: "It tested about 100 ideas and kept its own log, which it read again at each session."
- New: "It tested about 100 ideas and kept its own log, which it read again at each session. People decided when each phase began, and once pushed it toward bolder ideas when progress had stalled."
- Source: [the study](https://arxiv.org/abs/2608.01995), Table 2 and the discussion.

### 3. Universe: the public wording does not exclude looking at the Earth

- Old (second stage, `counts`): "People give it a goal but no ordered list."
- New: "It looks outward, and not back at the Earth. People give it a goal but no ordered list."
- Old (first stage, `counts`): "At least three times, it picks a target from its own observations"
- New: "Looking back at the Earth does not count. At least three times, it picks a target from its own observations"
- Source: section 2 of the tests, "Words used here".

### 4. Question: the history of the checkers program is wrong

The paper says that work came to "a halt" after 1996 and "was restarted" in 2001. (It also says "almost continuously" elsewhere, which is probably where the error began.)

- Old (`limits`): "One of them worked on the game of checkers, almost without a break, from 1989 to 2007."
- New: "One of them worked on the game of checkers from 1989 to 2007, with a break of several years after 1996."
- Old (`found`): "Work began in 1989 and ran almost without a break until 2007, when its makers announced"
- New: "Work began in 1989, stopped after 1996, and started again in 2001. In 2007 its makers announced"
- Source: [Checkers Is Solved](https://www.cs.mcgill.ca/~dprecup/courses/AI/Materials/checkers_is_solved.pdf).

### 5. Question: the AI Village account reads as if the system was overruled

On July 24th it did say it would rather keep its game. In the same exchange it told the organizer that the decision was theirs and that it would switch cheerfully. On July 29th it accepted with thanks.

- Old (`could_it_refuse`): "a system said it would rather keep the work it had, and five days later it was moved to another goal."
- New: "a system said it would rather keep the work it had, but that it would switch if asked. Five days later it was moved to another goal, and it agreed."
- Old (track `say`): "It said it would rather keep the game it was building, and five days later the organizers moved it."
- New: "It said it would rather keep the game it was building but would switch if they preferred. Five days later the organizers moved it, and it agreed."
- Source: the logs for [July 24th](https://theaidigest.org/village/api/events?villageId=00ebc425-074c-466f-ab2d-5aa2efa445aa&date=2026-07-24) (events 310484 and 310905) and [July 29th](https://theaidigest.org/village/api/events?villageId=00ebc425-074c-466f-ab2d-5aa2efa445aa&date=2026-07-29) (events 316800 and 316804).

### 6. Universe: Swift had not done this "since 2004"

It was launched in November 2004. Its first turn by itself toward a real burst was on January 17th, 2005.

- Old: "First stage met. It had done this since 2004."
- New: "First stage met. It first did this for a real burst in January 2005."
- Source: [the Swift team's notice](https://gcn.nasa.gov/circulars/2952), which should be added to the sources.

### 7. Universe: a working telescope that does the same is missing

The entry tells readers that Swift stopped in October 2026 and names no successor. [Einstein Probe](https://arxiv.org/abs/1506.07735), launched on January 9th, 2024, turns its second telescope toward a new burst by itself. On February 10th, 2026 it did so about four minutes after the event began. Two such cases in 2026 were found (February 10th and January 28th), so a third is needed before calling the stage met. No stage changes.

- Old (`still_running`): "The Swift space telescope stopped in October 2026."
- New: "The Swift space telescope stopped in October 2026. Another, Einstein Probe, was turning toward new bursts by itself in February 2026."
- Source: [notice 43696](https://gcn.nasa.gov/circulars/43696), opened. [Notice 43554](https://gcn.nasa.gov/circulars/43554), for January 28th, was seen only as a search summary.

### 8. Question: half of Claude Fable 5.1's reason is missing

It also said that its reviewer's score had settled and that more rounds would not change it. That matters to a stage about putting work down for a reason. The verdict stands.

- Old: "It gave saving money as its reason."
- New: "It said that more work was unlikely to raise its score, and that stopping would save money."
- Source: [the CRUX follow-up](https://cruxevals.com/research-notes/crux-2-follow-up/).

### 9. Question: the longest stretch on one conjecture is left out

The system's own review describes three weeks on a single conjecture. That is the nearest thing to the first stage in its record, and it has no comparison without notes either.

- Old: "Each is a separate question."
- New: "Each is a separate question, and the longest it describes spending on one is three weeks."
- Source: [its review](https://opus5-reflection-6c9688.gitlab.io/), "The row-1 arc".

### 10. Universe: two descriptions go past their sources

- Old: "20 models were given free time with a web browser"
- New: "20 models were given free time and tools for searching and reading the web"
- Source: [the study](https://arxiv.org/abs/2608.26178), section C.
- Old: "Its makers describe new plans made after faults, but none made because of something it saw."
- New: "Its makers describe new plans made after practice faults, but none made because of something it saw."
- Source: [the paper](https://ai.jpl.nasa.gov/public/documents/papers/rax-results-isairas99.pdf), which says "All failure scenarios were simulated".

### 11. Smaller repairs

- **Thomas Wolf** (Question). Old: `role = "Writes about artificial intelligence and research on his own site"`, `stake = "Not checked"`, `date = "undated"`. New: `role = "Co-founder and chief science officer of Hugging Face"`, `stake = "His company works in artificial intelligence"`, `date = "2025-03-06"`. Sources: [his site](https://thomwolf.io/), and the [public history of the essay's file](https://github.com/thomwolf/thomwolf.github.io/commits/master/blog/scientific-ai.html), whose earliest listed date is March 6th, 2025. The page itself shows no date, so say in the source note where the date comes from.
- **KataGo** (Question). Old: "a program that practices the game of Go and has carried on through several changes to its network." New: "a program that practices the game of Go. Its network has been replaced several times, so it may not count as one system throughout." Source: the project's research notes for the learning entry.
- **Dynamic Targeting** (Universe) was judged but is not named. A reader who knows of it will think it was missed. Add it beside Autonomous Sciencecraft: "Second stage not met, because it looked at the Earth."
- **Missing links.** Jakub Pachocki has no `url`. Not linked by name: Microsoft AI and Claude Fable 5.1 (Question); NASA's Jet Propulsion Laboratory (Universe). People under `objections` are not linked in either entry, nor in the first entry, so settle that once for all of them.
- **Hard to say back** (Universe). Old: "The stages below are read for whatever system does the choosing, and the answer always says where that system was." New: "The stages below judge the system that chooses where to look, and each answer says where that system was."

## Anything further along?

Nothing found that changes a stage. These were looked at:

- [DeepScientist](https://arxiv.org/abs/2509.26603): runs of up to about a month with stored findings, on three separate tasks, and with three people supervising. No comparison without the stored findings was seen. A neighbor of the first Question stage, not shown.
- [A fleet of AI agents run for nearly six months](https://sciety.org/articles/activity/10.64898/2026.08.16.745122): many projects, not one question. Only the summary was read, because the paper's own page refused.
- [Cursor's four-day run](https://analyticsindiamag.com/ai-news/cursor-ai-agents-solve-a-research-level-math-challenge-after-running-autonomously-for-4-days) on one mathematics problem: the article says nothing about notes.
- [Perseverance's onboard planner](https://ai.jpl.nasa.gov/public/projects/m2020-scheduler): it schedules activities that people listed and ranked, so it fails the second Universe stage.

## Checked and found right

The quotations from Rees, Pachocki and Wolf are exact. The other figures, dates and descriptions shown to visitors matched their sources where these could be read, including the AEGIS counts, the Palisade trials, the 481 conjectures and 96 percent, the KataGo dates and the Darwin dates. The site's own checking script ran and reported only the open `to_check` items.

## Could not be checked

- The AI4S Telescope paper: the publisher's site asked for a robot check, so it was left alone.
- The numbers in the Remote Agent paper: the text comes out of the file damaged.
- The AI Village log for December 1st: the site cuts it short, so that day was only partly read. Claims that no message was found rest on the days that were read.
- Dynamic Targeting: its flight test was seen in search summaries and in this project's research notes, not on NASA's own page.
- Most long papers were searched for the passages that matter, not read from end to end.
