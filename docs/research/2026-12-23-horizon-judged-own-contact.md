# Judged: where what a system knows and can do comes from

Date: 2026-12-23. The track belongs to the entry "A mind that learns from its own life". The tests are section 7 of
`docs/proposals/2026-12-23-the-horizon-four-futures-blind-tests.md`, with the common words and rules of section 1. The stage wording
is the repaired wording in `docs/proposals/2026-12-23-the-horizon-stages-repaired.md`. The research judged here is
`docs/research/2026-12-23-horizon-own-contact.md`. The judge did none of that research and wrote none of the tests. Where a test can
be read two ways, the stricter reading is taken and the other goes under `limits` in the entry.

**Sources reopened for this judgment:** the papers on the Polish chemistry robot, BacterAI, Adam, MT-Opt, DayDreamer, A Walk in the
Park, Dreamer and Learning While Deploying, and the public code stores for the Polish robot and BacterAI.

## Stage 1, trial and error in a made-up world: met

Deciding case: **Dreamer**. Its makers report that it is the first program to collect diamonds in the video game Minecraft from
scratch, with no human data and no planned sequence of lessons. Condition 1, it acted and its actions changed what it met next:
met. Condition 2, what it learned stayed: met, since the trained numbers are what plays. Condition 3, the source check: the reward
is for reaching the goal, which is worked out from what happened in the game, so the knowledge of how to get there is the system's
own. Condition 4, the share is at least "some": met, because a copy with only what people supplied has nothing to play with. Stage 1
asks for the makers' own account with method and numbers, which this is.

## Stage 2, its own contact with the real world: met

Deciding case: **DayDreamer**. A four-legged robot learned to roll off its back, stand and walk in one hour, in the real world, with
no simulator and no demonstrations; when people pushed it, it changed what it did within ten minutes. **A Walk in the Park** is the
same answer by a different route, with a robot learning to walk in 20 minutes on five surfaces, three of them outdoors. Conditions 1
and 2, sensing and acting on physical things through equipment the system controlled, with its actions changing what it sensed next:
met. Condition 3, what it learned stayed: met. Condition 4, the source check: the score is worked out from measured forward speed, so
it is the kind of score an instrument could record, and the knowledge of how to walk is the system's own. People reset the robot and
set the goal, which the test allows. Condition 5, the share: a system with only what people supplied cannot walk at all.

Stage 2 is settled by "confirmed", which needs an outside check or released records. Both projects released their software and the
means to repeat the runs, so the stage is met at that level. It is *demonstrated*, not *in regular use*.

## Stage 3, something true that nobody told it, checked: not met by anything found

**BacterAI** is the closest. The system itself did learn from the contact: its makers report that each day the network was retrained
on all the earlier results and used to choose the next day's experiments, and its data and code are public. It began with no
knowledge of the two mouth bacteria. What it fails is the check. The daily score was against 336 fresh experiments run by the same
team, which shows it could predict; the test asks for people who did not run the system to test the finding in the world, and no such
test was found.

**The Polish chemistry robot's four reactions** fail a condition before that one. The paper says the decision programs were trained
on a simulated copy of the setup and then moved to the laboratory, and that the programs for the two steps are joined only at that
point. The passage about the second program's result updating the first describes how the steps hand work to each other, not a
change in the trained numbers. So the finding came from physical contact, and the system was not shown to have learned from it. The
check is also inside the team: a chemist who is an author of the same paper repeated the promising reactions by hand. The code and
the laboratory records are public, which is why the entry calls this the furthest case on contact and not on learning.

**Adam** fails on where the idea came from. Adam worked out which genes to suspect from human databases of genes and proteins, so a
copy with only what people supplied is not shown to do no better than chance. Six of the 20 hypotheses turned out to be already
known, because the database was incomplete. The direct check, by enzyme tests, was again the same team's own.

## Stage 4, most of what it can do, over a year or more: not met

**MT-Opt** has the longest real-world record found, nearly 800,000 attempts over 16 months in three laboratory locations, and its
control program was trained on robot attempts rather than on demonstrations. It still fails. Stage 4 requires everything stage 3
requires, and no system meets stage 3. Beyond that, the 12 tasks are variations on lifting and placing rather than three different
kinds of task, the task list was drawn up by the makers and not by outsiders, people judged success and labeled about 5,000 pictures
for each task, and the two scores the test asks for, from a copy with only what people supplied and a copy with only the contact,
were not published. Nothing else found comes nearer.

## Confirmed at the source, and now in the entry

The Learning While Deploying paper gives each method a four-hour run by the clock, about 60 robot hours pooled across the eight
tasks, starting from a program already trained on 336.6 hours of demonstrations. Those figures are added to that case.

## Not settled

Whether a repeat by people outside the team exists for BacterAI, the Polish robot or Adam. Whether the Polish robot's supplementary
files record any change to its trained numbers in the laboratory. Whether anyone has built the two comparison copies stage 4 asks for.
