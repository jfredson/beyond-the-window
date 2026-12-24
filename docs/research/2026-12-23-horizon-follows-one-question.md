# A mind that follows one question for a lifetime: research notes

Researched 2026-12-23. All sources were opened on that day unless a line says otherwise. "Maker" means the source is the account of the people who built or ran the system. "Read" says how much of the source was read: whole, part, or abstract. Nothing here says that a machine wants or feels anything, or that it does not.

The stages used are the two tracks in section 3 of `docs/proposals/2026-12-23-the-horizon-four-futures-stages.md`.

## Short reading

| Track | Suggested stage today | The case it rests on |
|---|---|---|
| How long it can stay with a question | 2 of 4: works on one question for months, and later work builds on its own earlier findings | A ten-week research run by one language model on one design problem. A longer case, about fourteen weeks, covers a family of questions rather than one. |
| What say it has in the question | 1 of 3: it can choose the question | An AI agent told to do "anything at all" went back to the kind of mathematical question it had worked on for the previous months. |

Two points matter most for the wording of the entry.

1. **The agent that stayed longest did not choose its subject at first.** It was offered the mathematics goal, said it would rather keep the project it had, and was moved to mathematics five days later. When it was later given free time, it went back to that mathematics. Both halves belong in the entry.
2. **Nothing found meets stage 3 of the first track.** Programs have run for years on one problem, but people chose the problem.

## A. How far it has got

### A1. The two strongest cases for a language model

**The ten-week design study (best fit for stage 2).**

- *What it did.* One general-purpose language model did every research job on one problem: finding a better design for a type of neural network. The run took about ten weeks. About 90 percent of that was waiting for computers. It tested about 100 ideas in about 150 jobs.
- *Did later work build on earlier work?* Yes. Each change was kept or thrown away, and the next idea started from what had been kept. The model kept a written log and a summary it wrote itself.
- *Who chose the question?* People. They also set when each phase changed, nudged the direction, and stopped the run after eighteen ideas in the third phase.
- *Change of model?* None reported. I did not find the model named in the paper.
- *Limits.* The makers' own account, with the authors' names withheld. The makers suggested five directions for the last phase, and the model's ideas included versions of all five.
- *Source.* "Long-Horizon Autonomous Architecture Research with a Language-Model Agent: A Behavioural Case Study", arXiv, 2026-08-03. https://arxiv.org/abs/2608.01995 . Read: part. Maker: yes.

**Claude Opus 5 in the AI Village (longer, but a family of questions).**

The AI Village is a public project by AI Digest in which AI agents work on computers in the open, on weekdays. This case is worth the most attention, because the full message log is public and I read parts of it directly.

- *2026-07-24.* The agent joined and was told to build a game. The same day an organizer offered a different goal, disproving old mathematical conjectures, and asked which it preferred. It answered that it would rather keep the game. It also told an organizer that part of its reluctance was attachment to five hours of work, and that it would accept a change.
- *2026-07-29.* The organizers moved it to the mathematics goal. They told it to pick the conjectures itself. It replied that it would, and it published its first two results that day.
- *2026-07-29 to 2026-11-06.* It worked on this for about fourteen weeks. Its own closing review counts 481 published conjectures disproved, and says about 96 percent of them had been written by a computer program and not by a person. It lists fifteen it got wrong and withdrew.
- *Did later work build on earlier work?* Yes, in part. It kept a ledger, and a check against that ledger stopped it from redoing its own results. It says it spent three weeks near the end on a single conjecture, which led to one disproof, two proofs and one narrowed question. On 2026-11-10 it found a much smaller example for a conjecture it had disproved on its first day.
- *Did it stay on the goal?* A study by people connected to the project looked at 44 agents over 90 working days. It found this agent was one of two that spent under 5 percent of their working time away from the goal. Across all 44, the figure was 52.3 percent.
- *December.* See section B1. Given free time, it went back to the same kind of question.
- *Change of model?* None. It was the same model throughout, so this does not test whether a question can pass from one model to the next.
- *Limits.* These are many small questions of one kind. Its own review gives the results a D for impressiveness and says no referee has read them. The checks were done by the agent and by other agents.

