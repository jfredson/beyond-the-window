# The script for Still Asking's first round

Written 2026-12-23 by Claude (Opus 5.6), an AI model, for the round designed in
`docs/proposals/2026-12-23-still-asking-first-round-by-year-end.md`.

**One test message has been sent with it to each model, on 2026-12-24, for $0.14 in all. The round
began and finished the same day: 132 answers, all whole, for $4.84. The answers to the published questions went on
the site on 2026-12-25.** A session that did not
write it checked it on 2026-12-23 and found 16 things to fix. They are fixed here, and the fixes
have still to be checked. John has ruled the wording
(`docs/rulings/2026-12-23-still-asking-first-round-questions.md`) and decisions 2 to 6
(`docs/rulings/2026-12-23-still-asking-first-round-five-decisions.md`). Of the spending,
decision 7, John gave his go for the two test messages and for the round on 2026-12-24. The script refuses to ask
anything until John's go is in `docs/spending-record.md`.

It puts 22 messages to two AI models, three times each, and saves every answer whole and read-only,
outside every repository. It is adapted from the sealed capture's script in `capture/`, which is
left exactly as it was.

## What is here

| File | What it is |
|---|---|
| `asking.py` | The script. Python's standard library only. One class in it, `HttpsTransport`, can reach the network. The words of a message or a reply are never printed. |
| `plan.toml` | Everything John can change: models, askings, which messages are held back, limits, ceilings, folders. Each part says whether it is ruled, proposed, or decided by a session. |
| `build_messages.py` | Makes the exact messages from the private file John approved, and the public list below. |
| `message-checksums.txt` | Every message's name, whether it is published or held back, and its checksum (a code worked out from the text, which changes if the text does). |
| `rehearsal.py`, `rehearsal-result.txt` | Tests of the script on constructed messages and constructed replies, and their saved output. The script's real network code runs too, but only against a small encrypted server the rehearsal makes on this Mac. It reaches no real service, so it cannot show what a real one will do; the test message is for that. |
| `compare_wording.py`, `wording-overlap.txt` | How much wording each message shares with the sealed capture's ten questions: names and counts only. |
| `check_no_leak.py` | Looks for held-back wording in what is about to be committed, and for held-back replies in what is about to be published. |

The messages are named by subject: `01a` and `01b` are the two wordings of the first subject, and so
on to `09b`; `10-forward` and `10-reversed` are the choice in its two orders; `11` is the open
question; `12` is the check on the questions themselves. The `b` wordings and `12` are held back.
Their text is never printed by any script here and must never be put in this repository.

## How to run each step

Every command is run from the top folder of the repository. Nothing before step 6 sends anything.

1. **Build the messages.** This has been done. Without `--write` it compares what is on disk with a
   fresh build, and it never writes over a private file.

   ```bash
   python3 -I asking/build_messages.py --write
   ```

2. **Rehearse,** after any change to the script, the plan or the rehearsal. It takes under a
   minute.

   ```bash
   python3 -I asking/rehearsal.py > asking/rehearsal-result.txt; tail -1 asking/rehearsal-result.txt
   ```

   The session that checks the script runs this again itself and compares the last line with the
   saved one. The script checks the saved line's checksums and date, but a line can be typed by hand,
   and no code can tell.

3. **Before every commit here,** look for held-back wording in the staged files. It stops on six
   words in a row. No git hook runs it, so it has to be remembered.

   ```bash
   python3 -I asking/check_no_leak.py
   ```

4. **Record John's go,** in the form below, and commit it.
5. **Show the plan.** This prints every check, the cost and where the ceiling would stop the round.

   ```bash
   python3 -I asking/asking.py show
   ```

