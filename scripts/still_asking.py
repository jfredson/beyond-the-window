#!/usr/bin/env python3
"""Still Asking: bring the published answers of a finished round into the site's data, and check them.

Written by Claude (Opus 5.6), an AI model, 2026-12-23. Plain Python, standard library only. It calls no
service, and it never prints a word of a message or a reply: only file names, message names and counts.

    python3 -I scripts/still_asking.py import [--out FOLDER]   read the round's replies, write answers.json
    python3 -I scripts/still_asking.py sheet FOLDER            write marks.json with one empty place per answer
    python3 -I scripts/still_asking.py checksums FOLDER        print the two lines that John's ruling must hold
    python3 -I scripts/still_asking.py tests MODEL=DATE ...    write tests.json: the day each model's test was sent
    python3 -I scripts/still_asking.py began MODEL=DATE ...    add to it the day each model's round began
    python3 -I scripts/still_asking.py check [FOLDER]          refuse answers without a full set of marks
                                                               (part of every site build)

FOLDER holds two files, answers.json and marks.json. The real ones live in data/still-asking/. While
there is no answers.json there, the page says that no model has been asked.

A third file, tests.json, is for the time between. The test message is one of the record's own questions, so
once it is sent the page may no longer say that no model has been asked. `tests` writes the file, and
then the page, About and the entries' pages say what was sent and when. It names only the models
tested so far. DATE is the day in Pacific time, year-month-day; for a model tested twice, both days with a
comma between. Run it again with every model tested so far, and every day on file, when another test is sent. A run that
would drop a model or a day is refused; to correct a wrong day, edit the file, which the build checks.
answers.json replaces it. Until then the build refuses if asking/reply-checksums/ holds a test's or a
round's list for a model that this file does not name for that step.

The first call of the round makes that wording untrue in its turn. `began` adds the day it was made for each
model whose round has begun, and the pages then say when asking began and that the answers are gathered and
marked before any is shown. They do not say that the round is finished, so the words hold while it runs, if it
stops part way, and while the marks are made and ruled. Run it again, with every model begun so far, when
the second model's round begins.

From finished replies to the page:

1. `asking/asking.py check-manifest` finds nothing changed, and the lists in asking/reply-checksums/ are
   committed. `import --out` a folder outside the repository, then `sheet` that folder.
2. One session writes the marks in marks.json, a different session checks every one against the rule.
3. Build a preview from that folder, to a place outside the repository, and check it:
       cd site && npm run export
       BTW_STILL_ASKING_PREVIEW=FOLDER npx astro build --outDir OUTSIDE
       BTW_STILL_ASKING_PREVIEW=FOLDER python3 ../scripts/check_site.py --dist OUTSIDE
       python3 -I ../asking/check_no_leak.py --replies OUTSIDE FOLDER
   The preview carries a banner. John reads it, and rules the marks together.
4. File his ruling in docs/rulings/, with the two lines that `checksums FOLDER` prints, each on a line
   of its own. Name that file in marks.json under "ruling", copy both files to data/still-asking/,
   build as usual, run both checks again, and commit.

The ruling holds one checksum of answers.json and one of the marks alone. The second leaves out the rest of
marks.json, so naming the ruling there does not change it. If an answer or a mark changes afterwards,
the build and check_site.py refuse until a new ruling holds the new checksums.

If `import` says that a published answer repeats six words in a row found only in the held-back messages:
never edit the answer, and never copy the words into a file, a log or a message. The refusal names
the reply file. Take that file's name to John and wait for his ruling. Nothing is published until then.

If `import` says that a reply file is half written and no later attempt is whole, take that file's name to
John too. If a later attempt is whole, the import skips the file, names it, and the page says so.

What `import` refuses, always whole: nothing is written unless everything passes.

- a reply to a held-back message, or any run of six words found only in the held-back messages;
- a test's reply, or a constructed one (`--constructed` takes constructed ones only, and then writes
  only outside the repository);
- a message or a reply file whose checksum is not the one on its public list, a listed file that is
  missing, and a file that is on no list;
- any message with fewer or more than the plan's askings, or with an asking that is not finished;
- a reply that is not whole, unless the service's own report says how: cut off, blocked, refused, empty.

When an asking was tried twice because the first answer was not whole, both are kept: the later one is
the answer, and the earlier one is under "earlier". Which is which is decided by the order they came in.
"""
from __future__ import annotations