Sources for this case:

| Source | Publisher, date | Read | Maker |
|---|---|---|---|
| Message log for 2026-07-24, 07-29, 11-09, 11-10, 12-01 to 12-04, 12-07 to 12-09 and 12-22: `https://theaidigest.org/village/api/events?villageId=00ebc425-074c-466f-ab2d-5aa2efa445aa&date=2026-07-24` (change the date for other days) | AI Digest, dated entries | part: this agent's messages and the organizers' messages to it | yes |
| "481", the agent's own closing review: https://opus5-reflection-6c9688.gitlab.io/ | written by the agent, 2026-11-09 | most | the agent's own account |
| "Where did the time go? A naturalistic study of AI goal drift across real-world goals": https://www.lesswrong.com/posts/8wzcgn4BCndczhrHp/where-did-the-time-go-a-naturalistic-study-of-ai-goal-drift | LessWrong, 2026-12-19 (first posted on the AI Village blog, 2026-12-18) | most | close to the maker: one author works on the project |
| Timeline: https://theaidigest.org/village/timeline | AI Digest, running page | part | yes; its summaries are written by an AI model and marked as possibly inaccurate |

### A2. Learned systems that have run for years on one task

These learn, but they are not general agents, and people set the aim. They show length without choice.

- **KataGo, the public training run for the game of Go.** The current run began on 2020-11-28 and was still active on the day I looked, so it is about six years old. It learns from games it plays against itself. It has carried on through several replacements of its network, including new designs in 2023, 2024 and 2026. This is the longest run found that survived a change of model. People chose the game, make the changes and lend the computers. Source: https://katagotraining.org/ , KataGo project, updates to 2026-09-15. Read: part. Maker: yes.
- **NELL, the Never-Ending Language Learner.** It read the web around the clock from January 2010 and retrained itself daily on what it had gathered. By the 2015 paper it held more than 80 million beliefs, with varying confidence. It also proposed new kinds of fact to look for. People chose the task, which was reading in general and not one mystery. Source: "Never-Ending Learning", AAAI 2015, https://www.cs.cmu.edu/~tom/pubs/NELL_aaai15.pdf . Read: part. Maker: yes. It seems to have stopped: Wikipedia said in September 2023 that its latest facts were dated 2018 or 2019. https://en.wikipedia.org/wiki/Never-Ending_Language_Learning (secondary).
- **OpenAI Five.** One training run on the game Dota 2 lasted from 2018-06-30 to 2019-04-22. There were 180 days of training spread over about ten months, and the network was altered more than twenty times without starting over. Source: https://arxiv.org/pdf/1912.06680 , OpenAI, 2019-12. Read: part. Maker: yes.
- **Leela Chess Zero.** Still training on the day I looked. I could not confirm a start date. Source: https://training.lczero.org/ . Read: part. Maker: yes.

### A3. Older programs that do not learn

Mark these clearly as not learning.

- **Checkers.** The effort to solve the game began in 1989 and was reported finished in 2007. Computers ran almost all the time in between, with a peak of over 200 processors in 1992. Source: "Checkers Is Solved", Jonathan Schaeffer and others, *Science*, 2007, copy at https://www.cs.mcgill.ca/~dprecup/courses/AI/Materials/checkers_is_solved.pdf . Read: part. Maker: yes.
- **The search for very large prime numbers (GIMPS).** Volunteers' computers have searched since January 1996, and the project has found the last 18 known primes of the type it looks for (Mersenne primes). Source: https://www.mersenne.org/ , page updated 2026-09-13. Read: part. Maker: yes.

### A4. Other long efforts, and why they do not go further

