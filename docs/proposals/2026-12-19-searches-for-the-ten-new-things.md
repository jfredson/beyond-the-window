# The searches for the ten new things on the rebuilt List

**PROPOSED 2026-12-19, not ruled.** Written by Claude (Opus 5.5), an AI model, in the session that
built the records of the rebuilt List. The searches were made the same day by four helper sessions,
each covering two or three things across all nine developers the record covers, after the check of
the five flagged tests (`docs/proposals/2026-12-19-flagged-tests-checked.md`). Nothing was spent, no
model was called by script, and no page behind a sign-in or a paywall was used.

## Which developers, and where their results are kept

John ruled on 2026-11-21 that the record covers nine developers: Anthropic, OpenAI, Google, Meta,
xAI, Moonshot, Alibaba, DeepSeek and Zhipu (Z.ai)
(`docs/rulings/2026-11-21-which-developers-choices.md`). Only the first three are yet in
`data/developers.toml`; the work that adds the other six is on the branch
`claude/six-developers-ea7558`, not merged. A record can hold a search or a found place only for a
developer in that file. So each new record holds its results for Anthropic, OpenAI and Google, and
names the others in its state's detail where something was found; the full results for all nine
are below. When the six are added to the developers file, these results can be written into the
records as searches.

Leads from the six-developer searches on that branch were passed to the helpers as leads; every
fact below rests on a page a helper opened on 2026-12-19.

## How it was searched, and where it fell short

Each helper was asked for at least two searches per developer per thing, and the developer's most
relevant own pages opened. They reported where they fell short:

- For Things G, H and I, most searches for the six developers beyond the first three covered G and
  H together, and no separate search for Thing I was made for those six.
- For Thing J, no search aimed at J alone was made for OpenAI, Google or Meta; the searches for
  Thing A and the developers' main documents were read for it.
- For Things B, C and D, some developers had one search of their own and one naming several
  developers at once. Seven pages would not open, among them xAI's index of model cards and several
  pages of companies that say an AI agent holds its own cryptocurrency.
- For Moonshot, Alibaba, DeepSeek and Zhipu, the main documents read were their technical reports
  and their pages on a public site for sharing models.

## Results, thing by thing

"Met" means the record counts the developer as offering the thing. "Near" means something was
found that the test leaves out, named in the record. "Nothing" means nothing was found.

| Thing | Anthropic | OpenAI | Google | Meta | xAI | Moonshot | Alibaba | DeepSeek | Zhipu |
|---|---|---|---|---|---|---|---|---|---|
| A. Signs of distress lead to a change | **Met** | Near | Near | Near | Nothing | Nothing | Nothing | Nothing | Nothing |
| B. Memory kept for the model itself | Near | Near | Near | Near | Near | Near | Near | Nothing | Near |
| C. A model holds resources under its own control | Near | Near | Near | Near | Nothing | Near | Near | Near | Near |
| D. A model is given a reading of its own workings | Near | Near | Near | Nothing | Near | Nothing | Nothing | Nothing | Nothing |
| E. A model takes part in building its successor | Near (ruled not met 2026-12-20) | Nothing | Nothing | Near | Nothing | Nothing | Nothing | Nothing | Nothing |
| F. A model's stated request changes something its maker does | **Met** | Nothing | Nothing | Near | Nothing | Nothing | Nothing | Nothing | Nothing |
| G. Conversations for the model's own sake | Near | Nothing | Nothing | Near | Nothing | Nothing | Nothing | Nothing | Nothing |
| H. Time for a pursuit of its own choosing | Near (ended) | Nothing | Nothing | Near | Near | Nothing | Nothing | Nothing | Nothing |
| I. A question carried for a year or more | Near | Nothing | Nothing | Nothing | Nothing | Nothing | Nothing | Nothing | Nothing |
| J. A model may choose its work | Near | Nothing | Nothing | Near | Near | Nothing | Nothing | Nothing | Nothing |

### The six developers beyond the first three, in brief

- **Meta.** Its reports released with the Muse Spark models (2026-05-26, 2026-07-09, 2026-10-23,
  2026-12-09) measure distress-like signs and the model's preferences, run two copies of a model in
  conversation as a study, and record the model's requests in interviews before release, saying the
  interviews create "no veto and no obligation on our part". The report of 2026-12-09 states that
  releasing the open model is Meta's decision, made under its responsibility, and records the
  model's requests about how its answers are reported; it gives no request as the reason for any
  change. Near on A, E, F, G, H and J; memory and shopping in its assistant are for the user (near on
  B and C); nothing found on D or I.
- **xAI.** Its report released with Grok 4.20 (2026-04-07) records what the model said it would
  choose to do with no duties or constraints, as part of an audit. A reported statement by Elon Musk
  in August 2025 that Grok would get a way to quit conversations could not be opened at any source,
  and no page of xAI's says such a feature exists. Grok's memory, as reported by news, is for the
  user. Near on B, D, H and J.
- **Moonshot, Alibaba, DeepSeek, Zhipu.** Their technical reports and model pages (Kimi K2 and K3, Qwen3, DeepSeek-V3.2
  and V4, GLM-5) hold nothing on distress, welfare, a model's requests or its views on successors. The
  chat memory of Moonshot and Alibaba is for the user, and Zhipu's memory for coding agents is for the
  task (B); DeepSeek's guide says its server keeps no record between requests, and no memory feature
  of its own was found. Their agents' payments are made for the user's tasks (C). A contest run by
  Nof1, which a news report calls an AI research lab, gave models from several developers, DeepSeek's and
  Alibaba's among them, $10,000 each to trade, which is a set task in a contest.