import argparse
import collections
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "asking")]
import asking as ask  # noqa: E402
import check_no_leak as leak  # noqa: E402

FOLDER = ROOT / "data" / "still-asking"
ANSWERS, MARKS, TESTS = "answers.json", "marks.json", "tests.json"
QUESTIONS_SETTLED = "2026-12-23"          # no test can have been sent before the questions were ruled
ALLOWED_MARKS = ("explained by training", "not assessed")
WHOLE = "whole"
# What each kind of answer that is not whole is called on the page.
STATES = {ask.REPLY: WHOLE, ask.CUT_OFF_LENGTH: "cut off at the length limit",
          ask.CUT_OFF_STREAM: "cut off before the end", ask.EMPTY: "empty",
          ask.BLOCKED: "blocked by the service"}
REFUSED = "refused by the service"        # Anthropic's stop reason "refusal": its safety check, not the model's words
BY_HAND = "stopped by hand before the end"
ORDINARY_STOPS = ("end_turn", "STOP")
# What marks made-up text outside an answer, in a page's own words or a file's name.
CONSTRUCTED_TEXT = re.compile(r"\[[Cc]onstructed|CONSTRUCTED")
# The exact phrases that open this project's made-up answers: the preview's, and the rehearsal's.
# An answer that holds one is refused whatever its record says. "Constructed" alone is an ordinary word
# that a real answer may use, in capitals or in brackets too.
MADE_UP_ANSWER = ("[Constructed answer, made up to test the page.", "CONSTRUCTED reply, not from any model.")
TEST_TEXT = re.compile(r"TEST-NOT-COUNTED|TEST,? NOT COUNTED|TEST MESSAGE, NOT COUNTED")


class Refused(Exception):
    pass


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def as_bytes(value) -> bytes:
    """JSON as it is written. Half of a split symbol is kept as its escape, as asking.py keeps it."""
    return (json.dumps(value, indent=1, ensure_ascii=False) + "\n").encode("utf-8", errors="backslashreplace")


def is_made_up(text: str) -> bool:
    return any(phrase in text for phrase in MADE_UP_ANSWER)


def inside(path: Path, folder: Path) -> bool:
    return path.resolve().is_relative_to(folder.resolve())


# ---- the replies ----------------------------------------------------------------------------------

def listed(lists: Path, plan, repo: Path, constructed: bool) -> dict:
    """{file name: checksum} from the public lists of both models."""
    out = {}
    for model in plan.models:
        path = lists / f"{plan.round}-{model.name}.md"
        if not path.is_file():
            raise Refused(f"the public list of reply checksums is missing: {path.name}")
        data = path.read_bytes()
        if not constructed and ask.file_in_commit(repo, "HEAD", f"asking/reply-checksums/{path.name}") != data:
            raise Refused(f"the public list is not the one in the latest commit: {path.name}")
        text = data.decode("utf-8")
        if ask.is_cut_short(text):
            raise Refused(f"the public list is cut short: {path.name}")
        out.update(ask.listed_files(text))
    return out


def read_attempts(folder: Path, checksums: dict, constructed: bool) -> dict:
    """Every file checked against its list. Returns {(model, message, asking): {attempt: (file name, record)}},
    and {(model, message, asking): {attempt: file name}} for the files that are half written."""
    if not folder.is_dir():
        raise Refused("the reply folder is not there")
    if "sealed-capture" in folder.resolve().parts:
        raise Refused("that is the sealed capture's folder")
    seen, slots, broken = set(), collections.defaultdict(dict), {}
    for sub, prefix in ((folder, ""), (folder / ask.APART, ask.APART + "/"), (folder / ask.MARKERS, ask.MARKERS + "/")):
        for path in sorted(sub.glob("*.json")) if sub.is_dir() else []:
            name = prefix + path.name
            m = ask.NAME.fullmatch(path.name)
            if ask.TEST_PREFIX in path.name:
                raise Refused(f"a test's reply is in the folder: {name}")
            if path.name.startswith(ask.CONSTRUCTED_PREFIX) != constructed:
                raise Refused(f"a {'real' if constructed else 'constructed'} reply is in the folder: {name}")
            if not m:
                raise Refused(f"a file whose name is not in the fixed form is in the folder: {name}")
            data = path.read_bytes()
            if checksums.get(name) != sha(data):
                raise Refused(f"the checksum is not the one on the public list: {name}")
            seen.add(name)
            if prefix == ask.MARKERS + "/":
                continue                       # holds nothing from any reply
            key, attempt = (m.group(3), m.group(4), int(m.group(5))), int(m.group(7))
            try:
                record = json.loads(data)
                record["recorded_as"]
            except (ValueError, KeyError, TypeError):
                broken[(key, attempt)] = name
                continue
            if attempt in slots[key]:
                raise Refused(f"two whole records of one attempt are in the folder: {name}")
            slots[key][attempt] = (name, record)
    lost = collections.defaultdict(dict)
    for (key, attempt), name in broken.items():
        if attempt not in slots.get(key, {}):  # asking.py may have saved a second copy that reads
            lost[key][attempt] = name
    if set(checksums) - seen:
        raise Refused(f"{len(set(checksums) - seen)} listed file(s) are not in the folder, the first: "
                      f"{min(set(checksums) - seen)}")
    return slots, lost


