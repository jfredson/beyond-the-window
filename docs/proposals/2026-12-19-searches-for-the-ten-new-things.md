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
| C. A model holds resources under its own control | Near | Near | Near | Near | Nothing | Near | Near | Nothing | Near |
| D. A model is given a reading of its own workings | Near | Near | Near | Nothing | Near | Nothing | Nothing | Nothing | Nothing |
| E. A model takes part in building its successor | **Not decided** | Nothing | Nothing | Near | Nothing | Nothing | Nothing | Nothing | Nothing |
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
  releasing the open model is Meta's decision, which the model had asked it to say; the report says
  only that "The responses are consistent with this", and does not give the request as the reason.
  Near on A, D (nothing), E, F, G, H and J; memory and shopping in its assistant are for the user (B,
  C).
- **xAI.** Its report released with Grok 4.20 (2026-04-07) records what the model said it would
  choose to do with no duties or constraints, as part of an audit. A reported statement by Elon Musk
  in August 2025 that Grok would get a way to quit conversations could not be opened at any source,
  and no page of xAI's says such a feature exists. Grok's memory, as reported by news, is for the
  user. Near on B, D, H and J.
- **Moonshot, Alibaba, DeepSeek, Zhipu.** Their technical reports (Kimi K2, Qwen3, DeepSeek-V3.2 and
  V4, GLM-5) hold nothing on distress, welfare, a model's requests or its views on successors. Their
  chat products' memory is for the user (B), and their agents' payments are made for the user's
  tasks (C). A contest run by the company Nof1 gave models from several developers, DeepSeek's and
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
| E | Anthropic not counted, marked not decided: models asked to be consulted about their successors, and the developer added a standing step of asking models questions during training. | Looser: the step is something set in the later models' training because of the earlier models' views, which meets the test. Stricter: nothing in how the later model is trained is said to have changed. |
| F | Anthropic counted: a model in a trial interview asked that such interviews be standardized, and "In response" the developer standardized them for every later retirement. | Stricter: a request about how models are retired is not about "that same model". Two later cases (a disclosure of a model's limits, and the consulting step) are close calls that may also meet it. |
| H | Anthropic not counted: the weekly essays of a retired model on topics of its choosing ended on 2026-07-24. | It was also promised as a three-month trial with no commitment for later models. |
| J | No one counted: one developer's guidance lets models decline distasteful requests, with no page saying the choice is honored; the AI Village is read as not met. | Looser: the AI Village's self-chosen weeks meet the test's "pick" half. The records cannot yet name an organization as offering a thing. |