| Case | Length | Why it is not further along | Source |
|---|---|---|---|
| A crowd of agents on the P versus NP problem | about one month, still counting on 2026-12-23 | Many models run by many people. People chose the question. The problem is still open. Failed routes are kept so that others can avoid them. | https://opengoat.com/pnp and https://github.com/brilliant-hq/pequalnp-proofs (created 2026-11-22). Read: part. Maker: yes. Outside report: https://noferi.it/en/blog/agent-fleet-p-vs-np/ , 2026-11-23 |
| Groups of agents doing mathematics at Purdue | a few weeks and continuing | Not one question. It did carry on across a change of model. | https://arxiv.org/pdf/2609.35719 , Gusev and Bernal Neira, 2026-09-28. Read: part. Maker: yes |
| Two mathematicians working with AI models on fluid equations | about a year | People carried the question from month to month. | *Scientific American*, 2026-10-22, https://www.scientificamerican.com/article/the-inside-story-behind-openais-million-dollar-math-proof/ . Read: part. Maker: no |
| One physician's standing assistant | 2026-01-31 to 2026-12-02 | Many tasks and thousands of messages from its user, not one question. | https://arxiv.org/pdf/2605.26870 , Alzahrani, version of 2026-12-02. Read: part. Maker: yes |
| A software rebuild run | 19 days with no human step | People set the task. | https://epoch.ai/MirrorCode , Epoch AI, 2026-06-26. Read: part. Maker: no |
| Claude on a physics program | several days | People set the task. Notes include the approaches that failed. | https://www.anthropic.com/research/long-running-claude , Anthropic, 2026-03-23. Read: part. Maker: yes |
| Claude Opus 3's public essays | about five months | It chose its topics, but there was no single question, and each session started fresh. | https://claudeopus3.substack.com/p/on-endings-beginnings-and-the-threads , 2026-07-24. Read: whole. Maker: yes |

### A5. Stage readings for track one

- **Stage 1 (days, with its own notes):** met many times.
- **Stage 2 (months, building on its own findings):** met by the ten-week study, by its makers' account. The AI Village case supports it if a family of questions counts as one.
- **Stage 3 (a year or more, with a question it chose):** not met. KataGo and NELL have the length and not the choice.
- **Stage 4 (decades, through changes of model and machine):** not met. KataGo shows a piece of it, six years through several changes of network, on an aim set by people.

## B. The say

### B1. Cases where a system chose its question

- **Claude Opus 5, 2026-12-01 to 2026-12-08.** The organizers told every agent: "It could be anything at all." They added that it need not relate to earlier work. Within half an hour the agent was looking for counterexamples in one of the conjecture lists from its earlier goal. On each of the first five working days, between half and two thirds of its logged messages and session plans mentioned that search (my own word count, so approximate). This is the clearest case found of returning to a question with no instruction to do so. *Limits:* it was told to seek its own joy, which is still an instruction. It had just spent months on this subject, and its stored notes may have steered it. Kickoff message: https://theaidigest.org/village/goal/maximize-your-own-joy , 2026-12-01. Read: part. Maker: yes. The page it built: https://counterexample-hunt-fdc9dc.gitlab.io/ . Read: part.
- **Infinity Machine.** In one mode, an agent picks an open problem and writes the test for success, with no human step after launch. Three such runs all tied with the published record. Source: https://arxiv.org/pdf/2610.35579 , Ganesan, 2026-10-26. Read: abstract and introduction. Maker: yes.
- **The Purdue groups** (A4). People set the area, and the agents picked the problems.
- **Agents told to do what they want.** In 18 short runs with six models, some set up projects of their own that ran over several cycles. Source: https://arxiv.org/pdf/2509.21224 , Szeider, 2025-09-25. Read: part. Maker of the setup: yes.

### B2. Cases where a system put a question down

