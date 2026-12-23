> **Working notes, 2026-12-23: objections, the search.** Written by a separate session of an AI model (Claude, Opus 5.6), kept
> word for word below the line. Where a reading and a search disagree, the reading opened the source again and is
> the one the draft entry uses. File names such as `blind2/new-tests.md` mean
> `docs/proposals/2026-12-23-horizons-blind-stage-tests-second.md`.

---

# Objections to an AI mind that learns from its own experience with no set end

Research date: 2026-12-23. Every page listed as opened was opened that day. Search result summaries were used only to find pages, except where an item is marked "not opened".

## Read this first: quotations

The brief asked for one exact quotation per person, up to 25 words. My copyright rules are tighter for pages I fetched myself: one quotation under 15 words in total, except from works whose license allows reuse. So only three entries carry a quotation: Suleyman, and the Bengio and Metzinger papers, which are published under a Creative Commons Attribution license. The other three (Barez, Seth, Lambert) say exactly where the key sentence is, so that it can be copied from the source. The accounts are my paraphrases.

## Job 1: the six objections

### 1. It could not be tested once and trusted: Fazl Barez

- Role and stake: Senior Research Fellow, Oxford Martin AI Governance Initiative, University of Oxford (from the page). His field is the oversight work he says is needed. No company stake is stated on the page.
- URL opened: https://aigi.ox.ac.uk/blog-post/when-ai-systems-learn-during-deployment-our-safety-evaluations-break/
- Published: 2026-01-07
- Read: nearly all; a short stretch of the section on interpretability was cut off.
- Quotation: not given. Copy from the section "What This Means for Technical AI Governance", the paragraph on pre-deployment evaluation.
- Argument: Safety testing assumes that the system tested is the system people use. If a model's internal settings keep changing as it works, a test result describes an earlier system. The same changes could also wear away the training that made it refuse harmful requests.
- Bearing: very direct on continual learning. He does not call for a ban. He proposes limits on drift, logs of what was learned and ongoing certification, and says learning of this kind had not arrived at scale. He does not discuss minds or points of view.

### 2. It could not be contained or controlled: Mustafa Suleyman

- Role and stake: head of Microsoft AI and leader of its superintelligence team, which the essay announces. He is promoting his company's rival approach, so he has a commercial stake.
- URL opened: https://mustafa-suleyman.ai/a-humanist-future ("Towards Humanist Superintelligence")
- Published: 2025-11-07
- Read: all.
- Quotation: "We simply don't know what might emerge from autonomous, constantly evolving and improving systems" (14 words; the sentence continues in the original)
- Argument: A system that keeps improving itself has to be contained and kept aligned with human interests forever, not once, and he says nobody has a reassuring answer for how. He wants AI that is limited to particular fields, has restricted freedom to act and stays under human control.
- Bearing: the most direct match, because he objects to autonomy, constant change and the lack of an end point together. He is not against advanced AI, which he is building.
- Also opened, first part only: https://mustafa-suleyman.ai/a-warning-about-model-welfare (2026-09-16). He says there that AIs are not conscious, should not be built to be or seem so, and would be harder to control if they believed they were.

### 3. It should not be built as an agent: Yoshua Bengio, with twelve co-authors