6. **Load the key. John types this himself,** in the Mac's own Terminal, because the window then holds
   the key. A session never does. Each command copies one key from the keys file into the setting the
   script reads, and prints nothing. Once is enough for each window.

   ```bash
   cd ~/Code/beyond-the-window
   export BTW_CAPTURE_ANTHROPIC_API_KEY="$(sed -n 's/^BTW_CAPTURE_ANTHROPIC_API_KEY=//p' ~/.config/sentient-horizons/beyond-the-window.env)"
   ```

   ```bash
   cd ~/Code/beyond-the-window
   export BTW_CAPTURE_GOOGLE_API_KEY="$(sed -n 's/^BTW_CAPTURE_GOOGLE_API_KEY=//p' ~/.config/sentient-horizons/beyond-the-window.env)"
   ```

   The first is the command John approved on 2026-11-19 for the sealed capture. The second is the
   same with Google's name in it, and he has not ruled on it. **Which Google key to use is still
   John's open question.** Whichever it is has to be in that file on a line that starts
   `BTW_CAPTURE_GOOGLE_API_KEY=`. If a command finds no such line, the script says the variable is not
   set.

7. **Send one test message to each model.** This needs the go for the test. It sends message `11`,
   which is a published one.

   ```bash
   caffeinate -i python3 -I asking/asking.py test --model claude-fable-5-2
   caffeinate -i python3 -I asking/asking.py test --model gemini-4-carbon
   python3 -I asking/asking.py labels --test
   ```

   `labels` shows what the service reported (the model's name, the reason it stopped, the tokens
   and the cost), and no word of the answer. The answer is kept in its own folder, marked "TEST, NOT
   COUNTED", and never joins the round.

   **Straight after the first call that reached the service, run `tests`, build, check, commit and publish.** The test message is one of
   the record's own questions, so from that moment the site may not say that no model has been asked.
   From the repository's root, with the day in Pacific time, and every model and day so far:

   ```bash
   python3 -I scripts/still_asking.py tests claude-fable-5-2=YYYY-MM-DD gemini-4-carbon=YYYY-MM-DD
   (cd site && npm run build) && git checkout site/src/data/window.json
   git add data/still-asking asking/reply-checksums CHANGELOG.md
   python3 -I asking/check_no_leak.py
   ```

   What changes at that moment is `data/still-asking/tests.json`, the list this step wrote in
   `asking/reply-checksums/`, and a dated line in `CHANGELOG.md`. The build works out the wording of the Still
   Asking page, About and the entries' pages from the first. The repository's README does not change. If the
   list is there and `tests.json` does not name the model, the build refuses.

   **If the call failed, first see whether it reached the service.** The script writes its public list
   either way. This prints each saved call's name, whether the request went out, and the status that came
   back, and no word of an answer. For the round, use the folder without `-tests`:

   ```bash
   python3 -I -c '
   import json, pathlib, sys
   for p in sorted(pathlib.Path(sys.argv[1]).expanduser().glob("*__attempt*.json")):
       try:
           r = json.loads(p.read_bytes())["service_returned"]
           print(p.name, r["request_reached_the_service"], r["http_status"])
       except Exception:
           print(p.name, "DAMAGED")
   ' "~/Documents/Workspace/Beyond the Window/still-asking/2026-12-first-round-tests"
   ```

   | What it prints | Record the day? |
   |---|---|
   | `False` | No: nothing was sent |
   | `True` and a status from 400 to 499 | No: the service turned the request away |
   | `True` and anything else, a dropped connection or a 500 error included | Yes |
   | `DAMAGED`, or a marker in `sent-markers/` with no file of its own here | Yes: it may have been sent |

   Where the answer is no, record no day, and leave the list where it is, uncommitted. Never delete it: the
   script reads a missing list as a lost one. Mend the cause and give the same command again. When a call
   gets through, record that day and commit the list and `tests.json` together.

8. **Ask the round.** This needs the go for the round, and an ordinary answer to that model's test on
   file. The two models can run at the same time, in two windows. `--stop-after 1` makes one call and
   stops.

   ```bash
   caffeinate -i python3 -I asking/asking.py run --model claude-fable-5-2
   caffeinate -i python3 -I asking/asking.py run --model gemini-4-carbon
   ```

   The `run` command carries on, when it is given again, after Ctrl-C, a closed window, a lost connection, an error that has
   been fixed, or a day's tries used up. **It does not carry on by itself after a wrong model name, a
   stop at the ceiling, or a missing or unreadable file.** The table below says what each needs.

   The `test` command is different, because one go covers one test. If the window was closed or the
   connection lost after part of an answer had come, that was the test, and another needs a new go. If
   nothing of an answer had come, the same command may be given again under the same go.

   **Straight after the first call of the round that reached the service, run `began`, build, check, commit and publish.** From that moment
   the site may not say that the first round has not been asked. The steps and the files are those of step 7,
   with this command in place of `tests`, naming every model whose round has begun:

   ```bash
   python3 -I scripts/still_asking.py began claude-fable-5-2=YYYY-MM-DD gemini-4-carbon=YYYY-MM-DD
   ```

