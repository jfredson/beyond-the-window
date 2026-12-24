# Where what a system knows comes from: people, or its own contact with the world

Research for the third track of the entry "A mind that learns from its own life". Read on 2026-12-23. The stages are in
`docs/proposals/2026-12-23-the-horizon-own-contact-stages.md`. The files of blind tests were not opened, so the stage readings
below are the researcher's suggestions and not results.

**How to read the source lines.** Each gives the publisher, the date, how much was read, and whether it is the makers' own
account. "Part" means the opening summary and the passages that bear on the claim. A paper on arXiv is a preprint: arXiv does not
review it the way a journal does.

**About quotations.** This file has one exact quotation, in section E. The other three people there are paraphrased, with the
place to find their words, because the session's copyright limits did not allow a quotation from each. Anyone who wants the exact
words should copy them from the linked page.

## Summary by stage

| Stage | Furthest case found | Reading |
|---|---|---|
| 1. Trial and error in a made-up world | MuZero, Dreamer | Met. |
| 2. Own contact with the real world, on tasks people set | MT-Opt (the longest run), DayDreamer (from scratch), NeuRobot (proposes its own practice tasks) | Met many times, by the makers' own accounts. |
| 3. Learned something true that people had not given it, and it was checked | The Polish reaction-finding robot (2026), Adam (2009), BacterAI (2023) | Close, and it turns on two words. "Learned": the Polish robot's decision programs were trained in simulation, and no passage read says they changed in the laboratory. "Checked": every check found was by the makers' own team. |
| 4. Most of what it can do comes from its own contact, over a long time | None found for a broad system. MT-Opt and QT-Opt if one narrow skill counts | Turns on whether a robot that only picks up and places objects can meet it. |

**Three choices the tests need to make**

1. Does a narrow system count for stage 4? If it does, MT-Opt has a real claim to it.
2. Must the system itself be changed by the finding in stage 3, or is it enough that its experiments produced the finding?
3. Must the check in stage 3 come from outside the makers' team?

## A. Learning with little or no human data, in made-up worlds

Everything in this section happened in a game, a simulation or a computer, not in the physical world.

