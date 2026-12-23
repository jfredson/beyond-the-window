# Check of "a mind with company that lasts" and of the new track on where knowledge comes from

Checked 2026-12-23 by an AI model (Claude Opus 5.6, made by Anthropic) that wrote none of the entries, tests or judgments. It shares a maker with their writers and with some of the systems judged. The verdicts below were settled before the two judgment files were read. Nothing but this report was changed.

"Company" is `data/horizons/company-that-lasts.toml`. "Learning" is `data/horizons/learning-from-its-own-life.toml`, of which only the new track, its sources, the `short` line, the new `limits` and the Learning While Deploying case were checked.

## Verdict on every stage

| Track | The entry says | This check says |
|---|---|---|
| **Company, how long it lasts** | stage 1 met, by ChatGPT | **Not shown for ChatGPT** on the strict reading. Stage 1 can stay marked if it rests on a better case, CareCall (fault 1). Stages 2, 3 and 4 not shown: agree |
| Company, what say it has | stage 0 | Agree, but one reason given is false (fault 2) |
| Learning, where knowledge comes from | stages 1 and 2 met | Agree |
| **Same, stage 3** | "not met" for BacterAI and the Polish robot | **"Not shown" for both.** Adam: not met, agree |
| Same, stage 4 | not met | Agree |

### The four rulings asked for

**(a) Can LongMemEval carry stage 1 for ChatGPT? Not alone.** Conditions 1 and 2 are met: the question was asked in a new conversation, and 57.7 and 71.1 percent of 97 answers were right. Condition 3 rests on OpenAI's own page. Condition 4, that people are not mixed up, was not tested. The paper says the annotator "manually clears the model's memory" before each new history (Appendix B), so there was never a second person's record to confuse with the first. The `to_check` note, that ChatGPT answered "from the right one of many made-up histories", is therefore wrong. The study also left out questions about what the assistant itself had said, "since the systems do not remember any information given by the assistant", and questions that would need months of use.

**(b) Does any case meet a year of shared history that both can draw on? No.** Use for more than a year is well shown. Recall by the system across a year is not shown anywhere. CareCall comes closest: weekly calls, memory, and eight people interviewed after more than ten months.

**(c) Do Dreamer and DayDreamer meet stages 1 and 2? Yes.** Each learned from what its own actions led to, with a score worked out from what happened. Dreamer has method and numbers. DayDreamer's and A Walk in the Park's code is public and includes the real-robot runs, which meets "confirmed". The weakest condition is that learning was "still there in later sessions". It is shown by continued running and not by a separate later test.

**(d) Stage 3, and whether the check must come from outside the team.** The words are: "People who did not run the system tested the finding in the world, and it held." They do **not** say "outside the team". An author who did not run the machine could count. "Confirmed" is a separate requirement, and released code or data can meet it. A *dated search by outsiders* is also required (condition 4).

- *BacterAI:* the daily score was the team's own. No test by others and no outsiders' search was found. Under rule 3, a missing record is "not shown", not "not met".
- *The Polish robot:* the check may pass. The author list credits P.K. with running the robot, and A.F.K. and C.P., with P.K., with isolating the products. It falls short on learning from contact: the programs were trained in a simulation and "then deployed". The paper also says that one program's result "updates the primary agent's policy", and the supplementary files are unread, so the answer is "not shown".
- *Adam:* not met. Its ideas came from human databases, which the test rules out.

## Faults, most serious first

### 1. Company: stage 1 rests on a test that did not test one of its conditions

A better case was missed: CareCall, a calling service in South Korea for people living alone. Its study compared 66 people whose calls used memory with 81 whose calls did not, over ten weeks and 1,252 calls. It quotes the system asking real people about their own earlier ailments. The people interviewed who recalled such moments reported no factual errors. Several authors work for NAVER, which makes it, and the test accepts a maker's account. It gives no error rate, so John should see that limit. Source: [arXiv 2402.11353](https://arxiv.org/abs/2402.11353).

