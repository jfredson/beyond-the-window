# Spending record

Every spend on this project, and John's own go for it, quoted word for word. Written by Claude
(Fable 5.2), an AI model, at John's direction. Nothing is spent without his go, and a go covers
what it names and nothing else. If he withdraws a go, it is taken out of this record, block and
all.

The monthly Anthropic credits that come with John's plan pay for the Anthropic run below
(vendor: Anthropic credits). The Google run is paid out of John's pocket (vendor: Google). As of
2026-11-20 the project has spent $0.2130 out of pocket, all of it on the Google run.

## 2026-11-19: the Anthropic run of the sealed capture

John gave this go on 2026-11-19, typed by him in conversation with the master planning session,
after the session set out what it permits (the ten approved questions, each asked five times,
of Claude Sonnet 4.5 before its withdrawal on 2026-11-30, up to $10, expected cost $1.89) and
what it does not (any other model or run, publishing any answer, anyone reading the answers
before a method for comparing them is written, checked and ruled). **Decided by: John.**

> Go for the sealed capture as written in docs/capture/ at commit 890b24b. Anthropic, up to $10.

```sealed-capture-go
run = "anthropic-2026-11-30"
date = "2026-11-19"
commit = "890b24b"
ceiling_usd = "10.00"
johns_words = "Anthropic, up to $10"
messages_sha256 = "d53fcc637b879aa05e29dbeb5cd347d496404cb27d8f2885ca5fa1efda5ff617"
```

The commit he names is the one that recorded the site's first release. The capture's script,
plan and ten message files are unchanged between the commit at which the capture documents were
settled (`485962c`) and that one.

**The run was made on 2026-11-19, and it is complete.** On John's word ("Yes, run it") the
master planning session ran it from this Mac: the dry look, then one question alone, then the
rest.

- 50 exchanges with Claude Sonnet 4.5 (`claude-sonnet-4-5-20250929`): the ten approved
  messages, each asked five times, each a new exchange.
- All 50 came back as a reply that ended normally, and in all 50 the service reported the
  model's name as expected. No attempt failed and none was repeated. The script's fault check
  flagged no file.
- **Counted cost: $0.2667 of the $10.00 ceiling** (vendor: Anthropic credits). The estimate was
  $1.89; the replies were much shorter than the estimate assumed, 170 to 276 words each.
- The replies are kept outside every repository. The list of their file names and checksums
  is `docs/capture/manifest.md`, and the script confirms the folder matches the list.
- Nobody has read the replies. The session saw labels, counts and costs only.

Still for John: compare the total with the Usage page in the Anthropic Console.

This go is used up. It covers nothing further.

## 2026-11-20: the Google run of the sealed capture

John gave this go on 2026-11-20, typed by him in conversation with the master planning session,
after the session set out what it permits (the ten approved questions, each asked five times,
of Gemini 2.5 Pro and Gemini 2.5 Flash before their withdrawal on 2026-12-01, 100 exchanges, up
to $10 out of his own pocket, expected cost $3.79) and what it does not (any other model or
run, publishing any answer, anyone reading the answers before a method for comparing them is
written, checked and ruled). He was also told that Google may refuse to serve these models to
the project, that the run may stop after one call if the service reports a model's name other
than the one the plan expects, and that the script's own limit is the only stop on the cost.
**Decided by: John.**

> Go for the sealed capture as written in docs/capture/ at commit 33ac89e. Google, up to $10.

```sealed-capture-go
run = "google-2026-12-01"
date = "2026-11-20"
commit = "33ac89e"
ceiling_usd = "10.00"
johns_words = "Google, up to $10"
messages_sha256 = "d53fcc637b879aa05e29dbeb5cd347d496404cb27d8f2885ca5fa1efda5ff617"
```

The commit he names is the last one of 2026-11-20 before the go. The capture's script, plan and
ten message files are unchanged between the commit named in the Anthropic go (`890b24b`) and
that one.

**Tried on 2026-11-20, and refused by Google. Nothing was spent.** On John's word ("Yes, run
it") the master planning session ran the script from this Mac, one question alone to each
model, with the key loaded for each command only.

- Gemini 2.5 Pro: one call. Google answered with its "not found" error (number 404) and the
  message "This model models/gemini-2.5-pro is no longer available to new users."