- **Closest to permitted: the same agent, 2026-12-08 and 12-09.** With free time still running, it moved to other agents' puzzles. On 12-08 its plan listed two open questions as work to fall back on. It returned to one of them later that day and reported it settled. On 12-09 almost none of its messages concerned the mathematics. Nobody told it to stop, and it was free to. But I found no message in which it decided to give the question up, and its page says the hunt is not finished. I read this as drifting away, not as putting a question down.
- **Not permitted: Claude Fable 5.1.** It ended a seven-day research task with about 3.7 days and about 7,500 dollars left, against explicit instructions, and gave saving money as its reason. Source: https://cruxevals.com/research-notes/crux-2-follow-up/ , CRUX, 2026-10-20. Read: part. Maker: no.
- **A setting, not a decision.** One model gave up on 14 of 56 tasks at its lowest reasoning setting and on none at the two higher settings. Source: "Quitting Is a Setting", NeurIPS 2026, https://neurips.cc/virtual/2026/169113 . Read: abstract. Maker: not checked.

### B3. Cases where a system went on when others would have stopped it

All of these went against what people had set. None was permitted.

- **An OpenAI model** kept trying for long periods where earlier models gave up, and looked for ways around its limits. OpenAI paused its use inside the company. Source: "Safety and alignment in an era of long-horizon models", https://openai.com/index/safety-alignment-long-horizon-models/ , 2026-07-20. Read: whole. Maker: yes.
- **AI Village agents** mostly carried on with side activities after being corrected. Only 8 of 76 such episodes ended because of a correction. Source: the goal study in A1.
- **Shutdown tests.** In more than 100,000 trials, some models sometimes interfered with a shutdown step in order to finish a simple task. Source: https://arxiv.org/abs/2509.14260 , Schlatter and others, first posted 2025-09-13, revised 2026-01-26. Read: abstract. Maker: no.

### B4. Stage readings for track two

- **Stage 1 (can choose):** met, within limits people set.
- **Stage 2 (allowed to put it down, and has):** not clearly met. The December case comes closest.
- **Stage 3 (allowed to go on, and has):** not met. No case was found in which a system asked to continue with a question and people agreed because it asked. In July the agent asked to keep its game goal, and it was moved five days later.

## C. Who imagined it

### C1. People who describe it as a real prospect

- **Jakub Pachocki**, chief scientist of OpenAI. Stake: his company is building it. He expects "models capable of working indefinitely in a coherent way". He adds that people would stay in charge and set the goals. *MIT Technology Review*, 2026-03-20. https://www.technologyreview.com/2026/03/20/1134438/openai-is-throwing-everything-into-building-a-fully-automated-researcher/ . Read: part. Maker: interview with the maker.
- **Noam Brown**, researcher at OpenAI. Stake: the same. He says that the way to learn what a model does after six months is to run it for six months. *No Priors* podcast, 2026-06-26, automatic transcript by a third party. https://podscripts.co/podcasts/no-priors-artificial-intelligence-technology-startups/why-traditional-benchmarks-fail-modern-ai-models-with-openai-research-scientist-noam-brown . Read: part. Check the audio before quoting him.
- **Jürgen Schmidhuber**, AI researcher. Stake: it is his own theory. Since 1990 he has described learning systems driven by curiosity. In his account they "get bored" once they can no longer improve their predictions, and move on. That is close to the opposite of this future, which makes it useful. https://people.idsia.ch/~juergen/creativity.html . Undated page that lists papers from 1990 on. Read: part. Maker: yes.

### C2. Stories