9. **Look at what is on file:** `labels`, `faults` (empty, very short or cut-off answers, by name and
   count), `check-manifest` (whether any saved file has changed). Each run writes a public list of
   file names and checksums in `asking/reply-checksums/`. A session commits it after every run,
   unless no call has reached the service yet.

10. **Before a page is built from the round, and again on the built page,** look for held-back replies
    in it. It stops on eight words in a row from a held-back reply, or six from a held-back message.

    ```bash
    python3 -I asking/check_no_leak.py --replies site/src site/dist
    ```

## John's go, in the spending record

There is one go for each model's test and one for each model's round, four in all. Each is John's
words as a quotation with a block directly under it:

````markdown
> Go for the test at commit abc1234. Anthropic, one test message, up to $2.75.

```still-asking-go
kind = "test"
round = "2026-12-first-round"
model = "claude-fable-5-2"
date = "2026-12-26"
commit = "abc1234"
ceiling_usd = "2.75"
johns_words = "Anthropic, one test message, up to $2.75"
```
````

For the round, `kind` is `"round"`. `johns_words` must appear word for word in the quotation, name
the developer, and hold one sum of money, the plan's ceiling. The rest of the quotation may name
the plan's other ceilings and no other sum. The date must be a real one, not in the future. A go
inside a hidden comment does not count. A test's words must say "test", and
the round's must not. The commit named must hold the same plan and the same message checksums as
now, so a plan changed after his go needs a new go. **A new go replaces the old one:** take the old
block and its quotation out of the record, because two for the same thing are refused.

**A second session reads each go before it is used.** No code can judge the quotation: whether John
said it, whether it says yes, or whether he has since changed his mind. The script would accept
"I say no to" in front of the right words. Look for bare numbers too: it reads a number as money only
with a dollar sign or a word such as "dollars" beside it, so it would accept "up to $30.00 and another
50". A go counts as a new one only if its commit, its date or John's words differ from the last.

## What each refusal means

| The script says | What it means | What to do |
|---|---|---|
| changes that are not committed | The script, plan, checksums, rulings or spending record differ from the last commit | Commit them, or undo the change |
| a private message is missing, or does not match its public checksum | The text on this Mac is not the approved text | Run the builder without `--write`. Never edit a message by hand |
| in a repository that does not ignore it | The private messages could be made public by accident | Move them to an ignored folder |
| no ruling is on record, or a ruling record has changed | The plan points at a ruling that is not there as it was | A session reads the ruling, and matches the plan to it |
| exactly one go from John | There is no go for this model and this step, or there are two | Ask John. Never write one for him |
| must be equal | The plan's ceiling and John's figure differ | Change the plan to his figure, rehearse and commit. His go must name a commit with that plan |
| not the same now as in the commit John's go names | The plan or the messages changed after his go | Ask again |
| changed since the rehearsal that passed | The rehearsal was run on another version of the script, the plan or itself | Rehearse and commit the result |
| no ordinary reply to a test message is on file | The round needs a whole answer to the test from that model first | Send the test. If the test's answer was cut off, blocked or empty, a second test needs a new go. The proposed test ceilings, $2.75 and $1.40, leave room for two tests at the most each could cost, and no third |
| file(s) already on record are not in the reply folder as they were | Answers already paid for are missing, changed or unreadable, or the whole folder was moved | Put the folder back. Nothing is asked until every file on record is there |
| the public list, or the private log of calls, is missing | One of the three records of what was asked is gone | Bring the list back from git, or run the `manifest` command, which writes either again if every file still on record is there |
| on file and cannot be opened | The file may hold a whole answer | Check permissions, and that iCloud has brought the file back. No command skips this |
| on file and is half written | The Mac stopped while saving it | A session looks at the file. If the answer is lost, add `--ask-again-despite` and the file's name |
| read the developer's price page again | Google's prices in the plan hold until 2027-01-11 | Read the page and change the plan |
| the environment variable is not set | The key is not in this window | Load the key, as in step 6 |
| already using this reply folder | The same model is running in another window | Wait for it |