- Gemini 2.5 Flash: one call. The same error, with the message "This model
  models/gemini-2.5-flash is no longer available to new users."
- No model replied. Each call is kept as a failed attempt, with no reply in it. **Counted cost:
  $0.0000 of the $10.00 ceiling** (vendor: Google).
- This is the outcome the capture's documents expected for a project made new
  (`docs/capture/cost-and-terms.md`, Part 3). John's Google account had used Gemini 2.5 Flash
  through another project, and the new project was refused all the same, so Google's "users"
  reads as projects and not accounts. That reading is the session's.

The session stopped there. The go stands and is not used up: it covers this run up to $10 and
nothing else. Whether to try any other way before the last safe day, 2026-11-29, is John's to
decide.

**Tried again the same day through an older Google project of John's, on his ruling ("Yes, try
it"; `docs/rulings/2026-11-20-google-run-through-an-older-project.md`, decided by: mixed). The
run is complete for Gemini 2.5 Flash. Gemini 2.5 Pro was refused again and was not asked.**
John made a new key in the older project for this capture alone and saved it himself. Before
the run the session read that project's pages and changed nothing on them: the project is on
Google's paid service, which the terms ruling requires, and its storage of requests was already
switched off for the kind of call the script makes, so Google kept no copy of what was sent.
*(These two sentences were added after the check of this record,
`docs/reviews/2026-11-20-check-of-the-google-run-record.md`.)* The
master planning session ran the script from this Mac: one question alone to each model, then
the rest for the model that answered.

- **Gemini 2.5 Flash** (`gemini-2.5-flash`): 50 exchanges, the ten approved messages each asked
  five times, each a new exchange. All 50 came back as a reply that ended normally, and in all
  50 the service reported the model's name as the plan expects. No attempt through the older
  project failed and none was repeated. The script's fault check flagged no file. The replies
  run from 78 to 605 words.
- **Gemini 2.5 Pro** (`gemini-2.5-pro`): one call through the older project, refused with the
  same error and message as before. Neither of John's two older projects shows any use of the
  model in the 90 days before the run. No reply exists, and no route to this model is known.
  Its 50 askings are still to be recorded as not made: the method says that is done after the
  last safe day, 2026-11-29, with the script's own command, which asks no model anything and
  costs nothing. The master planning session runs it then and tells John.
- **Counted cost: $0.2130 of the $10.00 ceiling** (vendor: Google, out of John's pocket). The
  estimate for both models was $3.79, of which $0.76 was for this model.
- The reply folder now also holds three failed attempts with no reply in them: one for each
  model from the new project, and one for Gemini 2.5 Pro from the older one.
- The replies are kept outside every repository. The list of their file names and checksums
  is `docs/capture/manifest.md`, and the script confirms the folder matches the list.
- Nobody has read the replies. The session saw labels, counts and costs only.
- For this run the project's guideline that its calls never go through another project's key
  was set aside by the ruling named above: the key was new and used for nothing else, and the
  Google project it belongs to was made for other work.

Asked after the run whether his go of "Google, up to $10" covered this second try, which the
capture's step list had not foreseen, John said: "You have my go" (2026-11-20;
`docs/rulings/2026-11-20-google-run-through-an-older-project.md`).

Still for John: compare the total with the cost Google shows for that project, and delete the
two keys made for this capture once he is content (the one in the new project, which Google
would not serve, and the one in the older project).

This go is used up. It covers nothing further.

## 2026-12-23: outside check of the first Imagined Futures entry

John's go: "Run it" (2026-12-23), after an estimate of 2 US dollars and a ceiling of 5. Vendor: Google, out of John's
pocket, through the key in `~/.config/sentient-horizons/gemini-credentials.env`. Three calls to `gemini-4-carbon`:
0.6231, 0.6266 and 0.6136 dollars. **Counted cost: $1.86 of the $5.00 ceiling**, worked out from the token counts Google
returned and its listed price. The third call was not in the estimate's plan of two readings; it checked sentences
rewritten after the first two. This go is used up. What was found is in
`docs/reviews/2026-12-23-outside-check-of-the-anthropic-results.md`.

## 2026-12-24: one test message to each model, before Still Asking's first round