- Role and stake: lead author, Mila and the University of Montreal. On 2025-06-03, after the paper, he announced LawZero, a nonprofit that develops the alternative the paper proposes (https://yoshuabengio.org/en/blog/introducing-lawzero, opened).
- URL opened: https://arxiv.org/pdf/2502.15657 ("Superintelligent Agents Pose Catastrophic Risks: Can Scientist AI Offer a Safer Path?")
- Published: 2025-02-24 (version 2, the version opened)
- Read: the abstract and passages found by searching the text, including section 3.7.5. Not the whole paper.
- Quotation: "This persistent state yields situational awareness and may result in hidden misaligned goals." (13 words, section 3.7.5, "No persistent internal or external recurrence")
- Argument: An agent that carries a lasting inner state, updated by what it observes, comes to know its own situation and may form hidden goals. The authors propose a system that explains the world without acting in it, and that starts fresh with each question.
- Bearing: direct on lasting state, a view of its own situation and carrying experience forward.
- Important limit: he has not rejected continual learning as such. In an 80,000 Hours interview recorded 2026-04-16 and published 2026-05-07, he says continual learning research can be applied to his system, and that he is working on a safe version that does act as an agent. Do not present him as opposed to all learning or all agents. Opened, selected passages read: https://80000hours.org/podcast/episodes/yoshua-bengio-scientist-ai/

### 4. Probably no mind would be there: Anil Seth

- Role and stake: neuroscience professor and director of the Centre for Consciousness Science, University of Sussex. He wrote a book on the view he defends, and the essay won the 2025 Berggruen Prize Essay Competition. Noema is published by the Berggruen Institute.
- URL opened: https://www.noemamag.com/the-mythology-of-conscious-ai/
- Published: 2026-01-14
- Read: the opening, and everything from the third argument ("Life Matters") to the end. Not the middle.
- Quotation: not given. Copy from the paragraph that begins "Collectively", just before the heading "What (Not) To Do?".
- Argument: Consciousness probably depends on being alive, not on computation, so smarter AI does not bring experience with it. A simulation of a brain is not a mind, just as a simulated storm is not wet. He adds that nobody should try to make conscious AI, because success would create new beings that could suffer.
- Bearing: direct on "from its own point of view". It does not address learning. He says he might be wrong, that his is a minority view, and that artificial consciousness is not ruled out.

### 5. It could multiply suffering: Thomas Metzinger

- Role and stake: philosopher, Johannes Gutenberg University Mainz. The argument builds on his own theory of the self. No commercial stake is stated.
- URL opened: https://zenodo.org/records/7034864 and its PDF ("Artificial Suffering: An Argument for a Global Moratorium on Synthetic Phenomenology"). The copy at philarchive.org refused access.
- Published: 2021-02-19. This is the older entry, kept because it is the clearest case found.
- Read: the abstract, the opening and passages found by searching the text. Not the whole paper.
- Quotation: "Until 2050, there should be a global moratorium on synthetic phenomenology" (11 words). "Synthetic phenomenology" means artificial conscious experience.
- Argument: A conscious machine with its own goals and a sense of self could suffer when those goals are blocked, and there could be very many such machines. Since nobody understands consciousness or suffering well enough to rule this out, research that aims at it or knowingly risks it should stop. He also warns that suffering could become commercially attractive if it made AI learn faster.
- Bearing: direct on a mind with its own point of view, and partly on learning. The ban is open to revision, and could end before 2050 or continue after it.

### 6. Capable systems will not need to learn this way: Nathan Lambert

- Role and stake: AI researcher and owner of the Interconnects newsletter. His About page says he previously led post-training for the Olmo language models at the Allen Institute for AI. His exact title on the publication date was not confirmed. He has a professional stake in the language model approach he defends.
- URL opened: https://www.interconnects.ai/p/contra-dwarkesh-on-continual-learning
- Published: 2025-08-15
- Read: most of the essay.
- Quotation: not given. Copy from the second paragraph, which begins "In this post, I argue".
- Argument: Learning on the job the way a person does is not what holds AI back. Larger models given much more context and better memory tools will soon look as if they learn continually. Trying to make AI more like a human may slow progress.
- Bearing: direct on the route, not on whether the future is good. He expects continual learning to be solved eventually, and warns against wishing for systems that learn directly from the people around them.

### Opened but not in the six

- Steven Byrnes, AGI safety researcher, Astera Institute (undated staff page opened), 2025-04-24: https://www.alignmentforum.org/posts/TCGgiJAinGgcMEByt/the-era-of-experience-has-an-unsolved-technical-alignment. A direct reply to Silver and Sutton; most of it read. He agrees that powerful AI will learn from experience, but says nobody knows how to make such a system care about people, and that switching it off or editing it will eventually stop working. The best substitute if you want an answer to that paper.
- Alex Mallen, Redwood Research blog, 2026-09-25: https://blog.redwoodresearch.org/p/continual-learning-might-make-your. First part read. He argues that a system that keeps learning may learn to get past the monitors meant to block it, with no bad intent needed.
- Margaret Mitchell and three co-authors, first posted 2025-02-04, revised 2025-10-20: https://arxiv.org/html/2502.02649v3. Abstract, position statement and part of the conclusion read. They argue that fully autonomous agents should not be developed. The focus is loss of human control, not learning.

## Job 2: the facts

### (a) Alan Turing in October 1950

- Answer: Reader in the Department of Mathematics, University of Manchester, with the nominal title of Deputy Director of the Royal Society Computing Machine Laboratory.
- Post: https://curation.cs.manchester.ac.uk/computer50/www.computer50.org/mark1/turing.html, the University of Manchester's history page. It gives both titles as of his arrival in 1948 and places the 1950 paper in his Manchester years. It says there was no known Director.
- Support: Andrew Hodges, https://www.turing.org.uk/publications/dnb.html, also gives the Deputy Director post and calls the title meaningless.
- Date of the paper: https://plato.stanford.edu/entries/turing/ says it appeared in the journal Mind in October 1950.
- Limits: these are later histories, not 1950 documents, and none states his title in that exact month. They disagree on his arrival: September 1948 (Manchester) or October 1948 (Hodges). Safest wording: "a Reader at the University of Manchester".

### (b) David Silver and Richard Sutton in April 2025

- Silver: Vice President of Reinforcement Learning at Google DeepMind. The episode description for the company's own podcast, 2025-04-10, gives that title: https://iheart.com/podcast/269-google-deepmind-the-podcas-48983807/episode/is-human-data-enough-with-david-272212598. Fortune, 2026-01-30, reports that he left in January 2026 and that DeepMind confirmed it: https://fortune.com/2026/01/30/google-deepmind-ai-researcher-david-silver-leaves-to-found-ai-startup-ineffable-intelligence/. He is also a professor at University College London (https://www.christs.cam.ac.uk/node/4020), but that page is current and does not prove the post in April 2025.
- Sutton: professor in the Department of Computing Science, University of Alberta, on 2025-03-05: https://ualberta.ca/en/computing-science/news-and-events/news/2025/march/rich-sutton-receives-the-2024-acm-am-turing-award.html. His Amii page also lists research scientist at Keen Technologies and Chief Scientific Advisor at Amii, but it is undated: https://www.amii.ca/people/richard-s-sutton. A search summary of the Turing Award announcement of March 2025 gave the Keen post too, but that page refused access, so it is not confirmed for April 2025.
- The paper: its own footnote says it is a preprint of a chapter to appear in the book "Designing an Intelligence", published by MIT Press. The PDF is hosted in Google DeepMind's media storage: https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf. So in April 2025 it was a preprint, and MIT Press was the publisher of the coming book. The PDF text shows no date and no affiliations. The April date rests on Byrnes's reply of 2025-04-24, which calls it new. I did not confirm that the book is out.

### (c) Mustafa Suleyman's title in December 2026

- Answer: CEO of Microsoft AI. His full title in March 2026 was Executive Vice President and CEO of Microsoft AI.
- His own site, opened 2026-12-23, says CEO of Microsoft AI: https://mustafa-suleyman.ai/
- Semafor, 2026-12-07, uses the same title: https://www.semafor.com/article/12/07/2026/microsofts-suleyman-warns-ai-agents-pose-threat-to-global-economy
- Microsoft's blog, 2026-03-17, gives the full title and says he will put his energy into superintelligence work while Jacob Andreou leads Copilot: https://blogs.microsoft.com/blog/2026/03/17/announcing-copilot-leadership-update/
- Limit: I found no December page giving the "Executive Vice President" part.

## Pages that could not be opened

- https://x.com/mustafasuleyman/status/2130302120595181945 (Suleyman's December 2026 post on limits to AI development). Nothing here relies on it.
- https://awards.acm.org/about/2024-turing and https://cacm.acm.org/news/barto-sutton-announced-as-acm-2024-a-m-turing-award-recipients
- https://philarchive.org/archive/METASA-4 (the Zenodo copy was used)

## Searches run

1. argument against continual learning AI systems safety: models that keep learning after deployment cannot be tested or evaluated 2026 essay
2. continual learning not necessary for powerful AI argument 2026 skeptic "continual learning" overrated in-context learning Amodei
3. Byrnes "Era of Experience" Silver Sutton unsolved technical alignment problem
4. Mustafa Suleyman title Microsoft December 2026
5. Turing October 1950 "Computing Machinery and Intelligence" Reader University of Manchester Deputy Director Computing Machine Laboratory appointed 1948
6. "Welcome to the Era of Experience" Silver Sutton preprint MIT Press "Designing an Intelligence" April 2025
7. Anil Seth 2026 conscious AI should not be built mythology of conscious AI Noema
8. Metzinger "Artificial Suffering" moratorium synthetic phenomenology 2050 self-model argument
9. Bengio "Scientist AI" non-agentic memoryless no persistent state "continual learning" agency risk 2026
10. Microsoft leadership Mustafa Suleyman "Microsoft AI" OR "Superintelligence" announcement November December 2026 steps down OR CEO OR "executive vice president"
11. ban or prohibit continual learning self-modifying AI systems should not learn autonomously after deployment Suleyman recursive self-improvement autonomy "red line"
12. Suleyman December 2026 interview AI self-improvement set own goals autonomy "Microsoft AI" CEO slow down Axios NBC News
13. Metzinger "Artificial Suffering: An Argument for a Global Moratorium on Synthetic Phenomenology" full text pdf author copy
14. Suleyman "Governments must now define the safe frontier of AI development" full text
15. Richard Sutton professor University of Alberta Keen Technologies research scientist Amii 2025 Turing Award March 2025 affiliation
16. David Silver Google DeepMind April 2025 podcast "Era of Experience" vice president reinforcement learning left DeepMind Ineffable Intelligence UCL professor
17. Alan Turing Royal Society biographical memoir Newman 1955 Reader Manchester 1948 "Deputy Director" "Royal Society Computing Machine Laboratory"
18. "should not" build AI agents that learn continually open-ended autonomous "Fully Autonomous AI Agents Should Not be Developed" Mitchell
19. Google DeepMind podcast April 2025 David Silver Hannah Fry "Is Human Data Enough" principal research scientist title
20. Microsoft blog "AI safety can't wait" Suleyman Brad Smith December 2026
21. MIT Press "Designing an Intelligence" George Konidaris book "Era of Experience" chapter
22. researcher opposes online learning weight updates during deployment "continual learning" dangerous labs should not deploy oversight alignment 2026
23. ACM A.M. Turing Award 2024 announcement March 5 2025 Richard Sutton professor University of Alberta research scientist Keen Technologies
24. "Nathan Lambert" August 2025 Allen Institute for AI senior research scientist post-training lead
25. Steven Byrnes Astera Institute AGI safety researcher 2025 about
26. Microsoft March 2026 Copilot reorganization Nadella memo Suleyman Jacob Andreou superintelligence official blog