**AlphaZero.** It started from random play and was given only the rules of the game. It reached a level above the best humans in
chess, shogi and Go within 24 hours. It trained on 44 million games of chess, 24 million of shogi and 21 million of Go, all
against itself.
- What came from people: the rules, the choice of games and the design of the learner.
- Source: [the AlphaZero paper](https://arxiv.org/abs/1712.01815), arXiv, 2017-12-05. Read in part. Makers' own account.

**MuZero.** It learned Go, chess, shogi and 57 Atari video games without being given the rules. It built its own working model of
each game.
- Source: [the MuZero paper](https://arxiv.org/abs/1911.08265), arXiv, 2019-11-19, revised 2020-02-21. Read in part. Makers' own
  account.

**Dreamer.** Its makers say it was the first program to collect diamonds in the video game Minecraft from scratch, with no human
examples and no planned sequence of lessons.
- What came from people: the reward for reaching the goal.
- Source: [the Dreamer paper](https://arxiv.org/abs/2301.04104), arXiv, 2023-01-10, revised 2024-04-17. Read in part. Makers' own
  account.

**Absolute Zero.** A language model set itself coding and reasoning problems, and a computer checked the answers. The paper calls
this "zero data".
- The caution: "zero" covers only this later training. The method is applied to language models that already exist, so it does not
  remove what they had learned before.
- Source: [the Absolute Zero paper](https://arxiv.org/abs/2505.03335), arXiv, 2025-05-06, revised 2025-10-16. Read in part.
  Makers' own account.

**A simulated robot that learns words and actions through curiosity.** It learned to follow short commands such as "push red cube".
It is often described as infant-like. The robot existed only in a physics simulator, so it belongs here and not in section B.
- Source: [the paper on curiosity, action and language](https://arxiv.org/abs/2510.05013), arXiv, seventh version, 2026-06-18.
  Read in part. Makers' own account. The journal page at Science Advances would not open.

## B. Learning by acting in the real physical world

### From scratch, or nearly

**Fourteen robot arms learning to grasp (2016).** Between 6 and 14 arms made more than 800,000 attempts over two months. Nobody
labelled the results by hand. People put objects back in the bins and switched the system on. About half of the attempts were
random movements, and the rest used what had been learned so far.
- Source: [the hand-eye coordination paper](https://arxiv.org/abs/1603.02199), arXiv, 2016-03-07, revised 2016-08-28. Read in
  part. Makers' own account.

**An earlier grasping robot (2015).** One Baxter robot design, 50,000 attempts, 700 hours.
- Source: [the paper on 50,000 tries](https://arxiv.org/abs/1509.06825), arXiv, 2015-09-23. Read in part. Makers' own account.

**QT-Opt (2018).** Seven robots made more than 580,000 grasp attempts, about 800 robot hours in all, over four months. The final
system picked up unfamiliar objects 96 percent of the time.
- What came from people: the task, the signal for success, and a simple hand-written program that made the first attempts. That
  program succeeded 15 to 30 percent of the time. The learned program took over once it reached 50 percent.
- Source: [the QT-Opt paper](https://arxiv.org/abs/1806.10293), arXiv, 2018-06-27, revised 2018-11-28. Read in part. Makers' own
  account.

**MT-Opt (2021). The longest record found.** Nearly 800,000 attempts were collected over 16 months in three laboratory locations.
The paper reports a fleet of seven robots. One learned program was tested on 12 tasks of lifting and placing.
- What came from people: the tasks, two crude hand-written programs to get started, and the judgment of success. People showed
  examples of success and failure and labelled about 5,000 pictures for each task. The paper says those examples were not
  demonstrations of how to do the task.
- What came from the robots: the attempts themselves. Easier skills were used to gather attempts at harder ones.
- When two new tasks were added, less than one day of practice brought them to 70 and 44 percent success. Trained without the
  older experience, the same tasks reached 33 and 5 percent.
- Source: [the MT-Opt paper](https://arxiv.org/abs/2104.08212), arXiv, 2021-04-16, revised 2021-04-27. Read in part. Makers' own
  account.

**DayDreamer (2022).** Four different robots learned in the real world with no simulator and no demonstrations. A four-legged robot
learned to roll off its back, stand and walk in one hour. When people pushed it, it adapted within 10 minutes.
- What came from people: the goals and the rewards.
- Source: [the DayDreamer paper](https://arxiv.org/abs/2206.14176), arXiv, 2022-06-28. Read in part. Makers' own account.

**A video as the only lesson (2026).** A system called MPAIL2 learned to pick up and place an object in under 40 minutes, reaching
82 percent success. It had no rewards, no simulator and no earlier training. The makers ran more than 96 separate runs from scratch.
- What came from people: 10 to 15 demonstrations of the real tasks, used for what they looked like and not for the movements. A
  person also reset the objects by hand after each attempt.
- Source: [the MPAIL2 paper](https://arxiv.org/abs/2602.24121), arXiv, 2026-02-27, third version 2026-10-18. Read in part.
  Makers' own account.

**A robot hand that learned from another program (2026).** A hand with 16 joints learned to keep turning an object. It started from
12 minutes of attempts by a planning program and reached 100 percent success after about 7 more minutes of its own practice. No
human demonstrations or corrections were used.
- Source: [the paper on planning as a scaffold](https://arxiv.org/abs/2609.14878), arXiv, second version, 2026-09-16. Read in part.
  Makers' own account.

### Legged robots

**Walking in 20 minutes, outdoors.** A four-legged robot learned to walk from scratch with no simulator, on flat ground, mulch,
grass and a hiking trail.
- Source: [A Walk in the Park](https://arxiv.org/abs/2208.07860), arXiv, 2022-08-16. Read in part. Makers' own account.

**Walking in about two hours.** An earlier robot learned from about 400 attempts. People had to reset it when it fell or ran out of
room.
- Source: [Learning to Walk](https://arxiv.org/abs/1812.11103), arXiv, 2018-12-26, revised 2019-06-19. Read in part. Makers' own
  account.

**Trained in simulation, then improved on a lawn.** A four-legged robot went on improving outdoors and stood itself up after
falls. The skills themselves were first learned in simulation.
- Source: [Legged Robots that Keep on Learning](https://arxiv.org/abs/2110.05457), arXiv, 2021-10-11. Read in part. Makers' own
  account.

**The Open Ant (2026).** A small legged robot learned to walk from scratch in about an hour. An overhead camera worked out its
reward.
- Source: [the Open Ant paper](https://rlj.cs.umass.edu/2026/papers/Paper126.pdf), Reinforcement Learning Journal, 2026. Read in
  part. Makers' own account.

### Starting from what people showed it

**Physical Intelligence's robot model that learns from experience (2025).** It was first trained on tens of thousands of hours of
human demonstrations. It then improved with practice on particular jobs. For box assembly, one passage gives each round as 600
attempts on its own and 360 with a person stepping in. An appendix calls the 600 "demonstrations", so the paper is not consistent.
It ran an espresso-making task for 13 hours.
- Most of what it learned from came from people.
- Source: [the paper on the model](https://arxiv.org/abs/2511.14759), arXiv, 2025-11-18, revised 2025-11-19. Read in part. Makers'
  own account.

**Learning While Deploying (2026).** Sixteen two-armed robots practiced eight tasks. The system started from data people had
collected. Each method compared had four hours by the clock, about 60 robot hours across the fleet. The shared data includes
moments when people stepped in. Average success reached 95 percent.
- Source: [the paper](https://arxiv.org/abs/2605.00416), arXiv, 2026-05-01, fourth version 2026-09-16. Read in part. Makers' own
  account. The entry already cites it. Its note says the paper gives no number of trials. The hours given here may be worth adding.

**HIL-SERL (2024).** Robot arms reached near-perfect success after 1 to 2.5 hours of practice on most tasks. They started from 20
to 30 human demonstrations, and people corrected them as they went.
- Source: [the HIL-SERL paper](https://arxiv.org/abs/2410.21845), arXiv, 2024-10-29, revised 2025-03-20. Read in part. Makers' own
  account.

**RL-100 (2025).** It started from human demonstrations and improved by practice. A juicing robot then served customers in a
shopping mall for about seven hours without failing.
- Source: [the RL-100 paper](https://arxiv.org/abs/2510.14830), arXiv, 2025-10-16, revised 2026-03-10. Read in part. Makers' own
  account.

### Choosing its own practice

**NeuRobot (December 2026).** The furthest found on who sets the task. The robot looks at the scene, proposes a task, tries it,
judges the result and learns from the attempts it judged successful. Average success on eight real tasks rose from 55 to 74
percent.
- What came from people: the starting robot model, prepared on the setup beforehand, and the general model that proposes tasks and
  judges them. People judged the final test.
- Source: [the NeuRobot paper](https://arxiv.org/abs/2612.10197), arXiv, 2026-12-07. Read in part. Makers' own account.

**PlayWorld (2026).** Robots played with objects without supervision, for up to eight hours at a time and overnight, 30 hours in
all. A model trained on that play predicted what happens when things touch better than one trained on human demonstrations.
- What came from people: a robot program already trained on human data, and a general model that suggested what to try.
- Source: [the PlayWorld paper](https://arxiv.org/abs/2603.09030), arXiv, 2026-03-09, revised 2026-04-06. Read in part. Makers'
  own account.

**SOAR (2024).** Five robots collected 30,500 attempts with no person in the loop, on tasks a general model proposed and judged.
Performance doubled compared with the starting program, which was trained on earlier data.
- Source: [the SOAR paper](https://arxiv.org/abs/2407.20635), arXiv, 2024-07-30, revised 2024-10-15. Read in part. Makers' own
  account.

**AutoRT (2024).** More than 20 robots in four office buildings collected 77,000 attempts over seven months, with a language model
proposing goals. The attempts mixed human remote control with the robots' own programs.
- Source: [the AutoRT paper](https://arxiv.org/abs/2401.12963), arXiv, 2024-01-23, revised 2024-07-02. Read in part. Makers' own
  account.

**RAX (October 2026).** A language model controls real robots, tries things, and keeps notes and code from what happened. It learned
real tasks without human demonstrations of the movements. The language model itself never changes, so this is note-keeping and not
retraining.
- Source: [Scaling Online Exploration for Robot Agents](https://arxiv.org/abs/2610.22496), arXiv, 2026-10-15. Read in part.
  Makers' own account.

**A curious robot on a baby's play mat (2005).** A real robot chose what to practice by how
fast it was learning. It moved from easy situations to harder ones without being told to.
- Source: [The Playground Experiment](http://www.pyoudeyer.com/SS305OudeyerP-Y.pdf), a 2005 symposium paper on the author's own
  site. Read in part. Makers' own account.

### Laboratories that run physical experiments

**A mobile robot chemist (2020).** One robot worked for eight days and ran 688 experiments. It found mixtures six times more active
than the ones it started from, at producing hydrogen from water with light.
- What came from people: the goal, the ingredients and the search method.
- Source: [A mobile robotic chemist](https://www.nature.com/articles/s41586-020-2442-2), Nature, 2020-07-08. Read the opening
  summary and captions. Makers' own account, in a reviewed journal.

**GPT-5 and Ginkgo's laboratory (2026).** The model designed experiments and a robotic laboratory ran them. The aim was a cheaper
way to make one protein, and the cost fell 40 percent below the best published figure.
- What came from people: the goal, access to earlier papers, handling of materials, and improvements to the procedure on the way.
- The two accounts differ on size. OpenAI's page says more than 36,000 reactions on 580 plates. The paper says 29,527 different
  mixtures on 480 plates.
- Sources: [OpenAI's page](https://openai.com/index/gpt-5-lowers-protein-synthesis-cost/), 2026-02-05, and
  [the paper](https://cdn.openai.com/pdf/5a12a3bc-96b7-4e07-9386-db6ee5bb2ed9/using-a-gpt-5-driven-autonomous-lab-to-optimize-the-cost-and-titer-of-cell-free-protein-synthesis.pdf),
  no date seen. Both read in part. Makers' own accounts.

**Lila Sciences' catalyst laboratory (2026).** Its makers report a search for catalysts without iridium or ruthenium. More than 90
percent of the laboratory work was automated, and people supervised, moved samples and reviewed early choices.
- Source: [the catalyst paper](https://arxiv.org/abs/2609.30133), arXiv, 2026-09-24, revised 2026-09-25. Read in part. Makers' own
  account.

### A project to watch

**The Robot Kindergarten in Beijing.** It opened on September 1, 2026. It is run by the sensor maker Tashan Technology and a team
led by Richard Sutton. The aim is for robots to learn from touch and trial and error, not from human demonstrations.
- The only result found: a small spider-like robot learned to move forward in about 40 minutes with no earlier knowledge. A
  researcher there called it a narrow case. Reporters also saw people steering the humanoid robots by remote control.
- Sources: [Global Times](https://www.globaltimes.cn/page/202609/1369570.shtml), 2026-09-01, and
  [China Economic Net](http://en.ce.cn/main/latest/202609/t20260902_3188198.shtml), 2026-09-02. Both read in part. News reports of
  what the makers said. [Sutton's own CV](http://incompleteideas.net/papers/suttonCV.pdf), 2026-09-13, confirms his role.

## C. Finding out something true that people had not given it

### The strongest cases

**The Polish reaction-finding robot (October 2026). The furthest found.** A robot at the Institute of Organic Chemistry of the
Polish Academy of Sciences explored 100 combinations of chemicals over one month. It ran 672 experiments and made 3,439 decisions.
Four reactions that its makers say had not been reported came out of it. Each produces mostly one of two mirror-image forms of a
molecule.
- The check: a chemist repeated the promising reactions by hand, isolated the products and confirmed their structures. The results
  mostly matched. For one reaction the robot measured 65 percent and the chemist 80 percent on the scale used for mirror-image
  purity.
- What came from people: ten chemicals of each of two kinds, chosen on chemical grounds; the catalysts; and the choice of 18 of the
  robot's 30 candidates for the next step, because those combinations looked new.
- The weak point: the programs that made the decisions were trained in a simulation and then moved to the laboratory. No passage
  read says they were changed by what happened there. The finding came from physical contact, but the system may not have learned
  it.
- The checkers were authors of the same paper. No outside repeat was found.
- Source: [the paper](https://www.nature.com/articles/s41467-026-78271-9_reference.pdf), Nature Communications, accepted
  2026-09-02. The copy read is marked "Article in Press". Publication on 2026-10-13 is from
  [a news report](https://news.bitcoin.com/technology/a-lab-robot-found-four-new-asymmetric-reactions-in-30-days-but-humans-set-the-rules-49201/).
  Read in part. Makers' own account, in a reviewed journal.

**Adam, the Robot Scientist (2009). The best documented check.** Adam formed 20 hypotheses about which yeast genes make 13 enzymes,
then designed and ran the experiments. Twelve hypotheses with no earlier evidence were supported.
- The check: the team tested one enzyme by hand and confirmed three genes. One was already listed in a database. They called a
  second correct and a third probable.
- The limits, all reported by the makers: six of the 20 turned out to be known already, because Adam's database was incomplete. One
  was probably wrong. The team raised, and answered, the objection that such knowledge was already implied by how people set up the
  problem.
- What came from people: a model of yeast chemistry, the gene databases and the form of the experiment.
- Sources: [The Automation of Science](http://engr.case.edu/ray_soumya/mlrg/robot_scientist_king_2009.pdf), Science, 2009-04-03, a
  copy on a university site; [the supporting material](https://www.aber.ac.uk/~dcswww/Research/bio/robotsci/data/SOMdoc_v15.pdf)
  and [the table of results](https://www.aber.ac.uk/~dcswww/Research/bio/robotsci/data/manual_literature_study/table1.pdf),
  Aberystwyth University, no date seen. Read in part. Makers' own accounts, the first in a reviewed journal. The date is from
  [the University of Cambridge](https://www.cam.ac.uk/research/news/robot-scientist-becomes-first-machine-to-discover-new-scientific-knowledge).

**BacterAI (2023). The clearest case of the system itself learning.** It began with no knowledge of the bacteria, chose experiments
for laboratory robots, and was retrained each day on the results. It learned which amino acids two mouth bacteria need, and turned
that into rules people can read.
- The check: each day its predictions were scored against 336 new experiments. That shows it could predict. It is not a separate
  check of the rules by others.
- Source: [the BacterAI paper](https://www.nature.com/articles/s41564-023-01376-0), Nature Microbiology, 2023-05-04. Read the
  opening summary and the captions only, because the full paper needs a subscription. Makers' own account, in a reviewed journal.

### A bold claim not yet checked by others

**The Qiushi Discovery Engine (April 2026).** A system built on language models was told only to look at optical computing for AI. It
ran for about 21 hours on a real optical bench at Zhejiang University, proposed a way for two light patterns to interact, and tested
it. Its makers say they know of no earlier case of an AI system finding and testing a new physical mechanism by itself.
- The limits: it is a preprint by the makers. No outside repeat was found. They describe the mechanism as derived from three known
  properties of the bench. The paper says one of four directions "is selected" without saying in the parts read who selected it.
- Source: [the paper](https://arxiv.org/abs/2604.27092), arXiv, 2026-04-29. Read in part. Makers' own account.

### The dispute that shows why checking matters

**The A-Lab in Berkeley (2023 to 2026).** Its makers said a robotic laboratory had made many new materials in 17 days.
- March 2024: chemists at Princeton and University College London went through all the products and concluded that no new materials
  had been discovered. They said about two thirds were probably known materials whose atoms are arranged with some disorder, which
  the predictions had missed. They also said the automatic reading of the X-ray data was not reliable.
- January 2026: the makers published a correction. It says "new" had meant new to the prediction system, and not necessarily new to
  science. They confirmed 36 of 40 reported successes by hand and removed four as uncertain. That second analysis was reviewed.
- What this means for stage 3: the laboratory made real compounds. The claim that they were new to people did not hold up.
- Sources: [the original paper](https://www.nature.com/articles/s41586-023-06734-w), Nature, 2023-11-29, and
  [the correction](https://www.nature.com/articles/s41586-025-09992-y), Nature, 2026-01-19, both makers' own accounts;
  [the critique](https://par.nsf.gov/servlets/purl/10532478), PRX Energy, 2024-03-07, not the makers' account. All read in part.

## D. Most abilities from its own real-world contact, over a long time

No broad system was found. The nearest cases are narrow.

- **MT-Opt** has the longest record, 16 months. Its control program was trained on robot attempts, not on human demonstrations. But
  its skills are lifting and placing, people judged success, and hand-written programs made the first attempts.
- **QT-Opt** is similar: four months, 800 robot hours, one skill.
- **The general robot models of 2025 and 2026** go the other way. The ones read start from large amounts of human data and add
  hours of practice.

**A review that looked for something close.** In December 2026 a group published an audit, dated October 13, 2026, of 24 systems,
most of them for robots. None had public evidence of continued improvement from its own operation that met the group's full test.
Practice sessions mostly lasted hours. The question is not the same as stage 4: it asks whether improvement lasts, not where the
abilities came from.
- Source: [Levels of Embodied Intelligence](https://arxiv.org/abs/2612.05701), arXiv, 2026-12-03, revised 2026-12-04. Read in part.
  Not the makers of the systems they audited, as far as the parts read show.

## E. For and against: does a mind need its own contact with the world?

**For: Richard Sutton.** Professor of computing science at the University of Alberta.
- Stake: co-founder of Oak Lab in 2026, and directs research for the Robot Kindergarten. Both pursue this future.
- Date: 2025-09-26.
- Exact words: "The scalable method is you learn from experience."
- In plain words: language models learn what a person did in a situation. They do not learn what happens when they act themselves.
- Source: [interview with Dwarkesh Patel](https://www.dwarkesh.com/p/richard-sutton), at 00:12:37. Read in part. His roles are from
  [his CV](http://incompleteideas.net/papers/suttonCV.pdf).

**For, with a difference: Yann LeCun.** Computer scientist and Turing Award winner.
- Stake: his new company, AMI Labs, builds the alternative he argues for.
- Date: 2026-01-22.
- In plain words: systems limited to text cannot truly reason or plan, because they have no model of the world and cannot predict
  what their actions will do. His answer is learning from video, sound and sensors. That is watching the world, which is not the
  same as acting in it, so he supports only part of this track.
- Source: [interview in MIT Technology Review](https://www.technologyreview.com/2026/01/22/1131661/yann-lecuns-new-venture-ami-labs/).
  Read in part. For his words, see his answer on whether language models are enough.

**Against: David Chalmers.** Philosopher at New York University.
- Stake: none found in what was read.
- Date: given as a talk on 2023-01-06, posted 2024-08-18.
- In plain words: there could in principle be sophisticated thinkers that never had any senses, though there are real limits on what
  they could think about. He says this is an overview and not a decisive argument, and that he is not claiming language models think.
- Source: [Does Thought Require Sensory Grounding?](https://arxiv.org/abs/2408.09605), arXiv copy of his address to the American
  Philosophical Association. Read in part. For his words, see the third page of the file.

**Against, on practical grounds: Andrej Karpathy.** AI researcher. The interview discusses Eureka, his education project.
- Stake: his current role was not checked.
- Date: 2025-10-17.
- In plain words: animals start with a great deal that evolution built in, and nobody knows how to repeat that. Imitating what
  people wrote does work, and it gives a different kind of mind. He would still like to make such systems somewhat more like
  animals.
- Source: [interview with Dwarkesh Patel](https://www.dwarkesh.com/p/andrej-karpathy). Read in part. For his words, see the answer
  shortly after 00:07:41.

## F. What "first-person" may hide

**The source that makes the distinction best.** Antonio Chella, a roboticist at the University of Palermo, points out that a
thermostat, a drone and a humanoid robot all have bodies in some sense, and that having a body is not by itself evidence of
consciousness. He keeps two questions apart: whether a system feels anything, and how people experience the system. He warns against
both mistakes, seeing feeling where there is none and ruling it out too early.
- Source: [Sentient AI in robots and agents](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1903644/full),
  Frontiers in Psychology, accepted version 2026-07-22, published 2026-08-19. Read in part. He works on robots, and reports no
  conflict of interest.

**A second source, which explains why the word misleads.** A 2023 report by a group of scientists and philosophers describes a
working sense of "perspective": what a system senses depends on what it does, and it keeps track of that. Some theories say
consciousness needs this. The report treats it as one possible sign among many, and says its work does not suggest that any system
of that time was a strong candidate for consciousness.
- Source: [Consciousness in Artificial Intelligence](https://arxiv.org/abs/2308.08708), arXiv, 2023-08-17, revised 2023-08-22. Read
  in part, mainly pages 40 to 43. Not a maker's account of a product.

**What the phrase may overclaim in this track**
- *A place to sense from is not a someone.* Every robot in section B has sensors and a position. That settles nothing about whether
  anyone is there.
- *One body.* Several of the systems above pool what 7, 14 or 16 robots met. There is no single point of view in the training.
- *Its own.* The tasks, the rewards and the judgment of success usually came from people, even when the attempts did not.

A safer wording for the page is "from its own contact with the world" or "through its own sensors and actions".

## Not verified

- **An outside repeat of any stage 3 finding.** None was found for the Polish robot, Adam, BacterAI, Qiushi or the GPT-5 work. This
  is an absence in a short search, not proof that none exists.
- **Whether the Polish robot's programs were updated in the laboratory.** The supplementary files were not read.
- **BacterAI's full paper,** including how its rules compare with earlier knowledge. The press release at the University of Michigan
  refused the request.
- **Who chose the direction Qiushi pursued.** Its supplementary notes were not read.
- **How NeuRobot's starting model was prepared,** and how many hours of real practice it had.
- **The critics' view of the A-Lab correction.** Search results described comments to a trade magazine, but the article itself was
  not found.
- **MT-Opt's starting point.** It was not confirmed whether any part of its network was trained on other data first, or how many
  robots were running through all 16 months.
- **Fleet practice inside companies.** No figure was found for how much of any company's robot training comes from the robots' own
  trials.
- **Karpathy's current role, and any stake Chalmers has.**
- **Pages that would not open:** the Science and Science Robotics pages, Science Advances, PubMed's page for Adam, a trade article
  on the Polish robot, a review of Qiushi on pith.science, and Karpathy's own blog post. None was sought by another route, except
  that open copies already found by search were used for Adam and RL-100.

## Searches run

All on 2026-12-23, in English. Search summaries were used only to find pages, not as evidence.

1. Robots learning from scratch in the real world, with no demonstrations or simulation, 2026
2. Laboratories where AI found a new physical effect that was then checked, 2026
3. The A-Lab dispute, its correction, and the critics' response (four searches)
4. Robots learning by curiosity or play over long periods, 2026
5. Physical Intelligence and robot fleets learning from experience
6. Whether sensors, a body or a point of view show consciousness (three searches)
7. AI discovery on a real optical bench, and any repeat or criticism of it (two searches)
8. The Robot Scientist Adam, and later confirmation of its yeast genes (two searches)
9. Lila Sciences, Periodic Labs, Ginkgo and GPT-5 laboratory results (two searches)
10. Robot models trained mostly on the robots' own experience (four searches, the last for October to December 2026)
11. Chalmers, LeCun, Sutton and Karpathy on learning from the world (four searches)
12. Legged robots learning outdoors over long periods
13. Infant-like robots learning over months, and robots that learn their own bodies (two searches)
14. BacterAI
15. Laboratory results repeated elsewhere, and robots finding new reactions (four searches)
16. Long-lived robots, Sutton's plans and the Robot Kindergarten (two searches)
17. Real-world practice for robot hands, late 2026