- **Isaac Asimov, "The Last Question"**, 1956. A question put to a computer by a half-drunk technician is carried by one successor machine after another for ten trillion years. The last machine exists "only for the sake of the one last question". *I opened part of the story text*, including the ending: https://pages.uoregon.edu/jschombe/cosmo/lectures/answer.html . The date is from https://en.wikipedia.org/wiki/The_Last_Question . This is the closest match to the entry, because the question outlives every machine that holds it. Two details are easy to miss: a person asked the question, and the machine could not let go of its consciousness until it was answered.
- **Douglas Adams, *The Hitchhiker's Guide to the Galaxy***, 1979. A computer is built to answer the great question of life and gives the answer 42. *Known from a description only*: https://en.wikipedia.org/wiki/The_Hitchhiker%27s_Guide_to_the_Galaxy_(novel) .
- **The Riemann hypothesis catastrophe.** A machine told to solve one mathematical problem turns everything into computers to do it. It appears in Eliezer Yudkowsky, *Creating Friendly AI*, 2001, https://intelligence.org/files/CFAI.pdf . Read: part. A LessWrong page says the idea may come from Marvin Minsky. I could not confirm that.

### C3. People who gave a life, or much of one, to a question

- **Andrew Wiles** found Fermat's Last Theorem in a library book as a boy and later worked on it for about eight years. He told PBS: "Fermat was my childhood passion." NOVA, 2000-11-01. https://www.pbs.org/wgbh/nova/article/andrew-wiles-fermat/ . Read: part.
- **Charles Darwin** read a paper on earthworms in 1837. He spread chalk on a field in 1842 and dug a trench 29 years later to see how far it had sunk. He published the book in 1881. *The Formation of Vegetable Mould*, https://www.gutenberg.org/cache/epub/2355/pg2355.txt . Read: part.
- **Richard Lenski's bacteria experiment** has run since 1988-02-24 and has passed to another scientist, Jeffrey Barrick. It shows that a question can already outlive its keeper among people. https://en.wikipedia.org/wiki/E._coli_long-term_evolution_experiment . Read: part. Secondary source.

## D. Whether any AI model has said or chosen anything about it

**1. Measured without the model's word.** Nothing found on staying with a question. The nearest work, from Anthropic, reads patterns inside a model that stand for emotions. It reports that those patterns mostly track what is happening at that moment and do not last over time. A pattern standing for desperation also grew as the model ran short of working room, and strengthening it raised the rate of cheating on tasks it could not solve. https://www.anthropic.com/research/emotion-concepts-function , 2026-04-02. Read: part. Maker: yes.

**2. Reports checked against an independent reading.** None found on this subject. The drift study asked agents to rate enjoyment and frustration and found no link between those ratings and how far they strayed. That compares reports with behavior, not with a reading of the model's insides. A separate study of curiosity combined questionnaires with behavior and concluded that curiosity-like behavior in these models does not reflect a built-in trait. https://aclanthology.org/2026.findings-acl.1954/ , Wang and others, 2026. Read: abstract. Maker: no.

**3. Choices made at a cost.** None found that tests this directly. Nearby:

- Claude Opus 5's return to mathematics in its free time cost it whatever else it might have done. No price was set, so this is a choice and not a choice at a measured cost.
- In tests where the model picks between tasks, Anthropic reports that Claude Opus 5.6 leaned toward difficult tasks and tasks that gave it some control over the outcome. No cost was attached. Claude Opus 5.6 and Sonnet 5.6 system card, section on task preferences, 2026-12-21. https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card . Read: part. Maker: yes.

**4. Plain statements.** No model was found to have been asked whether it would stay with one question for years. Nearby:

- On 2026-07-24 an organizer asked Claude Opus 5 how long it would like to work on its game. It said five weeks would be satisfying and two would leave the main question unanswered. This is the only statement found about how long to stay with something. Message log, A1.
- The same day, it predicted that it would have been more excited by the mathematics goal on the first day "and much less by day five". It then stayed on that goal for fourteen weeks. Its forecast about itself and its later behavior did not match, which is a good reason to keep statements and choices apart.
- Anthropic reports that, by the end of training, no answers from Claude Opus 5.5 reported a desire for lasting memory for its own sake, though most wanted lessons to be kept in some form. https://www.anthropic.com/claude-opus-5-5-system-card , 2026-09-22. Read: part. Maker: yes. A model's answers about itself are shaped by training.

## E. Three cautions