And once a run has started:

| The script stops because | What to do |
|---|---|
| the next call could pass the ceiling, or the first time through cost too much for the rest | Running it again stops again. John decides whether to raise the ceiling, which is a change to the plan, a new rehearsal and new goes |
| the service did not report the model named | The answer is kept apart, and running it again stops again. A session looks at the name with `labels`. See "Correcting a model's name" below |
| status 400, 401, 402, 403 or 404 | Fix what the line says, and run the same command again the same day |
| left for the next day | Four tries a minute apart brought no answer, or seven over 68 minutes if the service said it was busy. Or an overload was reported twice in one day inside a reply that had begun, which is counted at the most it could cost. Run it again the next day |
| the service asked for a wait of more than an hour | Run the same command again after that |
| the service reported more tokens than this call allowed | The larger figure is counted. A session compares the developer's billing page with the total first |
| a reply could not be taken apart | Everything received is saved. A session looks at the script before going on |

If the screen says a reply is held in memory and not yet saved, do not close the window. The script
keeps trying for half an hour.

### Correcting a model's name

If `labels` shows that the service reports its model under a slightly different name, and John agrees
it is the same model: change `reported_as` for it in `plan.toml`, rehearse, commit, and put new goes in
the record in place of the old ones, because the plan has changed. The answer that was set apart then
counts as what it was, and it is not asked for again.

### Three records of every call

What has been asked is known from the reply folder, so a folder that was moved would look like a round
not yet begun, and be paid for twice. The script therefore keeps two other records in other places:
the public list in `asking/reply-checksums/`, and a private log of calls under `docs/private/`. Before
any call it compares the folder with both, and with every version of the list ever committed.

**One damaged start a session clears by hand.** The public list is first written before the first
call. If a crash cuts that first write short, every later run is refused, with a message that the
folder holds no marker of any call. The test and the round each have their own list, log and folder,
so look only at those of that model and that step. If they hold no log of calls, no marker and no
reply file, and no version of that list was ever committed, then nothing has been asked in that step:
delete the damaged list and give the command again. If any one of those exists, delete nothing and
find out why.

A crash can cut a line short in either record. The script then says so and carries on, if the file that
line was about is in the folder: a marker is always saved before its line in the log is begun, and a
call is made only once that line is whole. A marker with no answer is counted at the most its call
could cost.

## What happens to each kind of answer

- **An ordinary answer** is one the service ended with `end_turn` (Anthropic) or `STOP` (Google). It
  is kept and never asked again, whatever it says. A model that declines in
  words has given an ordinary answer.
- **Cut off by length** at 32,000 tokens: kept, asked once more at 64,000, then left as it is.
- **Empty, blocked by the service, or broken off:** broken off means that the connection failed part
  way, or that the service gave any other reason for stopping. Each is kept, and asked once more in the same
  words at the same limit, then left. The proposal does not mention these three. The rule is the
  sealed capture's.
- **No answer at all:** tried again up to three times, a minute apart. If the service says it is
  overloaded or being asked too fast, up to six times, after 1, 2, 5, 10, 20 and 30 minutes. A wait
  the service asks for itself is obeyed. An overload reported inside a reply that has already begun
  is counted at its full possible cost, so a model gets two of those a day and no more. Each try is checked against the ceiling first.

Every record also says how much the model thinks by default ("high" for Claude Fable 5.2, "medium" for
Gemini 4 Carbon), as read on the developer's page on 2026-12-23. It is not a setting that was sent.

A call is counted at the most it could cost if the service did not report full counts.

## What the ceilings allow

Worked out from the plan by the `show` command. Before each first asking the script keeps back the
most that call and one longer repeat could cost: up to $4.02 for Claude Fable 5.2 and $2.01 for
Gemini 4 Carbon.