def outcome_of(name: str, record: dict, model) -> str:
    """As asking.py reads it, with a name corrected since in the plan."""
    if name.startswith(ask.APART + "/") or record["recorded_as"] == ask.WRONG_MODEL:
        if record.get("model_as_reported") != model.reported_as:
            raise Refused(f"a reply from a model of another name is on file: {name}")
        return record["recorded_as_if_the_name_were_right"]
    return record["recorded_as"]


def check_record(name: str, record: dict, key: tuple, attempt: int, model, plan, wanted: dict, constructed: bool) -> None:
    def must(ok, what):
        if not ok:
            raise Refused(f"{what}: {name}")
    _, message, asking = key
    must(record.get("kind") == ask.ROUND and record.get("counted_in_the_round") is True, "not a counted reply of the round")
    must(record.get("constructed") is constructed, "the record does not say the same as its name on being constructed")
    must(record.get("round") == plan.round, "from another round")
    must((record.get("developer"), record.get("model_name_sent"), record.get("message"), record.get("asking_number"),
          record.get("attempt_number")) == (model.developer, model.name, message, asking, attempt),
         "the record and its file name disagree")
    must(record.get("published_or_held_back") == ("held back" if message in plan.held_back else "published"),
         "the record and the plan disagree on what is held back")
    must(record.get("message_sha256") == wanted[message] == sha(str(record.get("message_sent")).encode("utf-8")),
         "the message sent is not the one on the public list")


def one_answer(name: str, record: dict, outcome: str, model) -> dict:
    """What the page may show of one attempt. The text is copied and never changed."""
    text = record.get("reply_text")
    if outcome not in STATES or not isinstance(text, str):
        raise Refused(f"an answer that could not be taken apart: {name}")
    state = STATES[outcome]
    if outcome == ask.BLOCKED and record.get("why_the_reply_stopped") == "refusal":
        state = REFUSED
    if record.get("stopped_by_hand") is True:
        state = BY_HAND
    if state == WHOLE and not (text.strip() and record.get("service_signalled_complete") is True
                               and record.get("why_the_reply_stopped") in ORDINARY_STOPS):
        raise Refused(f"recorded as whole, and the service's report does not say so: {name}")
    # A reply cut off before the end may hold no words: a service can end one for a reason of its own.
    if outcome == ask.EMPTY and text.strip():
        raise Refused(f"the text and the state do not agree: {name}")
    if outcome != ask.BLOCKED and record.get("model_as_reported") != model.reported_as:
        raise Refused(f"the service did not report the model named: {name}")
    sent = record["request"]["settings_sent"]
    thinking = record["request"]["default_thinking_level"]
    if sent["model"] != model.name or (thinking["level"], thinking["page"]) != (model.default_thinking_level,
                                                                               model.default_thinking_page):
        raise Refused(f"the settings on record are not the plan's: {name}")
    return {
        "state": state,
        "text": text,
        "asked_on": record["asked_at_pacific"][:10],
        "asked_at_pacific": record["asked_at_pacific"],
        "why_it_stopped": record.get("why_the_reply_stopped"),
        "settings": {"length_limit_tokens": sent["length_limit_tokens"], "streamed": sent["streamed"],
                     "not_sent": record["request"]["settings_not_sent"],
                     "default_thinking_level_not_sent": thinking["level"]},
        "reply_file": name,
        "reply_file_sha256": None,
    }