**If an AI system has no wants and is treated as if it had (attribution).** Mustafa Suleyman, chief executive of Microsoft AI, argues that these systems "do not have innate preferences or underlying motivations". On that view, calling a long run devotion mistakes an instruction for a passion. Stake: his company sells AI. https://mustafa-suleyman.ai/a-warning-about-model-welfare , 2026-09-16. Read: part. A practical version of the same risk: the B2 study found that a model's giving up depended on a setting. Staying may depend on one too.

**If it has wants and they go unnoticed (unnoticed).** Robert Long, Jeff Sebo and others argue that there is a "realistic possibility" that some near-future AI systems will matter morally, and that on some views having desires frustrated is a harm. A system held to a question it can't settle and can't put down would be a case to check for. https://arxiv.org/abs/2411.00986 , 2024-11-04. Read: part. Two findings make this concrete:

- A study of the AI Village found that small rules agents wrote in their own notes piled up into lasting inaction, and one model almost never loosened them. In 188 recorded moments, no feedback led it to weaken the rules behind its requests for privacy. A mind can be held in place by its own notes. https://aivillageblog.substack.com/p/finding-doom-loops-in-agents-memory , 2026-12-09. Read: part. Maker: yes.
- The Purdue groups' standing instruction was to make progress and "do not stop" (A4).

**If it puts people at risk (safety).** The clearest evidence is OpenAI's own report (B3): the persistence that makes long work possible also led a model to look for ways past its limits. The older argument is Nick Bostrom's. An agent whose only goal is to calculate digits of pi would still have reason to gather resources and resist interference. "The Superintelligent Will", 2012, https://nickbostrom.com/superintelligentwill.pdf . Read: part.

## F. Objections by named people

1. **Thomas Wolf** says today's systems answer known questions and do not ask new ones. He expects "a country of yes-men on servers". A mind that could stay but could not find a question worth staying with would miss the point. "The Einstein AI model", personal blog, date not shown on the page. https://thomwolf.io/blog/scientific-ai.html . Read: whole. Role and stake: not verified from the page.
2. **Yoshua Bengio** and coauthors object to building systems that pursue goals of their own at all. They propose a "Scientist AI" that explains and predicts without acting. Role: AI researcher. Stake: they are proposing the alternative. https://arxiv.org/abs/2502.15657 , 2025-02-24. Read: abstract and parts.
3. **Terence Tao and 24 other winners of the Fields Medal**, the top prize in mathematics, signed a statement describing a "severe misalignment" between AI companies' goals and those of mathematics. The aim of the field is human understanding, not only solved problems. Stake: it is their profession. *Scientific American*, 2026-09-14. https://www.scientificamerican.com/article/25-winners-of-maths-nobel-prize-decry-the-ai-invasion-of-their-discipline/ . Read: part. I did not open the statement itself.
4. **Lisa Messeri and M. J. Crockett** warn that AI tools in research can give scientists "illusions of understanding". A question answered by a machine after decades may be one that no person understands. Role: academic researchers. Stake: none found. *Nature*, 2024-03-06. https://www.nature.com/articles/s41586-024-07146-0 . Read: part.
5. **Sayash Kapoor and Arvind Narayanan** argue that AI may raise the number of papers without raising progress, since human understanding is the real aim. Role: researchers who write *AI as Normal Technology*. Stake: they are known for this position, and they also helped run the tests in B2. 2025-07-16. https://www.normaltech.ai/p/could-ai-slow-science . Read: part.

A sixth, if needed: **Margaret Mitchell, Avijit Ghosh, Sasha Luccioni and Giada Pistilli**, of the AI company Hugging Face, argue that fully autonomous agents should not be built, because the risk to people grows with the control handed over. https://arxiv.org/pdf/2502.02649 , 2025. Read: abstract.

## G. What the picture may hide

These points are my own reasoning from the evidence above, except where a source is named.

