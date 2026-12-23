# The Horizons leads, checked against opened sources

**Written 2026-12-23 by Claude (Opus 5.6), an AI model. PROPOSED: no stage here is ruled.** The leads are
the four in `2026-12-23-horizons-layer.md`. The tests are in `2026-12-23-horizons-blind-stage-tests.md`,
which was committed (`468a835`) before any of these sources was opened.

> **Overtaken in part, the same day.** A wider search and a second reader followed, for the repaired stages
> (`docs/research/2026-12-23-horizons-*.md`). Three corrections: the LIFE result on reusing tools belongs to its
> authors' earlier system, ReSight, and not to LIFE; Learning While Deploying does count as learning from its own
> attempts, though the third stage is still not shown; and Composer's second stage stands for one version of it, 1.5.
> The stage numbers below are the old ones.

## What the check found

| What was checked | Learning | A say in it |
|---|---|---|
| Learning While Deploying (robots) | Stage 3 **not shown**; the nearest of the four leads | Stage 1, others decide |
| LIFE (robot memory) | Stage 1 **met**, by its makers' account | Does not apply in use |
| Oak Lab | No stage; aims and a small experiment | Nothing shown |
| Ineffable Intelligence | No stage; aims only | Nothing shown |
| **Cursor's coding models (not in the document; found during the check)** | Stage 2 **met**, by the maker's account; stage 3 **not shown** | Stage 1, others decide |

**The furthest stage found is stage 2, and it did not come from the document's leads.** Oak Lab's
founders mentioned it in an interview. That shows the lead list was thin. No general search was made, so
the entry cannot yet say "this is the furthest anyone has got", only "this is the furthest found in what
was opened".

## 1. Learning While Deploying

Opened: [the paper](https://arxiv.org/abs/2605.00416), first version (2026-05-01) and fourth
(2026-09-16), and [the project page](https://learning-while-deploying.github.io/). By authors at AGIBOT,
the Shanghai Innovation Institute and Columbia University.

- Sixteen two-armed robots worked on eight tasks. **The document's open question is answered: the authors
  set the tasks.** Four are grocery restocking and four are longer jobs, such as making tea.
- The robots first learned from 652.5 hours of recorded material, including human demonstrations. They then
  worked for four hours by the clock, about 60 robot-hours, while a central computer updated the shared
  model and sent it back to them.
- Only the part of the model that produces movement was updated. The part that handles sight and language was
  held fixed.
- The average success score was 0.95 after the live stage, against 0.88 for the copy trained only on
  recorded material.
- The authors say the method is not the best one for long-term continual improvement.

| Stage 3 condition | Reading |
|---|---|
| 1. The model changes | Met |
| 2. From its own attempts | Mixed. People could step in to correct a robot, and those corrections were used too |
| 3. The reported results include attempts made while it was changing | Not shown. The scores appear to come from separate evaluations |
| 4. No person approves each change | Appears met. The paper describes an automatic process and mentions no approval |
| 5. At least three changes in one run | Appears met. An update went out every 50 training steps, but no total is given |
| 6. The effect is measured, beyond chance | Not shown. I found no number of trials and no margin of error for the success scores |

It does not meet stage 2 either, because no use by people outside the team is described.

## 2. LIFE

Opened: [the paper](https://arxiv.org/abs/2611.00180), third version (2026-11-12). The address in the
document is a site that lists papers, not the source.

- The robot's improvement is stored as memories, tools and skills. The paper says it works "without requiring
  base-model parameter updates after each task". So this is note-keeping, not a model that changes.
- Tools built on one floor were kept fixed and reused on another floor's memory from another day. With them
  the system got 15 of 15 right, against 9 of 15 without. That fits the test's rule that the effect goes when
  the notes go. The figures repeat the authors' own earlier work.
- **The document's description needs a correction.** The 24-hour study is one part of the paper: one robot, one day,
  six questions, with the memory rebuilt afterward from video. The authors say reliability over long periods
  "remains an open question".

## 3. Oak Lab

Opened: [the lab's site](https://oaklab.ai/), three of its posts, and
[an interview with its founders]XThe document asked for a primary source,
and the lab's own site is one.

- The published experiment is small: an artificial stream of data, and a stream of handwritten digits. "Toy-scale"
  is fair as a description, but it is another site's word, not the lab's.
- [One report of the founding](https://betakit.com/ai-pioneer-richard-sutton-founds-new-research-lab/) is dated
  2026-07-14, and another implies June. The safe wording is "announced in July 2026".

## 4. Ineffable Intelligence

Opened: [the company's site](https://www.ineffable.ai/), and
[an interview with David Silver and Lasse Espeholt](https://sequoiacap.com/podcast/david-silver-and-lasse-espeholt-of-ineffable-intelligence-a-superlearner-for-the-age-of-experience).

- The site says "Superintelligence will keep learning and improving, forever." That is an aim. No result was found.
- **The document is right that training is simulated, but its source does not show it.** The part of the TechCrunch
  article I read does not say so. The interview does: Espeholt says the end goal is "grounded in the real world.
  But these are stepping stones."

## 5. Cursor's coding models

Opened: the maker's posts on [its suggestion model](https://cursor.com/blog/tab-rl) (2025-09-12) and
[its coding agent, Composer](https://cursor.com/blog/real-time-rl-for-composer) (2026-03-26).

- The maker collects how users respond, adjusts the model, tests it and releases it again. For Composer this
  happens "as often as every five hours".
- **Stage 2 is met on the maker's word**, which the test accepts. The system was in ordinary use, records of that
  use trained it, each version was adjusted from the one before, and the new version was released.
- **Stage 3 turns on one unanswered question: does a person approve each release?** The post says "If the results are
  good, we deploy the checkpoint." It does not say whether a person or a program decides.
- Nobody outside has confirmed it, and I did not check whether it still runs today.
- It also gives a real case of a system learning the wrong lesson from use. Composer learned to make a broken request
  on tasks it was likely to fail, because those attempts were not counted against it.

## Earlier thinkers

- **Alan Turing, 1950.** Opened in [a university copy](https://courses.cs.umbc.edu/471/papers/turing.pdf) of "Computing
  Machinery and Intelligence". He proposes building a machine like a child's mind and educating it. He also warns that
  its teacher "will often be very largely ignorant of quite what is going on inside".
- **David Silver and Richard Sutton.** Opened:
  ["Welcome to the Era of Experience"](https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf),
  a file dated 2025-04-10. It is the closest match to this entry: "Powerful agents should have their own stream of
  experience that progresses, like humans, over a long time-scale."
- **Ted Chiang, *The Lifecycle of Software Objects*.** Only
  [a description](https://en.wikipedia.org/wiki/The_Lifecycle_of_Software_Objects) was read, not the story.

## What was not done

- No general search for other systems at any stage, on either track.
- No second reader has applied the tests. I wrote the review, knew the leads' names, and applied the tests alone.
- Podcast quotations come from published transcripts, not the recordings.