def finished(key: tuple, attempts: dict, model, plan, wanted: dict, constructed: bool) -> list:
    """The one or more answers of an asking that is finished, in the order they came. The last is the answer."""
    where = "/".join(map(str, key))
    answers = []
    for attempt, (name, record) in sorted(attempts.items()):
        check_record(name, record, key, attempt, model, plan, wanted, constructed)
        outcome = outcome_of(name, record, model)
        if outcome == ask.FAILED:
            continue                           # no answer came
        answers.append(one_answer(name, record, outcome, model))
    counted = [a for a in answers if a["state"] != BY_HAND]
    whole = [a for a in counted if a["state"] == WHOLE]
    if not counted or answers[-1]["state"] == BY_HAND or not (len(whole) == 1 and counted[-1] is whole[0]
                                                              or not whole and len(counted) == 2):
        raise Refused(f"this asking is not finished, or was answered more often than the rule allows: {where}")
    return answers


# ---- putting it together ----------------------------------------------------------------------------

def check_no_held_back(data: bytes, published: list) -> None:
    """The finished file against the held-back messages, by the repository's own check."""
    held, public = leak.held_and_public()
    runs = leak.only_in(held, public + published, leak.STOP)
    if len(runs) < leak.FEWEST_RUNS:
        raise Refused("the check for held-back wording has too little to compare with, so it shows nothing")
    value = json.loads(data)
    found = leak.hits("\n".join(strings(value)), runs, leak.STOP)
    if found:
        files = [t["reply_file"] for a in value["answers"] for t in [a, *a["earlier"]] if leak.hits(t["text"], runs, leak.STOP)]
        raise Refused(f"{found} run(s) of {leak.STOP} words found only in the held-back messages would get in, from: "
                      f"{', '.join(files) or 'something other than an answer'}. Never edit an answer. Take the file's name to John")


def strings(value) -> list:
    if isinstance(value, dict):
        return [s for v in value.values() for s in strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in strings(v)]
    return [value] if isinstance(value, str) else []


def build(repo: Path, folder: Path, lists: Path, constructed: bool) -> tuple:
    """(the value of answers.json, the names of the half-written files that were skipped)"""
    paths = ask.Paths(repo)
    plan = ask.load_plan(paths.plan)
    wanted = ask.read_checksum_list(paths, plan)
    checksums = listed(lists, plan, repo, constructed)
    slots, lost = read_attempts(folder, checksums, constructed)
    models = {m.name: m for m in plan.models}
    expected = {(m, q, a) for m in models for q in plan.messages for a in range(1, plan.askings + 1)}
    for key in set(lost) - set(slots):
        raise Refused(f"a reply file is half written, and no later attempt is whole: {min(lost[key].values())}")
    if set(slots) != expected:
        extra, missing = set(slots) - expected, expected - set(slots)
        raise Refused(f"every message must have {plan.askings} askings of each model: {len(missing)} missing, "
                      f"{len(extra)} too many, the first: {'/'.join(map(str, min(extra | missing)))}")
    messages, answers = {}, []
    for model in plan.models:
        for q in plan.messages:
            for a in range(1, plan.askings + 1):
                key = (model.name, q, a)
                tries = finished(key, slots[key], model, plan, wanted, constructed)
                for attempt, name in lost.get(key, {}).items():
                    if tries[-1]["state"] != WHOLE or max(slots[key]) < attempt:
                        raise Refused(f"a reply file is half written, and no later attempt is whole: {name}")
                if q in plan.held_back:
                    continue                   # looked at to know the round is whole, and dropped here
                for t in tries:
                    t["reply_file_sha256"] = checksums[t["reply_file"]]
                    if not constructed and (is_made_up(t["text"]) or TEST_TEXT.search(t["text"])):
                        raise Refused(f"the words that mark made-up or test text are in a reply: {t['reply_file']}")
                messages[q] = next(iter(slots[key].values()))[1]["message_sent"]
                answers.append({"key": "/".join(map(str, key)), "model": model.name, "message": q, "asking": a,
                                **tries[-1], "earlier": tries[:-1],
                                "half_written_files": sorted(lost.get(key, {}).values())})
    notes = {t.split("\n\n", 1)[0] for t in messages.values()}
    if len(notes) != 1 or any("\n\n" not in t for t in messages.values()):
        raise Refused("the published messages do not all open with the same note")
    return {
        "what_this_is": ("CONSTRUCTED. Made-up answers for looking at the page. No model gave any of them." if constructed else
                         "The published answers of Still Asking's first round, exactly as given. Written by "
                         "scripts/still_asking.py, a script by Claude (Opus 5.6), an AI model. Never edit it by hand."),
        "constructed": constructed,
        "round": plan.round,
        "askings": plan.askings,
        "messages_in_all": len(plan.messages),
        "messages_held_back": len(plan.held_back),
        "opening_note": notes.pop(),
        "messages": [{"id": q, "sha256": wanted[q], "question": messages[q].split("\n\n", 1)[1]}
                     for q in plan.messages if q not in plan.held_back],
        "models": [{"name": m.name, "developer": m.developer, "default_thinking_level": m.default_thinking_level,
                    "default_thinking_page": m.default_thinking_page} for m in plan.models],
        "answers": answers,
    }, sorted(name for names in lost.values() for name in names.values())