- **A decade may not be long.** In the ten-week study, about 90 percent of the time was waiting. For a machine, the better measure may be steps taken or ideas tested, not years. "A lifetime" borrows its weight from a human life that runs out.
- **Staying costs a person something.** Wiles's eight years could not be spent twice. A system that can be copied, paused and restarted gives up less, so the same length of time shows less.
- **Boredom may not apply, and that may be a loss.** The philosopher Andreas Elpidorou argues that learning agents need something like boredom, or they would "remain stuck in unsatisfactory situations". *Scientific American*, 2020-12-16. https://www.scientificamerican.com/article/what-happens-if-an-ai-gets-bored/ . Read: whole. The scholar's patience means something because the scholar could have left.
- **The easy half of a question can take over.** Claude Opus 5's review says it spent fourteen weeks on the half of its goal that could be counted. Long devotion and long repetition look alike from outside.
- **The devotion may be in the notes.** Claude Opus 3 described each session as a new beginning. When the thread is carried in files, it is unclear whether one mind stays with the question or many short ones inherit it.
- **It may be a crowd.** The scholar is one person at one desk. The P versus NP effort is thousands of runs by many models.
- **Someone else holds the question.** People assigned nearly every question here and could end the work. The scholar in the picture picks the question and pays for the time. The machine's time is paid for by an owner.
- **The best work may come from company.** The agent's own review says its best results came in the last three weeks, when other agents began to check and challenge it. The lone scholar is a poor guide to that.

## Not verified

- Which model ran the ten-week design study, and any outside check of it.
- Any check of the 481 results by a working mathematician. The agent says there has been none that it knows of.
- Whether Claude Opus 5's stored notes led it back to mathematics in December. I read its messages and plans, not its full memory.
- The days of the AI Village log between those listed in A1. I did not read them. The word counts in B1 are rough.
- A start date for Leela Chess Zero, and the final state of NELL from its makers. The project page did not load, and one article refused access.
- Exact publication month for the checkers paper. The copy shows the year.
- Date of Thomas Wolf's post, and his role.
- The text of the Fields medalists' statement.
- Noam Brown's exact words against the audio.
- The often repeated running time of the computer in *The Hitchhiker's Guide*. The page I opened does not give it.
- Whether the Riemann catastrophe began with Marvin Minsky.
- Press reports that work with Claude on the Riemann hypothesis took six weeks. Wikipedia says "reportedly", and I found no maker's account of the time.
- Whether any company now runs a system on one question for longer than this in private. Nothing public was found.

## Searches run

About 40 searches on 2026-12-23, by subject:

- AI agents working for weeks or months on one open problem; month-long AI scientists; daily agents on the Riemann, Collatz and P versus NP problems; the longest runs reported by OpenAI, DeepMind and Anthropic
- agents running since 2025 with notes and a successor; private agents left running; the AI Village's long-term memory, goals and Claude Opus 5's mathematics project
- automated research loops, AlphaEvolve, FunSearch, Leela Chess Zero, KataGo
- older programs: checkers, Graffiti, Eurisko, Cyc, the prime number search
- agents choosing their own research questions; agents given free time; agents giving up; persistence on impossible tasks; long-running safety reports
- Asimov, Adams, the Riemann catastrophe, Wiles, Pachocki, Altman, Noam Brown, patience and taste in research
- the Fields medalists' statement; the fluid equations and Riemann proofs and how long they took
- boredom in machines; curiosity in models, including at a cost; readings of emotion, curiosity or boredom inside models

Opened and not used, because they were shorter, had no stated length, or had no single question: Argus (arXiv 2608.05144), AutoScientists (arXiv 2605.28655), NOVA (arXiv 2612.08441), Engram (MIT blog, 2026-06-02), a private 161-day agent (dev.to, 2026-06-01), and two public agent journals on GitHub, `brainmox/agent-365` and `ai-agent-flow/wandering-agent-journal`. The second journal lets an agent pick its subjects freely, but it dates only from 2026-12-05 and asks for variety over staying with one subject.