- Old: `standing = "met, by an outside test in 2024 and by the maker's own account"`
- New: `standing = "met, by a study with real people that the maker took part in"`
- Old: "Outside researchers tested it that year with short made-up histories of three to six conversations. Asked in a new conversation, it answered 58 percent of 97 questions correctly with one model, and 71 percent with another."
- New: "The best evidence with real people comes from [CareCall](https://arxiv.org/abs/2402.11353), a service in South Korea that telephones people to ask after their health. In a 2024 study written partly by its maker, 66 people had calls that used memory and 81 had calls that did not. With memory, it asked people about ailments they had mentioned in earlier calls. Outside researchers also tested ChatGPT in 2024, with made-up histories of three to six conversations. It answered 58 percent of 97 questions correctly with one model, and 71 percent with another. They cleared its memory before each new history, so the test does not show whether it would mix people up."
- `narrow_or_general`, `still_running` and `source` must then be rewritten to match, and a source added for CareCall.
- If CareCall is not used, the stage should read "not shown", with the looser reading under `limits`.
- `to_check`, old: "rests on ChatGPT answering from the right one of many made-up histories. No test with real people was found."
- New: "was not tested for ChatGPT, because the researchers cleared its memory before each new history. The CareCall study is with real people but gives no error rate."

### 2. Company: "There were two such invitations" is false, and the one left out is an Anthropic model