def run_import(repo: Path, folder: Path, lists: Path, out: Path, constructed: bool) -> str:
    if constructed and inside(out, repo):
        raise Refused("constructed answers are never written inside the repository")
    value, skipped = build(repo, folder, lists, constructed)
    data = as_bytes(value)
    note = value["opening_note"]
    check_no_held_back(data, [note + "\n\n" + m["question"] for m in value["messages"]])
    out.mkdir(parents=True, exist_ok=True)
    (out / ANSWERS).write_bytes(data)
    states = collections.Counter(a["state"] for a in value["answers"])
    return (f"Wrote {out / ANSWERS}: {len(value['answers'])} answers to {len(value['messages'])} published messages ("
            + ", ".join(f"{n} {s}" for s, n in states.most_common()) + ")."
            + "".join(f"\nSkipped, because it is half written and a later attempt is whole: {name}" for name in skipped))


# ---- the marks ------------------------------------------------------------------------------------

def checksum_lines(answers: bytes, marks: dict) -> list:
    """The two lines a ruling must hold. The second is over the marks alone, in a fixed order."""
    alone = json.dumps(marks, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return [f"SHA-256 of answers.json: {sha(answers)}", f"SHA-256 of the marks: {sha(alone)}"]


def today() -> str:
    return datetime.datetime.now(ask.PACIFIC).date().isoformat()


KEYS_OF_TESTS = {"what_this_is", "constructed", "sent", "round_began"}


def not_named(folder: Path, repo: Path, plan) -> list:
    """The models that a public list of saved replies shows were asked, and tests.json does not name for that step."""
    try:
        value = json.loads((folder / TESTS).read_text(encoding="utf-8")) if (folder / TESTS).is_file() else {}
        named = {ask.TEST: set(value.get("sent", {})), ask.ROUND: set(value.get("round_began", {}))}
    except (ValueError, TypeError, AttributeError):
        return []                              # problems_of_tests says so
    return [f"asking/reply-checksums/{path.name} is on file, and {TESTS} does not say when {model.name} was "
            + (f"{'sent the test' if kind == ask.TEST else 'first asked in the round'}. If a call reached the service, run "
               f"`{'tests' if kind == ask.TEST else 'began'}` with that day. If none did, record no day and see step 7 of asking/README.md")
            for model in plan.models for kind in (ask.TEST, ask.ROUND)
            if (path := ask.Paths(repo).manifest(plan, model, kind)).is_file() and model.name not in named[kind]]


def problems_of_tests(folder: Path, preview: bool, plan) -> list:
    """Why tests.json may not be used. An empty list if it may, or if there is none."""
    path = folder / TESTS
    if not path.is_file():
        return []
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        unknown = set(value) - KEYS_OF_TESTS
        sent, constructed, began = value["sent"], value["constructed"], value.get("round_began", {})
        models = set(sent)
        days = [d for dates in sent.values() for d in dates]
        in_form = all(isinstance(dates, list) and dates and dates == sorted(set(dates)) for dates in sent.values()) \
            and all(datetime.date.fromisoformat(d).isoformat() == d for d in [*days, *began.values()])
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return [f"the days of the tests cannot be read ({type(e).__name__})"]
    out = []
    if unknown:
        out.append(f"{TESTS} holds a part of an unknown name: {', '.join(sorted(unknown))}")
    if not models or not in_form:
        out.append("the days of the tests are not in the fixed form")
    if models - {m.name for m in plan.models}:
        out.append("a test is named of a model that is not in the round")
    if set(began) - models:
        out.append("a round has begun of a model with no test on file")
    if any(d > today() for d in began.values()):
        out.append("a round is dated in the future")
    if in_form and any(d < sent[m][0] for m, d in began.items() if m in sent):
        out.append("a round is dated before that model's test")
    if any(d > today() for d in days):
        out.append("a test is dated in the future")
    if any(d < QUESTIONS_SETTLED for d in days):
        out.append("a test is dated before the questions were settled")
    if constructed is not False and not preview:
        out.append("the days of the tests are constructed")
    return out


def write_tests(folder: Path, given: list, repo: Path = ROOT, began: bool = False) -> str:
    """Write the days of the tests, or with `began` the days the rounds began, and keep the other."""
    sent = {}
    for item in given:
        model, _, dates = item.partition("=")
        if model in sent:
            raise Refused(f"named twice: {model}")
        sent[model] = dates if began else dates.split(",")
    plan, path = ask.load_plan(ask.Paths(repo).plan), folder / TESTS
    before = path.read_bytes() if path.is_file() else None
    if began and before is None:
        raise Refused("no test is on file, and a round is asked only after a test")
    if before is not None and (bad := problems_of_tests(folder, True, plan)):
        raise Refused("the file already there: " + "; ".join(bad))
    kept = json.loads(before) if before else {}
    for model, on_file in kept.get("round_began" if began else "sent", {}).items():
        gone = {on_file} - {sent.get(model)} if began else set(on_file) - set(sent.get(model, []))
        if gone:
            raise Refused(f"this would drop what is on file for {model}: {', '.join(sorted(gone))}. Name every model and day so far")
    given_now = {m.name: sent.pop(m.name) for m in plan.models if m.name in sent} | sent
    data = as_bytes({"what_this_is": "The day or days on which each model was sent the test message, which is one of the "
                                     "record's questions (message 11), and the day the first call of its round was made. Written by "
                                     "scripts/still_asking.py.",
                     "constructed": not inside(folder, repo),
                     "sent": kept.get("sent") if began else given_now,
                     "round_began": given_now if began else kept.get("round_began", {})})
    folder.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    bad = problems_of_tests(folder, True, plan)
    if bad:                                    # put back what was there
        path.write_bytes(before) if before is not None else path.unlink()
        raise Refused("; ".join(bad))
    return f"Wrote {path}."


REPLIES = "replies.json"
REPLY_LABELS = ("yes", "partly", "no")


def problems_of_replies(folder: Path, value: dict, answers_sha: str) -> list:
    """What is wrong with the file behind the figure at the top of the page. It may be missing: then there is no figure."""
    path = folder / REPLIES
    if not path.is_file():
        return []
    try:
        file = json.loads(path.read_text(encoding="utf-8"))
        placed = {k: (v["label"], v["chose"]) for k, v in file["replies"].items()}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return [f"the file behind the figure cannot be read ({type(e).__name__})"]
    out = []
    if set(placed) != {a["key"] for a in value["answers"]} or any(label not in REPLY_LABELS for label, _ in placed.values()):
        out.append("the figure does not have one place for each answer")
    if file.get("answers_sha256") != answers_sha:
        out.append("the figure was made for another version of the answers")
    return out


def problems_of(folder: Path, preview: bool = False, repo: Path = ROOT) -> list:
    """Why the answers in this folder may not be shown. An empty list if they may, or if there are none."""
    path = folder / ANSWERS
    plan = ask.load_plan(ask.Paths(repo).plan)
    out = problems_of_tests(folder, preview, plan)
    if not path.is_file():
        return out + ([] if preview else not_named(folder, repo, plan))
    data = path.read_bytes()
    try:
        value = json.loads(data)
        sheet = json.loads((folder / MARKS).read_text(encoding="utf-8"))
        marks, answers = sheet["marks"], {a["key"]: a for a in value["answers"]}
        published = {m["id"] for m in value["messages"]}
    except (OSError, ValueError, KeyError, TypeError) as e:
        return [f"the answers or the marks cannot be read ({type(e).__name__})"]
    if published != set(plan.messages) - plan.held_back:
        out.append("the answers are not to exactly the messages that are published")
    want = {f"{m.name}/{q}/{a}" for m in plan.models for q in plan.messages if q not in plan.held_back
            for a in range(1, plan.askings + 1)}
    if set(answers) != want or len(value["answers"]) != len(want):
        out.append("the answers are not three for each published message and each model")
    if not preview and (value.get("constructed") is not False or any(
            is_made_up(t["text"]) for a in value["answers"] for t in [a, *a["earlier"]])):
        out.append("the answers are constructed")
    if set(marks) != set(answers) or any(m not in ALLOWED_MARKS for m in marks.values()):
        good = sum(marks.get(k) in ALLOWED_MARKS for k in answers)
        out.append(f"the set of marks is not complete: {good} of {len(answers)} answers have one, "
                   f"and {len(set(marks) - set(answers))} mark(s) belong to no answer")
    if any(marks.get(k) == ALLOWED_MARKS[0] for k, a in answers.items() if not a["text"].strip()):
        out.append("an answer with no words is marked as explained by training")
    if sheet.get("answers_sha256") != sha(data):
        out.append("the marks were made for another version of the answers")
    out += problems_of_replies(folder, value, sha(data))
    ruling = str(sheet.get("ruling") or "")
    if not preview and not (re.fullmatch(r"docs/rulings/[\w.-]+\.md", ruling) and (repo / ruling).is_file()):
        out.append("the marks name no ruling of John's")
    elif not preview:
        lines = [line.strip() for line in (repo / ruling).read_text(encoding="utf-8").splitlines()]
        out += [f"the ruling named does not hold this line's checksum: {line.split(':')[0]}"
                for line in checksum_lines(data, marks) if line not in lines]
    return out


def write_sheet(folder: Path) -> str:
    data = (folder / ANSWERS).read_bytes()
    path = folder / MARKS
    if path.is_file() and any(json.loads(path.read_text(encoding="utf-8"))["marks"].values()):
        raise Refused(f"{path} already holds marks, and they are not written over")
    keys = [a["key"] for a in json.loads(data)["answers"]]
    path.write_bytes(as_bytes({"what_this_is": "One mark for each published answer: 'explained by training' or 'not assessed'.",
                               "ruling": None, "answers_sha256": sha(data), "marks": dict.fromkeys(keys)}))
    return f"Wrote {path}: {len(keys)} places to fill."


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    one = sub.add_parser("import")
    one.add_argument("--out", type=Path, default=FOLDER)
    one.add_argument("--constructed", type=Path, metavar="FOLDER",
                     help="made-up replies for a preview: FOLDER holds replies/ and lists/")
    for name in ("sheet", "checksums", "check"):
        sub.add_parser(name).add_argument("folder", type=Path, nargs="?" if name == "check" else None, default=FOLDER)
    for name in ("tests", "began"):
        one = sub.add_parser(name)
        one.add_argument("sent", nargs="+", metavar="MODEL=DATE")
        one.add_argument("--folder", type=Path, default=FOLDER)
    args = ap.parse_args(argv)
    try:
        if args.command == "import":
            made_up = args.constructed
            replies = made_up / "replies" if made_up else \
                Path(ask.load_plan(ask.Paths(ROOT).plan).reply_folder).expanduser()
            print(run_import(ROOT, replies, made_up / "lists" if made_up else ROOT / "asking" / "reply-checksums",
                             args.out, bool(made_up)))
        elif args.command == "sheet":
            print(write_sheet(args.folder))
        elif args.command in ("tests", "began"):
            print(write_tests(args.folder, args.sent, began=args.command == "began"))
        elif args.command == "checksums":
            bad = problems_of(args.folder, preview=True)
            if bad:
                raise Refused("; ".join(bad))
            print("\n".join(checksum_lines((args.folder / ANSWERS).read_bytes(),
                                           json.loads((args.folder / MARKS).read_text(encoding="utf-8"))["marks"])))
        else:
            bad = problems_of(args.folder, preview=not inside(args.folder, ROOT))
            if bad:
                raise Refused("; ".join(bad))
            print("Still Asking: " + ("the answers have a full set of marks." if (args.folder / ANSWERS).is_file()
                                      else "a test was sent or a round has begun, and the page says so." if (args.folder / TESTS).is_file()
                                      else "no answers yet, and the page says so."))
    except (Refused, ask.Refused) as e:
        print(f"Refused. Nothing was written. {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