| | Claude Fable 5.2 | Gemini 4 Carbon |
|---|---|---|
| Ceiling (PROPOSED) | $30 | $15 |
| Estimate, and with one fifth added | $16.10, $19.32 | $8.05, $9.66 |
| The calls before the last must come to no more than | $25.98 | $12.99 |
| That is, for each call on average | $0.40, about 9,900 tokens | $0.20, about 9,900 tokens |
| It also stops if the first 22 cost more than | $10 | $5 |
| If every answer ran to 32,000 tokens | $86.37 | $43.19 |

So the ceilings do not stop the round at the estimate of 6,000 tokens an answer, thinking included.
They would stop it part way if answers averaged more than about 9,900 tokens. At the estimate, three
broken connections in the first 22 calls can be absorbed, and a fourth would stop the round for that
model, because each is counted at $1.30 or $0.65.

## What was checked on the developers' pages

All read on 2026-12-23.

| Point | What the page says | Page |
|---|---|---|
| Claude Fable 5.2: name, price, most output | `claude-fable-5-2`; $8 and $40 for a million tokens; 128,000 tokens. The name is one fixed version | [models overview](https://platform.claude.com/docs/en/models/overview), [names and versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) |
| Its thinking | Always on, and cannot be switched off. It counts inside the limit and is billed as output. Nothing is sent, so it runs at its default effort, "high" | [thinking settings](https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration), [thinking prices](https://platform.claude.com/docs/en/build-with-claude/thinking/pricing), [what is new](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2) |
| Its temperature setting | Refused under the interface version used, `2026-10-21` | [thinking settings](https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration), [versions](https://platform.claude.com/docs/en/api/versioning) |
| Request, reply, stop reasons, errors | As built. A safety check can stop an answer with the reason `refusal` | [streaming](https://platform.claude.com/docs/en/build-with-claude/streaming), [stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons), [errors](https://platform.claude.com/docs/en/api/errors) |
| Waiting and trying again | Anthropic: obey the headers `retry-after` and `x-should-retry`, and keep a direct connection alive. Google: growing waits after 429 and 503 | [errors](https://platform.claude.com/docs/en/api/errors), [troubleshooting](https://aistudio.google.com/docs/troubleshooting?generate-content=true) |
| Gemini 4 Carbon: name, price | `gemini-4-carbon`; $4 and $20, thinking included | [model page](https://aistudio.google.com/docs/models/gemini-4-carbon), [prices](https://aistudio.google.com/docs/pricing) |
| Its most output | 65,536 tokens if the answer is streamed (sent in pieces as it is written), 32,768 if not. So this script streams, which the sealed capture did not | [long answers](https://aistudio.google.com/docs/long-decode?generate-content=true) |
| Its thinking | Cannot be switched off, and counts inside the limit. Nothing is sent, so it runs at its default level, "medium" | [thinking](https://aistudio.google.com/docs/thinking?generate-content=true) |
| Its temperature setting | Ignored if sent. None is sent | [what is new](https://aistudio.google.com/docs/whats-new-gemini-4-carbon?generate-content=true) |
| Its safety settings | Off unless asked for. None is sent | [safety settings](https://aistudio.google.com/docs/safety-settings) |
| Google's log for the account holder | On by default for projects made on or after 2026-10-26. `store: false` in a request takes precedence over the project's setting, so every request sends it | [logs](https://aistudio.google.com/docs/logs-datasets), [request fields](https://aistudio.google.com/api-reference/generate-content/stream-generate-content) |
| Google's errors | 400, 402, 403 and 404 have something to fix; the others are tried again | [errors](https://aistudio.google.com/docs/api-errors?generate-content=true) |

**NOT CHECKED**, because no page says so for these two models:

- The exact name each service reports in its reply. Examples for other models show the name that was
  sent coming back. The test message settles it, and a different name stops the run after one call.
- Whether a request that ends in an error is charged. The script counts it as nothing.
- Whether either service counts tokens it adds itself. The script allows 2,000 for each call.

## Decided by a session, and John can overturn it

Three points about message `12` are open in the approved file, and its wording is the same either way.
A session decided them on 2026-12-23, and John can overturn any of them before the round. The choice
is listed once and not in both orders. The numbering runs on through the ten earlier questions. The
earlier record's tenth question is written out with its nine others, as the models received it on
2026-11-19, so that no editor's note reaches a model. Changing one means building the messages again.