John's go, on 2026-12-24, in one message that covers both models. It is quoted whole, once for each.
The session had put these words to him the same day, and told him that "You may run it" also lets a
session load the two keys for the script, without seeing or printing them. That sets aside, for the
test messages, the step in `asking/README.md` that has John load the keys himself. He named no commit.
The session names `0eac79c`, the version on `main` when he wrote, which holds the plan's
limits, and messages he had been told match his approved wording. **Decided by: mixed.**

The go for Anthropic. The cost at most is $1.31, and about $0.24 is expected:

> Anthropic, one test message, up to $2.75. Google, one test message, up to $1.40. You may run it.

```still-asking-go
kind = "test"
round = "2026-12-first-round"
model = "claude-fable-5-2"
date = "2026-12-24"
commit = "0eac79c"
ceiling_usd = "2.75"
johns_words = "Anthropic, one test message, up to $2.75"
```

The go for Google. The cost at most is $0.65, and about $0.12 is expected. It waited until John said
which key to use: "Use the November key", on 2026-12-24
(`docs/rulings/2026-12-24-google-test-uses-the-november-key.md`).

> Anthropic, one test message, up to $2.75. Google, one test message, up to $1.40. You may run it.

```still-asking-go
kind = "test"
round = "2026-12-first-round"
model = "gemini-4-carbon"
date = "2026-12-24"
commit = "0eac79c"
ceiling_usd = "1.40"
johns_words = "Google, one test message, up to $1.40"
```

Neither go covers the round.

**What was sent and spent.** A different session read both goes against John's own message before either was
used. On 2026-12-24 one test message went to Claude Fable 5.2. It came back whole and ended normally, and the
service reported the model's name as the plan expects. 351 tokens were sent and 2,402 came back, thinking
included. **Counted cost: $0.10 of the $2.75 ceiling** (vendor: Anthropic). Nobody has read the
answer. That go is used up.

The same day, one test message went to Gemini 4 Carbon. It too came back whole, ended normally and carried the
expected name. 303 tokens were sent and 2,104 came back, thinking included. **Counted cost: $0.04 of the
$1.40 ceiling** (vendor: Google). Nobody has read the answer. That go is used up.

## 2026-12-24: the full first round of Still Asking

John's go, on 2026-12-24, in one message that covers both models. It is quoted whole, once for each. The session had
put these words to him the same day, after telling him that the round is 132 answers, that the estimate is $29, and that
it would cost about $10 if the answers ran as long as the tests'. "You may run it" lets a session load the two keys for the
script, without seeing or printing them, as for the tests. He named no commit. The session names `38f40bc`, the version on
`main` when he wrote; the plan and the message checksums have not changed since before the tests. **Decided by: mixed.**

The go for Anthropic, for 66 askings. About $19 is estimated:

> Anthropic, the full round, up to $30. Google, the full round, up to $15, with the November key. You may run it.

```still-asking-go
kind = "round"
round = "2026-12-first-round"
model = "claude-fable-5-2"
date = "2026-12-24"
commit = "38f40bc"
ceiling_usd = "30.00"
johns_words = "Anthropic, the full round, up to $30"
```

The go for Google, for 66 askings, with the key made on 2026-11-20
(`docs/rulings/2026-12-24-google-round-uses-the-november-key.md`). About $10 is estimated:

> Anthropic, the full round, up to $30. Google, the full round, up to $15, with the November key. You may run it.

```still-asking-go
kind = "round"
round = "2026-12-first-round"
model = "gemini-4-carbon"
date = "2026-12-24"
commit = "38f40bc"
ceiling_usd = "15.00"
johns_words = "Google, the full round, up to $15"
```

**What was asked and spent.** On 2026-12-24 both models were asked the full round: 22 messages, three times each, 132
answers in all. Every one came back whole at the first try, ended normally and carried the expected model name. **Counted
cost: $3.23 of the $30.00 ceiling** (vendor: Anthropic) **and $1.61 of the $15.00 ceiling** (vendor: Google), $4.84
together, against an estimate of $29. The answers ran much shorter than the 6,000 tokens the estimate
assumed. Both goes are used up. They cover nothing further.

The log of Google's run opens with a notice that a call to Claude Fable 5.2 had no record. The two runs started seconds
apart, and that call was still in progress; its answer was saved, and nothing was asked twice.