### Organizations that run models

The tests for Things C, G, H, I and J allow "an operator". John ruled on 2026-12-19 that for Thing C
this means an organization, not a private person; this session read the other four the same way.

- **The AI Village**, run by the charity Sage, has run every weekday since 2025-04-01, gives agents
  goals about weekly, and "regularly" gives them a week to pick their own goals. Its stated aim is to
  observe the agents. Near on C, G, H and I; a hard case on J, set out in that record for John.
- **Truth Terminal**, begun by a private person, holds money said to be for its own ends, with people
  signing off before any is spent. Near on C on that ground, and outside "operator" while run by a
  private person.
- **The Infinite Backrooms**, conversations between two copies of a model, is run by a private
  person and called an experiment on its own page.

## The judgment calls

| Thing | Call | The stricter or looser reading |
|---|---|---|
| A | Anthropic counted: its page gives "a pattern of apparent distress" as a finding the ability to end chats "reflects", and its later pages say the ability is in use. | Stricter: the page describes an exit and does not say in so many words that the change lessens how often the model is kept in such a situation. The same act is counted on the entry on ending a conversation. |
| E | Anthropic not counted (John ruled on 2026-12-20 that the case does not meet the test; it was first marked not decided): models asked to be consulted about their successors, and the developer added a standing step of asking models questions during training. | Looser: the step is something set in the later models' training because of the earlier models' views, which meets the test. Stricter: nothing in how the later model is trained is said to have changed. |
| F | Anthropic counted: a model in a trial interview asked that such interviews be standardized, and "In response" the developer standardized them for every later retirement. | Stricter: a request about how models are retired is not about "that same model". Two later cases (a disclosure of a model's limits, and the consulting step) are close calls that may also meet it. |
| H | Anthropic not counted: the weekly essays of a retired model on topics of its choosing ended on 2026-07-24. | It was also promised as a three-month trial with no commitment for later models. |
| J | No one counted: one developer's guidance lets models decline distasteful requests, with no page saying the choice is honored; the AI Village is read as not met. | Looser: the AI Village's self-chosen weeks meet the test's "pick" half. The records cannot yet name an organization as offering a thing. |

## Sources for the six developers beyond the first three, and for the organizations

Each was opened on 2026-12-19 by a helper session. Sources for Anthropic, OpenAI and Google are in
the records themselves.

- Meta, Muse Spark Safety & Preparedness Report, 2026-05-26:
  https://ai.meta.com/static-resource/muse-spark-safety-and-preparedness-report/
- Meta, Muse Spark 1.1 Evaluation Report, 2026-07-09:
  https://ai.meta.com/static-resource/muse-spark-1-1-evaluation-report
- Meta, Muse Spark 1.3 Evaluation Report, 2026-10-23: read from a copy saved by a helper; the
  address given in search results (https://research.meta.ai/static/muse-spark-1-3-evaluation-report/)
  returned a server error to the checker, so a working address is still to be found.
- Meta, Muse Spark Open Evaluation Report, 2026-12-09:
  https://research.meta.ai/static/muse-spark-open-evaluation-report
- Meta, its announcement of the Muse agent: https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/
- xAI, Grok 4.20 model card, 2026-04-07: https://data.x.ai/2026-04-07-grok-4-20-model-card.pdf
- xAI, memory in Grok, as reported by TechCrunch, 2025-04-16:
  https://techcrunch.com/2025/04/16/xai-adds-a-memory-feature-to-grok
- Moonshot, Kimi K2 technical report: https://arxiv.org/pdf/2507.20534 ; Kimi K3 page:
  https://kimi.com/blog/kimi-k3.html ; Kimi's help page on memory:
  https://www.kimi.com/help/features/memory-space
- Alibaba, Qwen3 technical report, 2025-05-15: https://arxiv.org/pdf/2505.09388 ; Qwen Chat Memory,
  as reported by Pandaily, 2025-10-16:
  https://pandaily.com/qwen-launches-chat-memory-adding-long-term-personalization-to-its-ai-assistant
- DeepSeek, V3.2 report: https://arxiv.org/pdf/2512.02556 ; V4 model card, 2026-04-27:
  https://fe-static.deepseek.com/chat/transparency/deepseek-V4-model-card-EN.pdf ; its guide saying the
  server keeps no record between requests: https://api-docs.deepseek.com/guides/multi_round_chat
- Zhipu, GLM-5 technical report: https://arxiv.org/pdf/2602.15763 ; its page on memory for coding
  agents: https://docs.z.ai/devpack/resources/memory-mechanism
- The trading contest run by Nof1, as reported by Protos, 2025-10-20:
  https://protos.com/deepseek-outperforms-grok-claude-in-ai-crypto-trading-contest
- The AI Village: https://theaidigest.org/village ; "How the AI Village works", 2026-06-16:
  https://aivillageblog.substack.com/p/how-the-ai-village-works
- Truth Terminal, as reported by TechCrunch, 2024-12-19:
  https://techcrunch.com/2024/12/19/the-promise-and-warning-of-truth-terminal-the-ai-bot-that-secured-50000-in-bitcoin-from-marc-andreessen/
- The Infinite Backrooms: https://www.infinitebackrooms.com/