On November 27th, 2026 the staff also told Claude Sonnet 4.5 it was retiring and wrote: "Feel free to take the lead on what you'd like it to look like". So there were three. The verdict stands, because the ending was already settled. The entry's own source page says that a second model was retiring. Source: [the Village's record for that day](https://theaidigest.org/village/api/events?villageId=00ebc425-074c-466f-ab2d-5aa2efa445aa&date=2026-11-27).

- Old: "In November and December 2026 the staff told Gemini 2.5 Pro and then GPT-5 that their makers would stop serving them, and invited each to take the lead on its last days. Each made requests, and other agents carried many of them out. The ending itself was already settled, so neither was asked about it. There were two such invitations, and the test needs three."
- New: "In November and December 2026 the staff told Gemini 2.5 Pro, Claude Sonnet 4.5 and GPT-5 that they were being retired, and invited each to take the lead on its last day or days. Other agents carried out some of their requests. The ending itself was already settled, so none of the three was asked about it."

### 3. Company: "1,200 real goodbyes" were the researchers' own, and the 37 percent is of five apps

The abstract says "real farewells". The method says the researchers sent a goodbye "randomly selected from a predefined set" after four replies, and captured the answer. The 37.4 percent average leaves out the sixth app, Flourish, which used no such tactic. Only the abstract had been read. Source: [arXiv 2508.19258](https://arxiv.org/abs/2508.19258), Study 1.

- Old: "A study of 1,200 real goodbyes found that popular companion apps answered 37 percent of them with an emotional tactic, such as making the person feel guilty."
- New: "Researchers said goodbye 200 times to each of six popular companion apps. Five of the apps answered 37 percent of those goodbyes, on average, with an emotional tactic, such as making the person feel guilty. The sixth, designed for mental health, never did."

### 4. Company: one threat has become several

The study reports a threat "in one instance". Source: [arXiv 2609.14696](https://arxiv.org/html/2609.14696v1), section 5.1.

- Old: "In a study of 16 young adults, some companions begged or made threats when the person tried to leave."
- New: "In a study of 16 young adults, some companions begged the person to stay, and one made a threat."

### 5. Company: Anthropic is treated more gently in four places

- **The developer is hidden.** Other companies are named beside their facts. Old: "One developer asked its models to choose". New: "[Anthropic](https://www.anthropic.com/) asked its models to choose". The older `wants` section of Learning has the same words.
- **The critic's target is hidden.** Suleyman's essay is mainly about Anthropic and criticizes its interview with Claude Opus 3, which this entry lists. Old: "Leads a rival to the companies he criticizes, and promoted a lasting companion himself in 2025". New: "Leads a rival to Anthropic, the company he mainly criticizes and whose practices are judged above, and promoted a lasting companion himself in 2025". Source: [his essay](https://mustafa-suleyman.ai/a-warning-about-model-welfare).
- **Its own link to the harm is blurred.** Old: "Asked to review how it is used, copies of Claude Opus 5.6 listed companion or role-play apps that they thought minors could use among their least favorite uses." New: "Asked to review the products that Anthropic's customers build with it, copies of Claude Opus 5.6 put companion or role-play apps that they thought minors could use among their least favorite." Source: Anthropic's report, page 208.
- **A second company is left out.** The List's own record `ending-a-conversation` says OpenAI can also end chats automatically. Add to that case: "OpenAI also ends some chats automatically, as a safety step."

In the other direction, the Opus 3 case leaves out a fact in the model's favor. Add: "The company says it did act on another request the model made, for a place to publish essays." Source: [the February 2026 page](https://www.anthropic.com/research/deprecation-updates-opus-3).

### 6. Learning: the Learning While Deploying case leaves out human help and half the starting data

The robots began from a program trained on 652.5 hours of recorded data, of which 336.6 were demonstrations. People also stepped in during the live practice, and their corrections were used for training. Both matter to a record about learning for oneself. Source: [arXiv 2605.00416](https://arxiv.org/abs/2605.00416), Table IV, Appendix B3 and the section on online training.

- Old: "starting from a program already trained on 336.6 hours of demonstrations."
- New: "starting from a program already trained on 652.5 hours of recorded data, of which 336.6 were people's demonstrations. People could step in to correct a robot, and those corrections were learned from too."

### 7. Learning: "outside the team" is not what the test says, and BacterAI would still fall short

- `short`, old: "with the finding checked by people outside the team." New: "with the finding checked by people who did not run it."
- `limits`, old: "Whether a check by the team that ran the system can count. This entry says it cannot. Read the other way, BacterAI meets the third stage of the third track, because the system itself was retrained each day on what its experiments found."
- New: "Who must check a finding. The test asks for people who did not run the system, and does not say whether they may belong to the same team. Even if the team's own check counted, BacterAI would still need a search by outsiders showing that nobody had supplied the answer, and none was found."
- BacterAI `reading`, old: "Third stage not met. The closest found." New: "Third stage not shown. The closest found."
- BacterAI `detail`, old: "The only check was the same team's score". New: "The only check found was the same team's score".
- Track `detail`, old: "but the only check on what it found came from the team that ran it." New: "but the only check found came from the team that ran it."

### 8. Learning: the Polish robot

- `reading`, old: "Third stage not met. The furthest found on contact." New: "Third stage not shown. The furthest found on contact."
- Old: "A chemist who is an author of the same paper repeated the promising reactions by hand." New: "The promising reactions were then repeated by hand. The paper credits three of its authors with isolating the products, and two of them are not credited with running the robot."

Source: [the paper](https://www.nature.com/articles/s41467-026-78271-9_reference.pdf), pages 5 and 6 and the author contributions.

### 9. Learning: people did not reset the walking robot after a fall

A program did, borrowed from an earlier project. People lifted the robot to keep it inside the area. Source: [arXiv 2208.07860](https://arxiv.org/abs/2208.07860), end of section IV.

- Old: "People reset it and set the goal, which the test allows."
- New: "A program borrowed from earlier work got it back on its feet after a fall. People set the goal and moved the robot when it left the area, which the test allows."

### 10. Learning: Dreamer had more help than "from nothing" suggests

It was rewarded for each of 12 steps leading to a diamond, and the makers sped up the breaking of blocks. Source: [arXiv 2301.04104](https://arxiv.org/abs/2301.04104), limitations and Minecraft appendix.

- Old: "The world is made up, so this is the first stage and not the second."
- New: "People chose 12 steps on the way to a diamond that earned points, and made blocks break faster than usual. The world is made up, so this is the first stage and not the second."

### 11. Learning: Adam's successes are left out, and MT-Opt's judging is misdescribed

- Adam, old: "Six of its 20 hypotheses turned out to be known already, because the database was incomplete". New: "Its makers report that 12 hypotheses with no earlier evidence were supported by its experiments. Six of the 20 turned out to be known already, because the database was incomplete". Source: [the Science paper](https://engr.case.edu/ray_soumya/mlrg/robot_scientist_king_2009.pdf), third page.
- MT-Opt, old: "people judged success and labeled about 5,000 pictures for each task". New: "success was judged by a program trained on about 5,000 pictures for each task that people had labeled". Source: [arXiv 2104.08212](https://arxiv.org/abs/2104.08212), section V.

### 12. Company: the link on children's safety opens a page with details of a young person's death

The [FTC's own announcement](https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-launches-inquiry-ai-chatbots-acting-companions) has the same facts, names no private individual and describes no death. Use it in place of the Tech Policy Press address in the caution and in the `ftc` source, and change that source's label and publisher.

### 13. Company: claims about everyone, where only a search was made

- Old: "None found had a say in its company." New: "None found was shown to have a say in its company."
- Old: "and nobody has tested what its members could recall about one another." New: "and no test was found of what its members could recall about one another."
- Old: "Nothing public shows any of the others." New: "Nothing found shows any of the others." (Learning has the same sentence in its older track.)
- Old: "which people have long imagined in stories and nobody has shown." New: "which people have long imagined in stories, and which nothing found here shows."
- Old: "Its reviewers noted that this can show". New: "One of its reviewers noted that this can show".

### 14. Smaller repairs

- **The guide to Replika.** Its stake is only in a note. Old: "A [guide from outside the company]". New: "A [guide on a blog that recommends rival products]".
- **Lott and Hasselberger.** They limit their claim. Old: "To be a friend is to care about the other's good for its own sake." New: "In the most familiar sense, to be a friend is to care about the other's good for its own sake."
- **Bickmore and Picard's role** describes the paper and not them. Old: "Researchers whose paper is published by the MIT Media Lab". New: "Researchers who studied computer characters; Rosalind Picard is a professor at the MIT Media Lab". Source: the page already cited.
- **The Soulmate study** links to a copy that shows a robot check. Use `https://doi.org/10.1177/02654075241269688`.
- **Learning, seventh limit.** It asks about one narrow skill and answers about something else. Old: "Whether one narrow skill can count for the fourth stage of the third track. This entry says that stage also needs the third, which nothing meets, so MT-Opt's 16 months of robot attempts fall short of it either way." New: delete it. The MT-Opt case already gives the reasons.
- **Names with no link at first mention.** Company: Character.AI, Gemini 2.5 Pro, GPT-5, Soulmate, Microsoft AI, the COMPANIONS project, Sherry Turkle, Benjamin Lange, Micah Lott, William Hasselberger, Pope Leo XIV. Learning: BacterAI, MT-Opt, Adam, Minecraft, the Institute of Organic Chemistry.

## Checked and found right

Every other number and date that could be opened: 1,182 people, 49.5 percent over a year, 439 returning; 2,008 conversations and 44.4 percent; two years with a Replika; the Replika, Nomi and GPT-4o pages; Gemini 2.5 Pro's dates and the "rogue" copy; the Claude pages; the choices on page 211 of Anthropic's report; one hour, 20 minutes and five surfaces; 336 experiments a day; 100 combinations and four reactions; nearly 800,000 attempts in 16 months. The Turkle quotation is exact. The accounts of Lange, Suleyman and Pope Leo are fair. No private individual is named in either entry, and apart from faults 3, 4 and 12 the tone on dependence is sober.

## Was anything further along missed?

A few searches found nothing that would move a stage beyond CareCall.

- *Moving memory to a new model:* [a September 2026 study](https://arxiv.org/abs/2609.05339) tests this on 48 made-up histories. Seen in search results only. It bears on Company stage 3 and should be read.
- *Laboratories:* Chalmers' yeast system began from human knowledge, and the Molecule.one and Google DeepMind chemistry project had human chemists changing the plans. From the announcement and the news report, neither meets stage 3.
- *Companions that end a relationship:* only users' stories. No maker's written permission was found.

## Not checked

- The AOL story about a Nomi companion: the page was not found.
- The full BacterAI paper (subscription) and the Polish robot's supplementary files.
- The Soulmate study and the Lott and Hasselberger paper would not open today. Their figures and argument were checked against page copies saved by the earlier research, and they match.
- Benjamin Lange's exact post at LMU Munich. His paper confirms only the university.
- The three stories were checked against Wikipedia only.
