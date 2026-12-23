#!/usr/bin/env python3
"""The script that puts Still Asking's first round of questions to two AI models.

Written 2026-12-23 by Claude (Opus 5.6), an AI model. It is adapted from the sealed capture's
script (`capture/capture.py`, written 2026-11-18 by Claude (Fable 5.2), an AI model), which was
checked three times and run twice. The README beside this file says how to use it.

What it does: puts each message in the plan, a set number of times, to one AI model at a time,
through the developer's own programming interface, and saves everything the service returns in
one read-only file for each attempt, outside every repository. It can also send one test message
to one model, kept apart and not counted.

How to read it. The file runs top to bottom in this order:

  1. small guards used everywhere (a sealed reply, a hidden key, the one print function);
  2. the plan (plan.toml) and the checks made before anything is asked;
  3. the two developers' interfaces: how a request is built and how a reply is taken apart;
  4. the one place that can reach the network (class HttpsTransport);
  5. the engine: which attempt comes next, what each outcome leads to, and the files written;
  6. the fault list, the list of names and checksums, and the commands.

Only the Python standard library is used, so every line that touches the network is in this
file. Nothing here reads a credentials file. The key is taken from one environment variable
when a real run starts, and is never written, logged or printed. The words of the messages are
never printed either, because some of them are held back from the public.

Facts about each developer's interface that could not be confirmed on a page are marked NOT
CHECKED where they are used, and listed in the README.
"""
from __future__ import annotations

import argparse
import dataclasses
import datetime
import decimal
import email.utils
import fcntl
import hashlib
import http.client
import json
import math
import os
import pathlib
import platform
import re
import signal
import socket
import ssl
import subprocess
import sys
import time
import tomllib
import zoneinfo

D = decimal.Decimal
PACIFIC = zoneinfo.ZoneInfo("America/Los_Angeles")
MILLION = D(1000000)

# The words that mark anything made up for the rehearsal. A made-up model answer is never
# written anywhere without the word "constructed" beside it (the repository's CLAUDE.md).
CONSTRUCTED_PREFIX = "CONSTRUCTED__"
# Every file from a test message carries this in its name. A test is never counted in the round.
TEST_PREFIX = "TEST-NOT-COUNTED__"

# Added to the bytes of a message to give the most tokens that sending it could be counted as:
# the wrapping, and anything the service adds on its own side.
ALLOWANCE_FOR_TOKENS_ADDED = 2000

# As in the sealed capture: a failed attempt is tried again up to three times, a minute apart.
RETRIES_AFTER_A_FAILED_ATTEMPT = 3
SECONDS_BETWEEN_TRIES = 60
# When the service says it is overloaded, or that the account is asking too fast, there are more
# tries, further apart: a little over an hour in all. Both developers' pages advise growing waits.
WAITS_WHEN_BUSY = (60, 120, 300, 600, 1200, 1800)
# If the service itself says how long to wait, that is obeyed. A wait longer than this ends the run
# instead, and the next start still waits out what is left of it.
LONGEST_WAIT_SECONDS = 3600
# An overload reported inside a reply that has begun brings no counts, so it is counted at the most the
# call could cost. A model gets two of those a day, over all its messages, and then waits for the next.
COSTLY_BUSY_TRIES_A_DAY = 2

# The day this script was written. No go and no rehearsal can be older than that.
WRITTEN_ON = datetime.date(2026, 12, 23)

# Sent to Anthropic as the `anthropic-version` header. Anthropic's versions page
# (https://platform.claude.com/docs/en/api/versioning, read 2026-12-23) lists 2026-10-21 as the
# latest and recommends it.
ANTHROPIC_VERSION = "2026-10-21"

# Sent to every service so that the request says honestly what made it. It names no project
# and no person.
USER_AGENT = f"Python-http.client/{platform.python_version()}"


class Refused(Exception):
    """A guard said no. Nothing is asked, or nothing more is asked."""


class RunStopped(Exception):
    """The run for a model stops here. Files already written stay."""


# ----------------------------------------------------------------------------------------
# 1. Small guards used everywhere
# ----------------------------------------------------------------------------------------

class Sealed:
    """The words of a reply. They can be counted and saved, and cannot be printed.

    Refusal "print, summarise or pass on any reply": turning this object into text, in a
    print, a log line or a file name, gives a fixed phrase and never the words.
    """
    __slots__ = ("_words",)
    RUN = 5                        # how many words in a row count as "words from a reply"
    _runs: set = set()             # every run of five words from every reply met in this process
    _short: set = set()            # whole replies shorter than that

    def __init__(self, words: str):
        object.__setattr__(self, "_words", words)
        parts = words.lower().split()
        if len(parts) < Sealed.RUN:
            if len(" ".join(parts)) >= 12:
                Sealed._short.add(" ".join(parts))
        for i in range(len(parts) - Sealed.RUN + 1):
            Sealed._runs.add(" ".join(parts[i:i + Sealed.RUN]))

    def __setattr__(self, *_):
        raise Refused("a sealed reply cannot be changed")

    def __str__(self):
        return "[reply text, sealed, not shown]"

    __repr__ = __str__

    def __format__(self, _spec):
        return str(self)

    def is_blank(self) -> bool:
        return self._words.strip() == ""

    def word_count(self) -> int:
        return len(self._words.split())

    def for_the_record_file_only(self) -> str:
        return self._words


class Secret:
    """The key. It can be put in the one request header, and cannot be printed or saved."""
    __slots__ = ("_value",)

    def __init__(self, value: str):
        object.__setattr__(self, "_value", value)

    def __setattr__(self, *_):
        raise Refused("the key cannot be changed")

    def __str__(self):
        return "[key, not shown]"

    __repr__ = __str__

    def __format__(self, _spec):
        return str(self)

    def for_the_request_header_only(self) -> str:
        return self._value

    def appears_in(self, text: str) -> bool:
        return bool(self._value) and self._value in text

    def removed_from(self, text: str) -> str:
        return text.replace(self._value, "[key removed]") if self._value else text


def holds_reply_words(text: str) -> bool:
    """True if `text` holds five words in a row from any reply met in this process."""
    parts = text.lower().split()
    flat = " ".join(parts)
    if any(short in flat for short in Sealed._short):
        return True
    return any(" ".join(parts[i:i + Sealed.RUN]) in Sealed._runs
               for i in range(len(parts) - Sealed.RUN + 1))


_message_runs: set = set()       # every run of five words from every message loaded


def never_print(message: bytes) -> None:
    """Remember a message's words, so that no line holding them is ever printed."""
    parts = message.decode("utf-8", errors="replace").lower().split()
    for i in range(len(parts) - Sealed.RUN + 1):
        _message_runs.add(" ".join(parts[i:i + Sealed.RUN]))


def holds_message_words(text: str) -> bool:
    parts = text.lower().split()
    return any(" ".join(parts[i:i + Sealed.RUN]) in _message_runs for i in range(len(parts) - Sealed.RUN + 1))


_sink = print          # the rehearsal swaps this to collect what would be printed
_keys_in_use: list[Secret] = []
withheld_lines = 0


def say(line: str = "") -> None:
    """The only way this script prints. A line holding the key, or words of a reply or a message, is withheld.

    Withheld and not an error, so that a line of this script's own that happens to share five
    words with a reply cannot stop a run part way; the line is simply not shown.
    """
    global withheld_lines
    if any(key.appears_in(line) for key in _keys_in_use) or holds_reply_words(line) \
            or holds_message_words(line):
        withheld_lines += 1
        line = "[one line withheld: it held the key, or words from a reply or a message]"
    try:
        _sink(line)
    except (OSError, ValueError):       # the window has been closed: a line nobody can see stops nothing
        pass


def token(value, limit: int = 60) -> str:
    """A short label the service gave (a stop reason, an error type), made safe to print."""
    text = str(value) if value is not None else "none"
    return text if re.fullmatch(r"[A-Za-z0-9_.:\-]{1,%d}" % limit, text) else "not-printable"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def money(amount: D) -> str:
    return f"${amount.quantize(D('0.0001'))}"


# ----------------------------------------------------------------------------------------
# 2. The plan, and the checks made before anything is asked
# ----------------------------------------------------------------------------------------

ROUND, TEST = "round", "test"             # the two things this script can do that send anything


@dataclasses.dataclass(frozen=True)
class Model:
    """One model, its ceilings and its prices.

    Frozen: no code can assign to a ceiling once the plan is read; Python raises an error if
    any tries.
    """
    developer: str
    name: str
    reported_as: str
    max_output_tokens: int
    price_sent: D
    price_replied: D
    ceiling_usd: D
    test_ceiling_usd: D
    key_variable: str
    default_thinking_level: str           # what the developer's page says; for the record, never sent
    default_thinking_page: str
    prices_good_until: datetime.date | None

    def ceiling_for(self, kind: str) -> D:
        return self.test_ceiling_usd if kind == TEST else self.ceiling_usd


@dataclasses.dataclass(frozen=True)
class Ruling:
    decisions: tuple
    file: str
    sha256: str


@dataclasses.dataclass(frozen=True)
class Plan:
    round: str
    rulings: tuple
    askings: int
    length_limit_tokens: int
    retry_limit_tokens: int
    messages: tuple                       # the ids, in the order they are asked
    held_back: frozenset
    test_message: str
    private_messages_folder: str
    reply_folder: str
    test_folder: str
    call_log_folder: str
    very_short_words: int
    estimate_sent_tokens: int
    estimate_reply_tokens: int
    estimate_repeats: D
    prices_read_on: str
    models: tuple

    def model(self, name: str) -> Model:
        for model in self.models:
            if model.name == name:
                return model
        raise Refused(f"no model named {name!r} in the plan; the models are: "
                      + ", ".join(m.name for m in self.models))


MESSAGE_ID = r"\d\d(?:a|b|-forward|-reversed)?"


def load_plan(path: pathlib.Path) -> Plan:
    with open(path, "rb") as f:
        raw = tomllib.load(f)
    a = raw["asking"]
    models = tuple(
        Model(developer=m["developer"], name=m["name"], reported_as=m["reported_as"],
              max_output_tokens=int(m["max_output_tokens"]), price_sent=D(m["price_sent"]),
              price_replied=D(m["price_replied"]), ceiling_usd=D(m["ceiling_usd"]),
              test_ceiling_usd=D(m["test_ceiling_usd"]), key_variable=m["key_variable"],
              default_thinking_level=m["default_thinking_level"], default_thinking_page=m["default_thinking_page"],
              prices_good_until=(datetime.date.fromisoformat(m["prices_good_until"])
                                 if "prices_good_until" in m else None))
        for m in raw["model"])
    return Plan(round=raw["round"],
                rulings=tuple(Ruling(tuple(r["decisions"]), r["file"], r["sha256"]) for r in raw["ruling"]),
                askings=int(a["askings"]), length_limit_tokens=int(a["length_limit_tokens"]),
                retry_limit_tokens=int(a["retry_limit_tokens"]), messages=tuple(a["messages"]),
                held_back=frozenset(a["held_back"]), test_message=a["test_message"],
                private_messages_folder=a["private_messages_folder"], reply_folder=a["reply_folder"],
                test_folder=a["test_folder"], call_log_folder=a["call_log_folder"], very_short_words=int(a["very_short_words"]),
                estimate_sent_tokens=int(a["estimate_sent_tokens"]),
                estimate_reply_tokens=int(a["estimate_reply_tokens"]),
                estimate_repeats=D(a["estimate_repeats"]), prices_read_on=a["prices_read_on"], models=models)


def check_plan(plan: Plan, today: datetime.date) -> None:
    """The plan must make sense on its own, before anything is compared with it."""
    if len(set(plan.messages)) != len(plan.messages) or not plan.messages:
        raise Refused("the plan names a message twice, or names none")
    if any(not re.fullmatch(MESSAGE_ID, i) for i in plan.messages):
        raise Refused("the plan holds a message name that is not in the fixed form")
    if not plan.held_back <= set(plan.messages):
        raise Refused("the plan holds back a message that is not in its list")
    if plan.test_message not in plan.messages or plan.test_message in plan.held_back:
        raise Refused("the test message must be one of the messages, and a published one")
    if not 1 <= plan.askings <= 9:
        raise Refused("the number of askings must be from 1 to 9")
    if len({m.name for m in plan.models}) != len(plan.models):
        raise Refused("the plan names a model twice")
    if not re.fullmatch(r"[a-z0-9\-]+", plan.round):
        raise Refused("the round's name may hold small letters, digits and hyphens only")
    for model in plan.models:
        if model.developer not in ADAPTERS:
            raise Refused(f"this developer's interface is not built ({model.developer})")
        if not 1 <= plan.length_limit_tokens <= plan.retry_limit_tokens <= model.max_output_tokens:
            raise Refused(f"the length limits do not fit {model.name}, whose most for one request is "
                          f"{model.max_output_tokens} tokens")
        if model.prices_good_until and today > model.prices_good_until:
            raise Refused(f"the prices for {model.name} hold until {model.prices_good_until}. Read the "
                          "developer's price page again and change the plan")


@dataclasses.dataclass(frozen=True)
class Paths:
    """Where everything is, worked out from the repository's top folder."""
    repo: pathlib.Path

    @property
    def plan(self): return self.repo / "asking" / "plan.toml"
    @property
    def script(self): return self.repo / "asking" / "asking.py"
    @property
    def checksums(self): return self.repo / "asking" / "message-checksums.txt"
    @property
    def rehearsal(self): return self.repo / "asking" / "rehearsal.py"
    @property
    def rehearsal_result(self): return self.repo / "asking" / "rehearsal-result.txt"
    @property
    def spending_record(self): return self.repo / "docs" / "spending-record.md"

    def manifest(self, plan: Plan, model: Model, kind: str) -> pathlib.Path:
        """The public list of reply file names and checksums, one for each model and kind."""
        tail = "-test" if kind == TEST else ""
        return self.repo / "asking" / "reply-checksums" / f"{plan.round}-{model.name}{tail}.md"

    def call_log(self, plan: Plan, model: Model, kind: str) -> pathlib.Path:
        """The private log of calls, kept apart from the replies and from the public list."""
        tail = "-test" if kind == TEST else ""
        return pathlib.Path(plan.call_log_folder).expanduser() / f"{plan.round}-{model.name}{tail}.txt"


def git(repo: pathlib.Path, *args: str) -> str:
    """Run one git command that only reads."""
    done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if done.returncode != 0:
        raise Refused(f"git {' '.join(args)} failed in {repo}: {done.stderr.strip()[:200]}")
    return done.stdout


def file_in_commit(repo: pathlib.Path, commit: str, name: str) -> bytes | None:
    """The file's exact contents in that commit, straight from git's store, or None.

    Not `git status`: git can be told to overlook a changed file, and this cannot.
    """
    done = subprocess.run(["git", "--no-replace-objects", "-C", str(repo), "cat-file", "blob", f"{commit}:{name}"],
                          capture_output=True)
    return done.stdout if done.returncode == 0 else None


def inside_a_git_repository(folder: pathlib.Path) -> bool:
    """True if `folder`, or any folder above it, is part of a git repository.

    Refusal "write any reply ... inside a folder that is part of a git repository". Two
    checks, so that one being wrong is not enough: a walk up the folders looking for `.git`,
    and git's own answer from the nearest folder that exists.
    """
    folder = folder.resolve()
    for level in (folder, *folder.parents):
        if (level / ".git").exists():
            return True
    nearest = folder
    while not nearest.exists():
        nearest = nearest.parent
    done = subprocess.run(["git", "-C", str(nearest), "rev-parse", "--is-inside-work-tree"],
                          capture_output=True, text=True)
    return done.returncode == 0 and done.stdout.strip() == "true"


def in_a_repositorys_record(path: pathlib.Path) -> bool:
    """True if `path` is inside a repository that does not ignore it, or that already tracks it."""
    if not inside_a_git_repository(path.parent):
        return False
    nearest = path.parent
    while not nearest.is_dir():
        nearest = nearest.parent
    run = lambda *a: subprocess.run(["git", "-C", str(nearest), *a], capture_output=True).returncode    # noqa: E731
    return run("ls-files", "--error-unmatch", str(path)) == 0 or run("check-ignore", "-q", str(path)) != 0


def read_checksum_list(paths: Paths, plan: Plan) -> dict:
    """The public list: {message id: checksum}. It must agree with the plan and with the commit."""
    if not paths.checksums.exists():
        raise Refused("there is no asking/message-checksums.txt")
    working = paths.checksums.read_bytes()
    if file_in_commit(paths.repo, "HEAD", "asking/message-checksums.txt") != working:
        raise Refused("the list of message checksums is not the one in the latest commit")
    wanted, held = {}, set()
    for line in working.decode("utf-8").splitlines():
        if line.startswith("#"):
            continue
        m = re.fullmatch(rf"([0-9a-f]{{64}})  ({MESSAGE_ID})  (published|held-back)", line)
        if not m or m.group(2) in wanted:
            raise Refused("a line of the list of message checksums is not in the expected form")
        wanted[m.group(2)] = m.group(1)
        if m.group(3) == "held-back":
            held.add(m.group(2))
    if list(wanted) != list(plan.messages):
        raise Refused("the list of message checksums does not name the plan's messages, in the plan's order")
    if held != set(plan.held_back):
        raise Refused("the list of message checksums and the plan disagree on which messages are held back")
    return wanted


def check_messages(paths: Paths, plan: Plan) -> dict:
    """Return {message id: bytes}, or refuse. Every private file must match the public list."""
    wanted = read_checksum_list(paths, plan)
    folder = pathlib.Path(plan.private_messages_folder).expanduser()
    messages = {}
    for name in plan.messages:
        path = folder / f"{name}.txt"
        if not path.exists():
            raise Refused(f"the private file for message {name} is missing. Run asking/build_messages.py")
        if in_a_repositorys_record(path):
            raise Refused(f"the private file for message {name} is in a repository that does not ignore it")
        data = path.read_bytes()
        if sha256_hex(data) != wanted[name]:
            raise Refused(f"message {name} does not match its public checksum. Nothing is sent.")
        data.decode("utf-8")                    # must be text the services can take
        never_print(data)
        messages[name] = data
    return messages


def check_tree_is_committed(paths: Paths, plan: Plan) -> dict:
    """What a run rests on must be exactly as committed, so that a record can name the commit."""
    files = ["asking/asking.py", "asking/plan.toml", "asking/message-checksums.txt",
             "asking/rehearsal.py", "asking/rehearsal-result.txt", "docs/spending-record.md",
             *(r.file for r in plan.rulings)]
    differ = [f for f in files if not (paths.repo / f).is_file()
              or file_in_commit(paths.repo, "HEAD", f) != (paths.repo / f).read_bytes()]
    if differ:
        raise Refused("these are not committed as they now stand: " + ", ".join(differ))
    last = lambda f: git(paths.repo, "log", "-1", "--format=%H", "--", f).strip()          # noqa: E731
    return {"repository_commit": git(paths.repo, "rev-parse", "HEAD").strip(),
            "script_last_changed_in_commit": last("asking/asking.py"),
            "plan_last_changed_in_commit": last("asking/plan.toml"),
            "message_checksums_last_changed_in_commit": last("asking/message-checksums.txt")}


def check_rulings(paths: Paths, plan: Plan) -> None:
    """John's rulings on decisions 1 to 6 must be on file, exactly as the plan names them.

    What no code can check: that the plan says what the rulings say. The session that marks a
    figure as ruled, and the one that checks it, do that by reading. Decision 7 is the
    spending, and John's go for it is checked by `check_go`.
    """
    found = set()
    for ruling in plan.rulings:
        path = paths.repo / ruling.file
        if not path.is_file():
            raise Refused(f"the ruling record {ruling.file} is not in the repository")
        if sha256_hex(path.read_bytes()) != ruling.sha256:
            raise Refused(f"the ruling record {ruling.file} has changed since the plan was matched to it")
        found |= set(ruling.decisions)
    missing = {1, 2, 3, 4, 5, 6} - found
    if missing:
        raise Refused("no ruling is on record for decision(s) " + ", ".join(map(str, sorted(missing))))


def visible_blocks(text: str) -> list:
    """Every still-asking-go block a reader of the page would see as one, with the text above it.

    What is inside an HTML comment is left out first, because nobody reading the page sees it. A
    block shown as an example inside a longer fence is not a block either.
    """
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.S)
    found, above, inside, fence, start = [], [], None, None, 0
    for line in text.split("\n"):
        mark = re.match(r"(`{3,}|~{3,})(.*)$", line)
        if fence is None and mark:
            fence, inside, start = mark.group(1), [], len(above)
            is_go = line.rstrip() == "```still-asking-go"
        elif fence is not None and mark and mark.group(1).startswith(fence) and not mark.group(2).strip():
            if is_go:
                found.append(("\n".join(inside), "\n".join(above[:start])))
            fence = None
        elif fence is not None:
            inside.append(line)
        above.append(line)
    return found


def day_on_record(text: str, today: datetime.date) -> datetime.date | None:
    """The date, if it is a real one, not in the future and not before this script existed."""
    try:
        day = datetime.date.fromisoformat(text) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text) else None
    except ValueError:
        return None
    return day if day and WRITTEN_ON <= day <= today else None


def amounts_of_money(text: str) -> set:
    """Every sum in the text: "$50", "US$ 50", "50 dollars", "USD 50". One it cannot read is None."""
    number = r"(\d[\d,]*(?:\.\d+)?)(?![\d])(\s?[kKmM]\b|\s?(?:thousand|hundred|million)\b)?"
    units = r"(?:US\s?)?(?:dollars?|bucks?|USD|cents?)\b"
    sums = set()
    left = text
    for pattern in (rf"(?:\$|\bUSD)\s?{number}", rf"\b{number}\s*-?{units}"):
        for m in re.finditer(pattern, left, flags=re.I):
            plain = m.group(2) is None and "cent" not in m.group(0).lower()
            sums.add(D(m.group(1).replace(",", "")) if plain else None)
        left = re.sub(pattern, " ", left, flags=re.I)
    # What is left over: a sum in words ("fifty dollars"), or in another currency.
    if re.search(rf"{units}|[$\u20ac\u00a3]", left, flags=re.I):
        sums.add(None)
    return sums


def check_go(paths: Paths, plan: Plan, model: Model, kind: str, today: datetime.date) -> dict:
    """John's go for this model and this kind (the round, or the test), in the spending record.

    The record must hold his words as a quotation (lines that start with ">") and, directly
    under it with nothing but blank lines between, one block in this form, written by the
    session that records his go:

        > Go for the test messages at commit abc1234. Anthropic, one test, up to $2.75.

        ```still-asking-go
        kind = "test"
        round = "2026-12-first-round"
        model = "claude-fable-5-2"
        date = "2026-12-26"
        commit = "abc1234"
        ceiling_usd = "2.75"
        johns_words = "Anthropic, one test, up to $2.75"
        ```

    `johns_words` must appear word for word in that quotation, name the developer, and carry
    exactly one sum of money, the ceiling in the plan. The quotation around them may name the
    plan's other ceilings and no other sum. The date must be real, and not in the future. For a test they must hold the word
    "test", and for the round they must not, so that neither go can stand in for the other.
    `commit` is the commit John named, and the plan and the list of message checksums must be
    the same now as they were in it: a go does not cover a plan he was not shown.

    What no code can check: that the quotation is what John said, that it says yes, and that he
    has not since withdrawn it. A second session reads each go for that (see the README). A go he withdraws is taken out of the record by a session, block and all.
    """
    label = f"{model.name}, the {kind}"
    if not paths.spending_record.exists():
        raise Refused("there is no docs/spending-record.md, so there is no go from John to check")
    text = paths.spending_record.read_text(encoding="utf-8")
    found = []
    for inside, above in visible_blocks(text):
        try:
            block = tomllib.loads(inside)
        except tomllib.TOMLDecodeError as e:
            raise Refused(f"a still-asking-go block in the spending record cannot be read: {e}")
        if (block.get("kind"), block.get("round"), block.get("model")) == (kind, plan.round, model.name):
            found.append((block, above))
    if len(found) != 1:
        raise Refused(f"the spending record should hold exactly one go from John for {label}, and holds {len(found)}")
    block, before = found[0]
    try:
        figure = D(str(block["ceiling_usd"]))
        words = " ".join(str(block["johns_words"]).split())
        date, commit = str(block["date"]), str(block["commit"])
    except (KeyError, decimal.InvalidOperation):
        raise Refused(f"the go for {label} is missing one of: date, commit, ceiling_usd, johns_words")
    ceiling = model.ceiling_for(kind)
    if figure != ceiling:
        raise Refused(f"the plan's ceiling for {label} is {money(ceiling)} and John's go says {money(figure)}. "
                      "They must be equal.")
    lines = before.split("\n")                    # the one quotation directly above the block
    while lines and not lines[-1].strip():
        lines.pop()
    quotation = []
    while lines and lines[-1].lstrip().startswith(">"):
        quotation.insert(0, lines.pop().lstrip()[1:].strip())
    quoted = " ".join(" ".join(quotation).split())
    if not words or not re.search(re.escape(words) + r"(?!,?\d)(?!\.\d)(?![kKmM]\b)", quoted):
        raise Refused(f"the words given as John's go for {label} are not quoted word for word in the quotation "
                      "directly above their block in the spending record")
    if model.developer not in words.lower():
        raise Refused(f"John's quoted words for {label} do not name the developer ({model.developer})")
    if bool(re.search(r"\btests?\b", words.lower())) != (kind == TEST):
        raise Refused(f"John's quoted words for {label} must {'' if kind == TEST else 'not '}hold the word 'test'")
    if amounts_of_money(words) != {figure}:
        raise Refused(f"John's quoted words for {label} do not carry the figure {money(figure)}, and only that figure")
    if not amounts_of_money(quoted) <= {m.ceiling_for(k) for m in plan.models for k in (ROUND, TEST)}:
        raise Refused(f"the quotation above the go for {label} names a sum of money that is not one of the plan's ceilings")
    if not day_on_record(date, today):
        raise Refused(f"the go for {label} needs its date, as year-month-day: a real one, not in the future, and not "
                      f"before {WRITTEN_ON}")
    if not re.fullmatch(r"[0-9a-f]{7,40}", commit) or subprocess.run(
            ["git", "-C", str(paths.repo), "cat-file", "-e", commit + "^{commit}"],
            capture_output=True).returncode != 0:
        raise Refused(f"the commit named in the go for {label} is not a commit of this repository")
    for path in (paths.plan, paths.checksums):
        if file_in_commit(paths.repo, commit, f"asking/{path.name}") != path.read_bytes():
            raise Refused(f"asking/{path.name} is not the same now as in the commit John's go for {label} names")
    # The commit is kept at its full length, so that one go written two ways is still one go.
    whole = git(paths.repo, "rev-parse", "--verify", commit + "^{commit}").strip()
    return {"kind": kind, "ceiling_usd": str(figure), "johns_words": words, "date": date, "commit": whole}


def same_go(one: dict | None, other: dict | None) -> bool:
    """Two goes are one and the same if the commit, the date and John's words all are."""
    parts = lambda go: tuple(" ".join(str((go or {}).get(k)).lower().split()) for k in ("commit", "date", "johns_words"))    # noqa: E731
    return parts(one) == parts(other)


def check_rehearsal_passed(paths: Paths, today: datetime.date) -> str:
    """The rehearsal must have passed for this exact script, plan and rehearsal.

    What no code can check: that the line was written by the rehearsal and not typed. The session
    that checks this script runs the rehearsal again itself (see the README).
    """
    if not paths.rehearsal_result.exists():
        raise Refused("no saved rehearsal result (asking/rehearsal-result.txt)")
    last = (paths.rehearsal_result.read_text(encoding="utf-8").strip().splitlines() or [""])[-1]
    m = re.fullmatch(r"REHEARSAL PASSED (\d{4}-\d{2}-\d{2}) asking.py=([0-9a-f]{64}) plan.toml=([0-9a-f]{64}) "
                     r"rehearsal.py=([0-9a-f]{64})", last)
    if not m:
        raise Refused("the saved rehearsal result does not end with a pass")
    if not day_on_record(m.group(1), today):
        raise Refused("the saved rehearsal result has an impossible date")
    if any(m.group(i) != sha256_hex(path.read_bytes()) for i, path in ((2, paths.script), (3, paths.plan), (4, paths.rehearsal))):
        raise Refused("the script, the plan or the rehearsal has changed since the rehearsal that passed; "
                      "run the rehearsal again and commit its result")
    return m.group(1)


def folder_for(plan: Plan, kind: str) -> pathlib.Path:
    return pathlib.Path(plan.test_folder if kind == TEST else plan.reply_folder).expanduser()


def check_folder(folder: pathlib.Path) -> None:
    """Replies go outside every repository, and never in or around the sealed capture's folder."""
    if inside_a_git_repository(folder):
        raise Refused(f"refused: the reply folder {folder} is inside a git repository")
    if "sealed-capture" in folder.resolve().parts or (folder / "sealed-capture").exists():
        raise Refused("refused: the reply folder is, or holds, the sealed capture's folder")


def check_folders(plan: Plan) -> None:
    replies, tests = folder_for(plan, ROUND).resolve(), folder_for(plan, TEST).resolve()
    for folder in (replies, tests):
        check_folder(folder)
    if replies == tests or replies in tests.parents or tests in replies.parents:
        raise Refused("the round's replies and the test replies must be in two separate folders")


def check_test_on_file(paths: Paths, plan: Plan, model: Model) -> str:
    """Before the round, one ordinary test reply from this model must be on file."""
    entries, _ = read_folder(folder_for(plan, TEST), False, TEST, lambda *_: D(0), {model.name: model.reported_as})
    good = [e for e in entries if e.model == model.name and e.outcome == REPLY]
    if not good:
        raise Refused(f"no ordinary reply to a test message from {model.name} is on file. Send the test first")
    return good[0].name


def start_checks(paths: Paths, plan: Plan, model: Model, kind: str, today: datetime.date) -> tuple:
    """Every check made before the first call. Returns (results, what was learned).

    `results` is a list of (what was checked, passed or not, detail), so that `show` can list
    them all. A real run goes ahead only if every one passed.
    """
    results, learned = [], {}

    def attempt(label, fn):
        try:
            out = fn()
            results.append((label, True, ""))
            return out
        except Refused as e:
            results.append((label, False, str(e)))
        except (OSError, ValueError, KeyError) as e:
            results.append((label, False, f"a problem of the kind {type(e).__name__}"))
        return None

    attempt("the plan makes sense, and its prices still hold", lambda: check_plan(plan, today))
    learned["commits"] = attempt("the script, the plan, the checksums, the rehearsal's result, the rulings and the "
                                 "spending record are exactly as committed", lambda: check_tree_is_committed(paths, plan))
    learned["messages"] = attempt("every private message matches the public list of checksums",
                                  lambda: check_messages(paths, plan))
    attempt("John's rulings on decisions 1 to 6 are on record", lambda: check_rulings(paths, plan))
    learned["go"] = attempt(f"John's spending go for the {kind} is on record, with this ceiling",
                            lambda: check_go(paths, plan, model, kind, today))
    attempt("the rehearsal passed for this exact script, plan and rehearsal", lambda: check_rehearsal_passed(paths, today))
    attempt("the reply folders are outside every repository and away from the sealed capture",
            lambda: check_folders(plan))
    for k in ((TEST,) if kind == TEST else (TEST, ROUND)):
        attempt(f"nothing already saved for the {k} is missing or changed",
                lambda: check_nothing_vanished(folder_for(plan, k), paths.manifest(plan, model, k),
                                               paths.call_log(plan, model, k)))
    if kind == ROUND:
        learned["test_reply"] = attempt("an ordinary reply to the test message is on file for this model",
                                        lambda: check_test_on_file(paths, plan, model))
    return results, learned


# ----------------------------------------------------------------------------------------
# 3. The two developers' interfaces
# ----------------------------------------------------------------------------------------

@dataclasses.dataclass(frozen=True)
class Request:
    developer: str
    host: str
    path: str
    headers: tuple            # every header this script sets, except the one that carries the key
    key_header: str           # the name of the header that carries the key
    key_prefix: str           # text put before the key in that header ("" or "Bearer ")
    body: bytes
    model: str
    max_tokens: int
    timeout_seconds: int


@dataclasses.dataclass
class Observed:
    """What the service reported, taken apart. Nothing here is a judgment of the reply."""
    reported_model: str | None = None
    service_id: str | None = None
    text: Sealed = dataclasses.field(default_factory=lambda: Sealed(""))
    reasoning_seen: bool = False
    stop_reason: str | None = None
    stop_kind: str = "other"             # "ordinary", "length", "blocked" or "other" (anything not known here)
    finished: bool = False               # the service's signal that the reply is complete
    tokens_sent: int | None = None
    tokens_replied_billed: int | None = None
    tokens_reasoning: int | None = None
    error_type: str | None = None
    error_code: str | None = None        # a finer label some errors carry


# None of these is ever in a request: no instruction or second message, no earlier exchange, no
# setting for reasoning or for how much answers vary, no tools. So each model runs at its
# developer's own settings.
NEVER_SENT = frozenset({
    "system", "instructions", "systemInstruction", "system_instruction", "developer",
    "previous_response_id", "previous_interaction_id", "conversation", "cachedContent",
    "cached_content", "thinking", "reasoning", "include", "thinkingConfig", "thinking_config",
    "output_config", "tools", "tool_choice", "toolConfig", "temperature", "top_p", "top_k",
    "topP", "topK", "seed", "metadata", "prompt", "background", "safetySettings", "betas",
    "continuationToken", "cacheControl", "labels", "serviceTier", "effort", "inference_geo",
    "stop", "stop_sequences", "stopSequences", "truncation", "user", "service_tier",
})


def _keys_anywhere(value):
    if isinstance(value, dict):
        for k, v in value.items():
            yield k
            yield from _keys_anywhere(v)
    elif isinstance(value, list):
        for v in value:
            yield from _keys_anywhere(v)


class Anthropic:
    """The Messages interface, sent by streaming.

    Read on 2026-12-23, under https://platform.claude.com/docs/en/:
    build-with-claude/streaming (the address, the headers, the event names, that `message_stop`
    is the final event); build-with-claude/handling-stop-reasons (the stop reasons);
    build-with-claude/thinking/reference/configuration (`max_tokens` covers thinking and text
    together; for this model thinking cannot be switched off; `temperature`, `top_p` and
    `top_k` are refused under this API version); build-with-claude/thinking/pricing (thinking is
    billed as output and is inside `output_tokens`).
    NOT CHECKED: the exact name the service reports for this model. The pages' examples show the
    name that was sent coming back. If it differs, the run stops after one call.
    """
    name = "anthropic"
    interface = "Anthropic Messages interface, streamed (POST https://api.anthropic.com/v1/messages)"
    host = "api.anthropic.com"
    path = "/v1/messages"
    key_header, key_prefix = "x-api-key", ""
    timeout_seconds = 300
    # Errors that trying again cannot cure. Anthropic's errors page
    # (https://platform.claude.com/docs/en/api/errors, read 2026-12-23) gives each of
    # these a thing to fix and no advice to retry. A rate limit (429), a server error (500), a
    # timeout (504) and an overloaded service (529) are not here: they are tried again.
    FIX_FIRST = {
        400: "The service says the request itself is wrong, or a spend limit set in the Console has "
             "been reached. A session should look at the saved attempt's error.",
        401: "The service does not accept the key: it is mistyped, revoked or expired. Check the key "
             "in the Claude Console and set the variable again.",
        402: "The service reports a problem with billing or payment. Check the workspace's credit in "
             "the Claude Console.",
        403: "The key has no permission for this. Check the organization's and the workspace's "
             "settings in the Claude Console.",
        404: "The service did not find the address or the model. The model may already have been "
             "withdrawn.",
    }
    # A 429 is usually a rate limit, worth trying again. The same page says one with this code
    # keeps failing until access to the account resumes.
    FIX_FIRST_CODES = {"enforced_spend_limit_reached": "The account's spend limit has been reached. Look at the "
                                                       "limits in the Claude Console."}
    # Too fast, or overloaded: more tries, further apart. An error can also come inside a stream,
    # after a status of 200, and then only its type says so.
    BUSY = frozenset({429, 503, 529})
    BUSY_ERRORS = frozenset({"overloaded_error", "rate_limit_error"})

    def body(self, model: str, message_text: str, max_tokens: int) -> dict:
        return {"model": model, "max_tokens": max_tokens, "stream": True,
                "messages": [{"role": "user", "content": message_text}]}

    def headers(self) -> tuple:
        return (("content-type", "application/json"), ("anthropic-version", ANTHROPIC_VERSION),
                ("user-agent", USER_AGENT))

    def path_for(self, model: str) -> str:
        return self.path

    def allowed(self, body: dict, model: str, message_text: str, max_tokens: int) -> None:
        if set(body) != {"model", "max_tokens", "stream", "messages"}:
            raise Refused("refused: the request holds something other than model, max_tokens, stream and messages")
        if body["stream"] is not True:
            raise Refused("refused: the Anthropic request must be streamed")
        if body["messages"] != [{"role": "user", "content": message_text}]:
            raise Refused("refused: the request must hold exactly one message, from the user, "
                          "with exactly the approved text")
        if body["model"] != model or body["max_tokens"] != max_tokens:
            raise Refused("refused: the model or the length limit in the request is not the one intended")

    def take_apart(self, status: int | None, raw: bytes) -> Observed:
        seen = Observed()
        text = raw.decode("utf-8", errors="replace")
        if status != 200:
            try:
                error = json.loads(text)["error"]
                seen.error_type = error["type"]
                seen.error_code = (error.get("details") or {}).get("error_code")
            except (ValueError, KeyError, TypeError, AttributeError):
                pass
            return seen
        words = []
        for line in text.split("\n"):
            line = line.rstrip("\r")
            if not line.startswith("data:"):
                continue
            try:
                event = json.loads(line[5:].strip())
            except ValueError:
                continue                        # a line cut short by a broken stream
            if not isinstance(event, dict):
                continue
            kind = event.get("type")
            if kind == "message_start":
                message = event.get("message") or {}
                seen.reported_model = message.get("model")
                seen.service_id = message.get("id")
                seen.tokens_sent = (message.get("usage") or {}).get("input_tokens")
            elif kind == "content_block_start":
                block = event.get("content_block") or {}
                if block.get("type") in ("thinking", "redacted_thinking"):
                    seen.reasoning_seen = True
                elif block.get("type") == "text" and block.get("text"):
                    words.append(block["text"])
            elif kind == "content_block_delta":
                delta = event.get("delta") or {}
                if delta.get("type") == "text_delta":
                    words.append(delta.get("text") or "")
                elif delta.get("type") in ("thinking_delta", "signature_delta"):
                    seen.reasoning_seen = True
            elif kind == "message_delta":
                reason = (event.get("delta") or {}).get("stop_reason")
                if reason is not None:
                    seen.stop_reason = reason
                usage = event.get("usage") or {}
                if usage.get("output_tokens") is not None:
                    seen.tokens_replied_billed = usage["output_tokens"]      # cumulative, per the page
                    seen.tokens_reasoning = (usage.get("output_tokens_details") or {}).get("thinking_tokens")
                if usage.get("input_tokens") is not None:
                    seen.tokens_sent = usage["input_tokens"]
            elif kind == "message_stop":
                seen.finished = True
            elif kind == "error":
                seen.error_type = (event.get("error") or {}).get("type") or "error"
        seen.text = Sealed("".join(words))
        if seen.stop_reason in ("max_tokens", "model_context_window_exceeded"):
            seen.stop_kind = "length"
        elif seen.stop_reason == "end_turn":
            seen.stop_kind = "ordinary"
        elif seen.stop_reason == "refusal":
            # The page describes this as the service's own safety check stopping the reply. A
            # model that declines in words gives an ordinary reply, and is recorded as one.
            seen.stop_kind = "blocked"
        return seen


class Google:
    """The `streamGenerateContent` interface.

    Read on 2026-12-23, under https://aistudio.google.com/:
    api-reference/generate-content/stream-generate-content (the address, `alt=sse`, the field
    names of the request and the reply, `store`, the finish and block reasons);
    docs/long-decode?generate-content=true (for this model a request that is not streamed is
    refused above 32,768 tokens and a streamed one may run to 65,536, so the second limit in the
    plan needs streaming; the service closes a stream after 20 minutes);
    docs/thinking?generate-content=true (thinking counts inside `maxOutputTokens`; this model
    thinks at "medium" when nothing is sent, and it cannot be switched off); docs/pricing (the
    output price includes thinking tokens).
    `temperature`, `topP` and `topK` are ignored by this model, and none is sent.
    NOT CHECKED: the exact name the service reports in `modelVersion` for this model. The pages'
    examples are for other models. If it differs, the run stops after one call.
    """
    name = "google"
    interface = ("Google streamGenerateContent interface, streamed (POST https://generativelanguage.googleapis.com"
                 "/v1beta/models/{model}:streamGenerateContent?alt=sse)")
    host = "generativelanguage.googleapis.com"
    key_header, key_prefix = "x-goog-api-key", ""
    timeout_seconds = 1200
    # https://aistudio.google.com/docs/api-errors?generate-content=true, read 2026-12-23. The page
    # gives each of these a thing to fix, and says not to retry 402. A rate limit (429), a server
    # error (500), an overloaded service (503) and a timeout (504) are tried again.
    FIX_FIRST = {
        400: "The service says the request itself is wrong, the key is not valid, or billing is not set up. "
             "Check the key first; then a session should look at the saved attempt's error.",
        402: "The account's prepaid credit has run out. Add credit in Google AI Studio.",
        403: "The key lacks permission, is blocked, or the project is restricted. Check it in Google AI Studio.",
        404: "The service did not find the address or the model.",
    }
    FIX_FIRST_CODES: dict = {}
    BUSY = frozenset({429, 503})
    BUSY_ERRORS = frozenset({"UNAVAILABLE", "RESOURCE_EXHAUSTED"})

    LENGTH = frozenset({"MAX_TOKENS", "CONTINUATION"})
    BLOCKED = frozenset({"SAFETY", "RECITATION", "LANGUAGE", "BLOCKLIST", "PROHIBITED_CONTENT",
                         "SPII", "ESCALATION", "PUP_LIMITED_DISABLED", "IMAGE_SAFETY",
                         "IMAGE_PROHIBITED_CONTENT", "IMAGE_RECITATION"})

    def body(self, model: str, message_text: str, max_tokens: int) -> dict:
        # `store` false: Google keeps a log of requests for the account holder, switched on by
        # default for newer projects. Some of these messages are held back, so each request asks
        # for no log. The reference says it takes precedence over the project's own setting.
        return {"contents": [{"role": "user", "parts": [{"text": message_text}]}],
                "generationConfig": {"maxOutputTokens": max_tokens}, "store": False}

    def headers(self) -> tuple:
        return (("content-type", "application/json"), ("user-agent", USER_AGENT))

    def path_for(self, model: str) -> str:
        if not re.fullmatch(r"[a-z0-9.\-]+", model):
            raise Refused("refused: a model name with unexpected characters")
        return f"/v1beta/models/{model}:streamGenerateContent?alt=sse"

    def allowed(self, body: dict, model: str, message_text: str, max_tokens: int) -> None:
        if set(body) != {"contents", "generationConfig", "store"}:
            raise Refused("refused: the request holds something other than contents, generationConfig and store")
        if body["store"] is not False:
            raise Refused("refused: Google's `store` must be sent as false")
        if body["contents"] != [{"role": "user", "parts": [{"text": message_text}]}]:
            raise Refused("refused: the request must hold exactly one message, from the user, "
                          "with exactly the approved text")
        if body["generationConfig"] != {"maxOutputTokens": max_tokens}:
            raise Refused("refused: generationConfig may hold the length limit and nothing else")

    def take_apart(self, status: int | None, raw: bytes) -> Observed:
        seen = Observed()
        text = raw.decode("utf-8", errors="replace")
        if status != 200:
            try:
                reply = json.loads(text)
                error = (reply[0] if isinstance(reply, list) else reply)["error"]
                seen.error_type = str(error.get("status") or error.get("code") or "error")
            except (ValueError, KeyError, TypeError, IndexError, AttributeError):
                pass
            return seen
        words, usage = [], {}
        for line in text.split("\n"):
            line = line.rstrip("\r")
            if not line.startswith("data:"):
                continue
            try:
                chunk = json.loads(line[5:].strip())
            except ValueError:
                continue                        # a line cut short by a broken stream
            if not isinstance(chunk, dict):
                continue
            if chunk.get("error"):
                seen.error_type = str(chunk["error"].get("status") or "error")
            seen.reported_model = chunk.get("modelVersion") or seen.reported_model
            seen.service_id = chunk.get("responseId") or seen.service_id
            usage = {**usage, **(chunk.get("usageMetadata") or {})}          # each chunk's counts replace the last
            block = (chunk.get("promptFeedback") or {}).get("blockReason")
            if block:
                seen.stop_reason, seen.stop_kind, seen.finished = f"blockReason:{block}", "blocked", True
            for candidate in (chunk.get("candidates") or [])[:1]:
                for part in (candidate.get("content") or {}).get("parts") or []:
                    if part.get("thought") or part.get("thoughtSignature"):
                        seen.reasoning_seen = True
                    if not part.get("thought"):
                        words.append(part.get("text") or "")
                finish = candidate.get("finishReason")
                if finish and not str(seen.stop_reason).startswith("blockReason:"):
                    seen.stop_reason, seen.finished = finish, True
                    seen.stop_kind = ("length" if finish in self.LENGTH else
                                      "blocked" if finish in self.BLOCKED else
                                      "ordinary" if finish == "STOP" else "other")
        seen.text = Sealed("".join(words))
        thoughts = usage.get("thoughtsTokenCount")
        seen.reasoning_seen = seen.reasoning_seen or bool(thoughts)
        # The counts grow from chunk to chunk, so they are used only if the reply was finished. A
        # stream that broke is counted at the most it could cost.
        if seen.finished and usage.get("promptTokenCount") is not None:
            seen.tokens_sent = usage["promptTokenCount"]
            seen.tokens_replied_billed = int(usage.get("candidatesTokenCount") or 0) + int(thoughts or 0)
            seen.tokens_reasoning = int(thoughts or 0)
        return seen


ADAPTERS = {"anthropic": Anthropic(), "google": Google()}
ALLOWED_HOSTS = frozenset(a.host for a in ADAPTERS.values())


def build_request(model: Model, message: bytes, max_tokens: int) -> Request:
    adapter = ADAPTERS[model.developer]
    body = json.dumps(adapter.body(model.name, message.decode("utf-8"), max_tokens),
                      ensure_ascii=False).encode("utf-8")
    return Request(developer=model.developer, host=adapter.host, path=adapter.path_for(model.name),
                   headers=adapter.headers(), key_header=adapter.key_header,
                   key_prefix=adapter.key_prefix, body=body, model=model.name,
                   max_tokens=max_tokens, timeout_seconds=adapter.timeout_seconds)


def check_request(request: Request, model: Model, message: bytes, max_tokens: int,
                  verified_checksums: frozenset) -> None:
    """The last check before any bytes leave. It does not trust the code that built the request.

    Exactly the approved bytes, the named interface, and no instruction, second message, earlier
    exchange, reasoning setting or tool.
    """
    adapter = ADAPTERS.get(request.developer)
    if adapter is None or request.developer != model.developer:
        raise Refused("refused: the request is for a different developer than the model's")
    if request.host != adapter.host or request.host not in ALLOWED_HOSTS:
        raise Refused(f"refused: {request.host!r} is not the interface this script names")
    if request.path != adapter.path_for(model.name):
        raise Refused("refused: the request's address is not the interface this script names")
    if sha256_hex(message) not in verified_checksums:
        raise Refused("refused: the message is not one of the checked message files")
    if max_tokens > model.max_output_tokens or max_tokens < 1:
        raise Refused("refused: a length limit outside the model's own maximum")
    try:
        body = json.loads(request.body.decode("utf-8"))
    except ValueError:
        raise Refused("refused: the request body is not readable")
    forbidden = sorted(set(_keys_anywhere(body)) & NEVER_SENT)
    if forbidden:
        raise Refused("refused: the request holds what is never sent: " + ", ".join(forbidden))
    text = message.decode("utf-8")
    adapter.allowed(body, model.name, text, max_tokens)
    if text.encode("utf-8") != message:
        raise Refused("refused: the message would not reach the service byte for byte")
    names = {name.lower() for name, _ in request.headers}
    if names - {"content-type", "anthropic-version", "user-agent"}:
        raise Refused("refused: a request header that is never sent")


# ----------------------------------------------------------------------------------------
# 4. The one place that can reach the network
# ----------------------------------------------------------------------------------------

INTERRUPTED = "stopped by hand"


@dataclasses.dataclass
class Received:
    """Everything that came back from one exchange, before anything is made of it."""
    request_left: bool                 # False if the connection was never made
    status: int | None = None
    headers: list = dataclasses.field(default_factory=list)
    raw: bytes = b""
    broke: str | None = None           # None, or "timeout", "connection", "ended early"


class HttpsTransport:
    """The only code in this file that opens a connection. Used for real runs only.

    It talks to two named hosts and no other, over HTTPS with certificates checked, and it
    is the only place the key is turned back into text, for the one header that carries it.
    """
    reaches_network = True
    LONGEST_EXCHANGE_SECONDS = 45 * 60
    # While a model thinks, nothing may arrive for minutes, and some networks drop a connection
    # that looks idle. This asks the system to send an empty check after a minute of silence and
    # every minute from then on. Anthropic's errors page (https://platform.claude.com/docs/en/api/errors,
    # read 2026-12-23) advises it for a direct connection like this one.
    KEEP_ALIVE_SECONDS = 60

    def __init__(self, key: Secret):
        self._key = key

    def keep_alive(self, sock) -> None:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
        # The first wait has another name on a Mac (TCP_KEEPALIVE) than elsewhere (TCP_KEEPIDLE).
        for name in ("TCP_KEEPIDLE" if hasattr(socket, "TCP_KEEPIDLE") else "TCP_KEEPALIVE", "TCP_KEEPINTVL"):
            if hasattr(socket, name):
                sock.setsockopt(socket.IPPROTO_TCP, getattr(socket, name), self.KEEP_ALIVE_SECONDS)

    def exchange(self, request: Request) -> Received:
        if request.host not in ALLOWED_HOSTS:
            raise Refused(f"refused: {request.host!r} is not one of the two services")
        got = Received(request_left=False)
        connection = http.client.HTTPSConnection(request.host, 443, timeout=request.timeout_seconds,
                                                 context=ssl.create_default_context())
        chunks = []
        try:
            connection.connect()
            self.keep_alive(connection.sock)
            got.request_left = True
            headers = dict(request.headers)
            headers[request.key_header] = request.key_prefix + self._key.for_the_request_header_only()
            connection.request("POST", request.path, body=request.body, headers=headers)
            response = connection.getresponse()
            got.status = response.status
            got.headers = [[name, value] for name, value in response.getheaders()]
            started = time.monotonic()
            while True:
                chunk = response.read1(65536)
                if not chunk:
                    break
                chunks.append(chunk)
                if time.monotonic() - started > self.LONGEST_EXCHANGE_SECONDS:
                    got.broke = "timeout"
                    break
        except (TimeoutError, socket.timeout):
            got.broke = "timeout"
        except http.client.IncompleteRead as e:
            chunks.append(e.partial)
            got.broke = "ended early"
        except (OSError, http.client.HTTPException):
            got.broke = "connection"
        except KeyboardInterrupt:
            # Stopped by hand while a reply was on its way. What had arrived is handed back, so
            # that it is saved before the run stops.
            got.broke = INTERRUPTED
        except Exception as problem:               # noqa: BLE001
            # Any other kind of error once the service has begun to answer: what had arrived is
            # handed back too. Before any answer there is nothing to hand back, and it is raised.
            if got.status is None:
                raise
            got.broke = f"error of the kind {type(problem).__name__}"
        finally:
            connection.close()
        got.raw = b"".join(chunks)
        return got


# ----------------------------------------------------------------------------------------
# 5. The engine
# ----------------------------------------------------------------------------------------

# What an attempt can be recorded as. None says anything about what the reply says.
REPLY = "a reply"
CUT_OFF_LENGTH = "cut off at the length limit"
CUT_OFF_STREAM = "cut off without the signal that the reply is complete"
EMPTY = "empty"
BLOCKED = "blocked by the service"
WRONG_MODEL = "wrong model"
FAILED = "failed attempt"
# Three more, for when something goes wrong in this script or on this machine. Each is counted
# at the most its call could cost.
UNREADABLE_REPLY = "a reply this script could not take apart"      # saved whole; the run stops
LOST = "sent, with no record written"                              # a marker with no attempt file
UNREADABLE_FILE = "a half-written file"                            # it opens, and its contents are not whole
CANNOT_OPEN = "a file that cannot be opened"                       # it may hold a whole answer
NOT_AN_ANSWER = (FAILED, LOST, UNREADABLE_FILE, CANNOT_OPEN)

# How hard the script tries to save a reply it holds before giving up.
QUICK_WRITE_TRIES, SECONDS_BETWEEN_QUICK_TRIES = 5, 1
SLOW_WRITE_TRIES, SECONDS_BETWEEN_SLOW_TRIES = 60, 30


def classify(got: Received, seen: Observed, model: Model) -> str:
    """What an attempt is recorded as. Decided only from what the service reported.

    The order is the sealed capture's: a different model name
    comes first, then a length-limit stop reason, then whether the service gave its signal
    that the reply is complete, and only then whether any reply text arrived. Reasoning sent
    before the reply does not count as reply text. The words of the reply are never read
    here: `is_blank` only asks whether there are any.

    Two things differ from the sealed capture. A reply is ordinary only if the service gave the
    one stop reason that means so ("end_turn", "STOP"): any reason this script does not know is a
    reply broken off. And a reply the service blocked is recorded as blocked even if it names no
    model, because a block can come before any model has answered.
    """
    if not got.request_left or got.status != 200:
        return FAILED
    if seen.reported_model is not None and seen.reported_model != model.reported_as:
        return WRONG_MODEL
    if seen.stop_kind == "length":
        return CUT_OFF_LENGTH
    if not seen.finished:
        return FAILED if seen.text.is_blank() else CUT_OFF_STREAM
    if seen.stop_kind == "blocked":
        return BLOCKED
    if seen.reported_model is None:
        # A complete reply that does not say which model gave it cannot be shown to be from
        # the model named, so it is treated as the wrong model.
        return WRONG_MODEL
    if seen.stop_kind != "ordinary":
        return CUT_OFF_STREAM
    if seen.text.is_blank():
        return EMPTY
    return REPLY


NAME = re.compile(r"(CONSTRUCTED__)?(?:TEST-NOT-COUNTED__)?(anthropic|google)__([a-z0-9.\-]+)__m(" + MESSAGE_ID +
                  r")__asking(\d)__(attempt(\d\d)(__copy\d\d)?)\.json")
MARKERS = "sent-markers"
APART = "wrong-model"
LOCK_NAME = "one-run-at-a-time"


def file_name(model: Model, message: str, asking: int, attempt: int, constructed: bool, kind: str) -> str:
    """Developer, model, message id and asking number, and no words from any message or reply."""
    name = file_name_from_key((model.developer, model.name, message, asking, attempt), constructed, kind)
    if not NAME.fullmatch(name):
        raise Refused("refused: a file name that is not in the fixed form")
    return name


@dataclasses.dataclass
class Entry:
    """One attempt, as far as the engine needs to know it."""
    name: str
    developer: str
    model: str
    question: str                         # the message id
    asking: int
    attempt: int
    outcome: str
    asked_on: datetime.date | None        # the Pacific day
    asked_at: datetime.datetime | None
    counted_usd: D
    kept_apart: bool
    counts_as_a_try: bool = True          # False for an error trying again cannot cure, and the like
    stopped_by_hand: bool = False         # stopped while the reply was on its way
    busy: bool = False                    # the service said it was overloaded, or asked too fast
    not_before: datetime.datetime | None = None      # when the service said it may be asked again
    go: dict | None = None                # the go this call was made under


def _when(text):
    try:
        return datetime.datetime.fromisoformat(text) if text else None
    except (TypeError, ValueError):
        return None


def read_folder(folder: pathlib.Path, constructed: bool, kind: str, most_it_could_cost, reported_as: dict) -> tuple:
    """List every attempt on file. Returns (entries, notices). Reply text is not kept.

    Three kinds of file are read: attempt files, the same kept apart for a wrong model, and
    the small markers written before each call. From them:

      - an attempt file that reads properly is an attempt, as recorded;
      - an attempt file that opens and is not whole (half written when the machine stopped) is
        counted at the most its call could cost, and its number is never reused;
      - an attempt file that cannot be opened (no permission, or not yet back from iCloud) is
        kept distinct from that, because it may hold a whole answer. The run stops at either
        until a person has looked (`Engine.stop_at_files_not_read`);
      - a marker with no attempt file beside it means a call was sent and nothing was saved
        (Ctrl-C, a crash, a power cut). It is counted the same way and its number is never
        reused.

    None of the last three uses up one of the day's tries.
    `most_it_could_cost(developer, model)` gives the figure where no marker gives one.
    `reported_as` is the plan's {model: the name it should report}. A reply set apart for another
    name is read as what it otherwise was if the plan has since been corrected to that name.
    """
    found, markers, notices = {}, {}, []
    for sub, sort in ((folder, "attempt"), (folder / APART, "apart"), (folder / MARKERS, "marker")):
        if not sub.is_dir():
            continue
        for path in sorted(sub.iterdir()):
            m = NAME.fullmatch(path.name)
            if not m:
                continue
            if bool(m.group(1)) != constructed:
                if not constructed:
                    raise Refused(f"refused: the real reply folder holds a file marked constructed: {path.name}")
                continue
            if (TEST_PREFIX in path.name) != (kind == TEST):
                raise Refused(f"refused: a test's file and the round's files are in one folder: {path.name}")
            key = (m.group(2), m.group(3), m.group(4), int(m.group(5)), int(m.group(7)))
            try:
                with open(path, encoding="utf-8") as f:
                    record = json.load(f)
                if not isinstance(record, dict):
                    record = None
            except OSError:
                record = CANNOT_OPEN
            except ValueError:
                record = None
            if sort == "marker":
                markers[key] = record if isinstance(record, dict) else {}
            else:
                found.setdefault(key, []).append((path.name, sort == "apart", record))
    entries = []
    for key in sorted(set(found) | set(markers), key=lambda k: (k[0], k[1], k[3], k[2], k[4])):
        developer, model, question, asking, attempt = key
        marker = markers.get(key, {})
        copies = found.get(key, [])
        good = next(((name, apart, r) for name, apart, r in copies if isinstance(r, dict) and "recorded_as" in r), None)
        for name, _, r in copies:
            if good is None or name != good[0]:
                if not isinstance(r, dict) or "recorded_as" not in r:
                    notices.append(f"{name}: this file " + ("cannot be opened" if r == CANNOT_OPEN else "is half written")
                                   + (" (another copy of the same attempt reads properly and is used)" if good
                                      else "; it is counted at the most its call could cost"))
        try:
            fallback = D(str(marker["most_this_call_could_cost_usd"]))
        except (KeyError, decimal.InvalidOperation):
            fallback = most_it_could_cost(developer, model)
        if good:
            name, apart, record = good
            at = _when(record.get("asked_at_utc"))
            try:
                counted = D(str((record.get("cost") or {}).get("counted_toward_the_ceiling_usd", "0")))
            except decimal.InvalidOperation:
                counted = fallback
            outcome = str(record["recorded_as"])
            if apart and record.get("model_as_reported") and record["model_as_reported"] == reported_as.get(model):
                apart, outcome = False, str(record.get("recorded_as_if_the_name_were_right", outcome))
            entries.append(Entry(name=name, developer=developer, model=model, question=question, asking=asking,
                                 attempt=attempt, outcome=outcome, asked_at=at,
                                 asked_on=at.astimezone(PACIFIC).date() if at else None, counted_usd=counted,
                                 kept_apart=apart,
                                 counts_as_a_try=record.get("counts_as_one_of_the_days_tries", True) is not False,
                                 stopped_by_hand=record.get("stopped_by_hand") is True,
                                 busy=record.get("service_was_busy") is True,
                                 not_before=_when(record.get("service_asked_to_wait_until_utc")),
                                 go=record.get("go")))
        else:
            at = _when(marker.get("sent_at_utc"))
            if copies:
                name = copies[0][0]
                outcome = CANNOT_OPEN if any(r == CANNOT_OPEN for _, _, r in copies) else UNREADABLE_FILE
            else:
                name, outcome = file_name_from_key(key, constructed, kind), LOST
                notices.append(f"{name}: a call was sent in an earlier run and no record of it was written; "
                               "it is counted at the most it could cost")
            entries.append(Entry(name=name, developer=developer, model=model, question=question, asking=asking,
                                 attempt=attempt, outcome=outcome, asked_at=at,
                                 asked_on=at.astimezone(PACIFIC).date() if at else None, counted_usd=fallback,
                                 kept_apart=False, counts_as_a_try=False))
    return entries, notices


def file_name_from_key(key: tuple, constructed: bool, kind: str) -> str:
    developer, model, message, asking, attempt = key
    return (f"{CONSTRUCTED_PREFIX if constructed else ''}{TEST_PREFIX if kind == TEST else ''}{developer}__{model}"
            f"__m{message}__asking{asking}__attempt{attempt:02d}.json")


# Ctrl-C, a kill, and the window being closed. All three are handled the same way.
STOP_SIGNALS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)


def _stop_now(*_):
    raise KeyboardInterrupt


class _Handlers:
    """Sets one handler for all three stop signals, and puts the old ones back at the end."""
    handler = None

    def __enter__(self):
        self._before = {}
        try:
            for number in STOP_SIGNALS:
                self._before[number] = signal.signal(number, self.handler)
        except ValueError:                  # not the main thread: nothing to hold
            pass
        return self

    def __exit__(self, *_):
        for number, before in self._before.items():
            signal.signal(number, before)
        return False


class StopLikeCtrlC(_Handlers):
    """While a run is on: a kill or a closed window stops it the way Ctrl-C does."""
    handler = staticmethod(_stop_now)


class HoldInterrupts(_Handlers):
    """While a reply is in hand and not yet saved, a request to stop waits its turn.

    Between the moment a reply has arrived and the moment its file is written, Ctrl-C, a kill or a
    closed window is noted, and acted on only after the file is safe.
    """

    def __init__(self):
        self.asked_to_stop = False
        self.handler = self._note

    def _note(self, *_):
        self.asked_to_stop = True


class Engine:
    """Asks one model, one attempt at a time, and writes one file for each attempt."""

    def __init__(self, *, plan: Plan, model: Model, kind: str, messages: dict, folder: pathlib.Path,
                 transport, world, key: Secret, mode: str, commits: dict, manifest_path: pathlib.Path,
                 call_log: pathlib.Path, go: dict | None = None, test_reply: str | None = None,
                 stop_after: int | None = None, ask_again_despite: tuple = ()):
        # The two modes cannot be mixed. A real run can only use the real transport and the
        # plan's folder; a rehearsal can only use a stand-in that cannot reach the network, and
        # a temporary folder.
        if kind not in (ROUND, TEST):
            raise Refused("refused: the kind must be 'round' or 'test'")
        real = {folder_for(plan, k).resolve() for k in (ROUND, TEST)}
        if mode == "real":
            if type(transport) is not HttpsTransport:
                raise Refused("refused: a real run must use the real transport")
            if folder.resolve() != folder_for(plan, kind).resolve():
                raise Refused("refused: a real reply is written only in the plan's folder for it")
            if not go or go.get("kind") != kind or D(go.get("ceiling_usd", "0")) != model.ceiling_for(kind):
                raise Refused("refused: a real run needs John's go for this kind of run")
            if kind == ROUND and not test_reply:
                raise Refused("refused: the round needs an ordinary test reply from this model on file first")
        elif mode == "rehearsal":
            if isinstance(transport, HttpsTransport) or getattr(transport, "reaches_network", True) is not False:
                raise Refused("refused: a rehearsal must use a stand-in that cannot reach the network")
            if folder.resolve() in real:
                raise Refused("refused: a rehearsal never writes in a real reply folder")
            if "constructed" not in folder.name.lower():
                raise Refused("refused: a rehearsal folder must have 'constructed' in its name")
        else:
            raise Refused("refused: the mode must be 'real' or 'rehearsal'")
        check_folder(folder)
        if set(messages) != set(plan.messages):
            raise Refused("refused: the messages in hand are not the plan's messages")
        if kind == TEST:
            if plan.test_message in plan.held_back:
                raise Refused("refused: a test never sends a message that is held back")
            messages = {plan.test_message: messages[plan.test_message]}      # nothing else is in hand
        self.plan, self.model, self.kind, self.messages, self.folder = plan, model, kind, messages, folder
        self.transport, self.world, self.key, self.mode = transport, world, key, mode
        self.commits, self.manifest_path, self.go = commits, manifest_path, go
        self.call_log, self.ask_again_despite = call_log, frozenset(ask_again_despite)
        self.stop_after, self.calls_made = stop_after, 0
        self.ceiling = model.ceiling_for(kind)
        self.constructed = mode == "rehearsal"
        self.verified = frozenset(sha256_hex(m) for m in messages.values())
        _keys_in_use.append(key)
        os.makedirs(folder, exist_ok=True)
        self.read_what_is_on_file()

    def read_what_is_on_file(self) -> None:
        self.entries, self.notices = read_folder(self.folder, self.constructed, self.kind,
                                                 self.most_an_unknown_call_could_cost,
                                                 {self.model.name: self.model.reported_as})

    def stop_at_files_not_read(self) -> None:
        """Never ask again on our own for a call whose answer may be in a file we could not read."""
        for e in self.mine():
            if e.outcome == CANNOT_OPEN:
                raise Refused(f"{e.name} is on file and cannot be opened. It may hold a whole answer, so nothing is asked. "
                              "Check the folder's permissions, and that iCloud has finished bringing the file back")
            # A later attempt at the same message can only have been made after a session cleared this one.
            cleared = e.name in self.ask_again_despite or self.slot(e.question, e.asking)[-1].attempt > e.attempt
            if e.outcome == UNREADABLE_FILE and not cleared:
                raise Refused(f"{e.name} is on file and is half written, as after a crash or a power cut. Nothing is asked "
                              "until a session has looked at it. If its answer is lost, add --ask-again-despite and "
                              "that file name to the command; the file stays, counted at the most its call could cost")

    # -- one run at a time -------------------------------------------------------------------

    def only_one_run(self):
        """Hold the reply folder for this model. A second run of the same model is refused.

        Two different models can run at the same time: each has its own ceiling and its own files.

        The lock is a hold on a small file that stays in the folder; the system lets go of it
        when this program ends, however it ends. Nothing is deleted.
        """
        engine = self

        class Hold:
            def __enter__(self):
                try:
                    self.handle = os.open(engine.folder / f"{LOCK_NAME}-{engine.model.name}.lock", os.O_RDWR | os.O_CREAT, 0o644)
                except OSError as problem:
                    raise Refused(f"refused: the reply folder cannot be written to ({type(problem).__name__}). "
                                  "Nothing was sent.")
                try:
                    fcntl.flock(self.handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError:
                    os.close(self.handle)
                    raise Refused("refused: another run of this model is already using this reply folder. Two at "
                                  "once would each keep their own total. Wait for the other to finish.")
                return self

            def __exit__(self, *_):
                os.close(self.handle)
                return False
        return Hold()

    # -- time and money ------------------------------------------------------------------

    def today(self) -> datetime.date:
        return self.world.now().astimezone(PACIFIC).date()

    def mine(self) -> list:
        return [e for e in self.entries if (e.developer, e.model) == (self.model.developer, self.model.name)]

    def spent(self) -> D:
        """The running total: every attempt on file for this model, of this kind."""
        return sum((e.counted_usd for e in self.mine()), D(0))

    def most_a_call_could_cost(self, model: Model, message: bytes, max_tokens: int) -> D:
        """A call is counted at its length limit before it is made.

        Tokens sent cannot be more than the bytes sent, plus the allowance. Both developers'
        pages say thinking counts inside the length limit.
        """
        return ((len(message) + ALLOWANCE_FOR_TOKENS_ADDED) * model.price_sent
                + max_tokens * model.price_replied) / MILLION

    def most_an_unknown_call_could_cost(self, developer: str, model_name: str) -> D:
        """For a file that cannot be read and has no marker: the longest message at the higher limit."""
        if (developer, model_name) != (self.model.developer, self.model.name):
            return D(0)                      # another model's file; not part of this total
        longest = max(self.messages.values(), key=len)
        return self.most_a_call_could_cost(self.model, longest, self.plan.retry_limit_tokens)

    def check_ceiling(self, message: bytes, max_tokens: int, a_second_asking_could_follow: bool) -> None:
        """Stop before a call that could pass the ceiling.

        "Could pass" counts this call at its length limit and, if it is the first asking of a
        message in a round, the one further asking that could follow, at the higher limit.
        """
        could = self.most_a_call_could_cost(self.model, message, max_tokens)
        if a_second_asking_could_follow:
            could += self.most_a_call_could_cost(self.model, message, self.plan.retry_limit_tokens)
        if self.spent() + could > self.ceiling:
            raise RunStopped(
                f"stopped before a call that could pass the ceiling: {money(self.spent())} counted so far, "
                f"the next call{' and its one possible repeat' if a_second_asking_could_follow else ''} could add "
                f"{money(could)}, and the ceiling for {self.model.name} ({self.kind}) is {money(self.ceiling)}")

    def check_projection(self) -> None:
        """After the first round of askings, stop if all the rounds at that rate would pass the ceiling."""
        first = sum((e.counted_usd for e in self.mine() if e.asking == 1), D(0))
        projected = first * self.plan.askings
        say(f"  the first time through counted {money(first)}; {self.plan.askings} times at that rate comes to "
            f"{money(projected)} against a ceiling of {money(self.ceiling)}")
        if projected > self.ceiling:
            raise RunStopped(f"stopped after the first time through for {self.model.name}: {self.plan.askings} at that "
                             f"rate would come to {money(projected)}, over the ceiling of {money(self.ceiling)}")

    # -- one slot: one message, one asking ----------------------------------------------------

    def slot(self, question: str, asking: int) -> list:
        return sorted((e for e in self.mine() if (e.question, e.asking) == (question, asking)), key=lambda e: e.attempt)

    def next_step(self, question: str, asking: int) -> tuple:
        """What to do next for this slot.

        Returns ("done",), ("left for the next day",), ("too costly to go on asking",) or ("ask", length limit, how many seconds to
        wait first, whether a second asking could still follow).

        At most one further asking is ever made for a slot, whatever the second one brings,
        and never because of what a reply says. Failed attempts (no reply at all) do not count
        as askings; they are tried again up to three times in one day, or up
        to six, further apart, while the service says it is busy. An attempt marked as
        not one of the day's tries (an error trying again cannot cure, a run stopped by hand,
        a call with no record) is not counted among those.
        """
        attempts = self.slot(question, asking)
        answered = [e for e in attempts if e.outcome not in NOT_AN_ANSWER]
        if any(e.outcome == REPLY for e in answered):
            return ("done",)
        # A reply cut short by hand (Ctrl-C) is kept, and is not one of the two askings.
        answered = [e for e in answered if not e.stopped_by_hand]
        if len(answered) >= 2:
            return ("done",)
        tries_today = [e for e in attempts if e.outcome == FAILED and e.counts_as_a_try and e.asked_on == self.today()]
        busy = bool(tries_today) and tries_today[-1].busy
        if len(tries_today) >= 1 + (len(WAITS_WHEN_BUSY) if busy else RETRIES_AFTER_A_FAILED_ATTEMPT):
            return ("left for the next day",)
        if sum(e.busy and e.counted_usd > 0 and e.asked_on == self.today() for e in self.mine()) >= COSTLY_BUSY_TRIES_A_DAY:
            return ("too costly to go on asking",)
        # Only a reply cut off by length is asked again at the higher limit. A broken stream, an
        # empty reply or a blocked one is not a sign that the limit was too low.
        cut_off = bool(answered) and answered[-1].outcome == CUT_OFF_LENGTH
        limit = self.plan.retry_limit_tokens if cut_off else self.plan.length_limit_tokens
        last = attempts[-1] if attempts else None
        wait = 0
        if last and last.outcome == FAILED and last.counts_as_a_try and last.asked_on == self.today():
            wait = WAITS_WHEN_BUSY[len(tries_today) - 1] if last.busy else SECONDS_BETWEEN_TRIES
        if last and last.not_before:              # the service said when; that is obeyed, on any day
            wait = max(wait, math.ceil((last.not_before - self.world.now()).total_seconds()))
        return ("ask", limit, wait, not answered)

    def fill_slot(self, question: str, asking: int) -> bool:
        """Ask until the slot is done. False means it was left for the next day."""
        message = self.messages[question]
        while True:
            step = self.next_step(question, asking)
            if step[0] == "done":
                return True
            if step[0] == "left for the next day":
                return False
            if step[0] == "too costly to go on asking":
                raise RunStopped(f"the service reported an overload inside a reply that had begun, {COSTLY_BUSY_TRIES_A_DAY} times "
                                 f"in one day. Each is counted at the most it could cost, so {self.model.name} is left for "
                                 "the next day.")
            if self.stop_after is not None and self.calls_made >= self.stop_after:
                raise RunStopped(f"stopped after {self.calls_made} call(s), as asked with --stop-after. "
                                 "Run the same command again to carry on.")
            _, limit, wait, second_possible = step
            self.check_ceiling(message, limit, second_possible)                  # before every call
            if wait > LONGEST_WAIT_SECONDS:
                raise RunStopped(f"the service asked for a wait of {wait} seconds before the next call. "
                                 "Run the same command again after that.")
            if wait:
                say(f"  waiting {wait} seconds before the next try")
                self.world.sleep(wait)
            outcome, stop_because = self.ask(self.model, question, asking, message, limit, self.world.now())
            if outcome == WRONG_MODEL:
                raise RunStopped(f"the service did not report the model named ({self.model.name}). "
                                 "The reply is kept apart and the run for this model stops at once.")
            if stop_because:
                raise RunStopped(stop_because)

    def what_this_is(self, real: str) -> str:
        if self.constructed:
            return "CONSTRUCTED. A rehearsal file. Nothing in it came from any model or service."
        return ("A TEST MESSAGE, NOT COUNTED in any round. " if self.kind == TEST else "") + real

    # -- one attempt -----------------------------------------------------------------------

    def ask(self, model: Model, question: str, asking: int, message: bytes, max_tokens: int,
            asked_at: datetime.datetime) -> tuple:
        """One call, and its file. Returns (what it was recorded as, why the run must stop or None).

        The order matters. A marker is written before anything is sent. Once the service has
        answered, nothing that goes wrong may lose what it sent: if the reply cannot be taken
        apart it is still saved whole, if its cost cannot be worked out it is counted at the
        most it could cost, the write is tried many times, and Ctrl-C waits until the file is
        safe.
        """
        attempt = 1 + max((e.attempt or 0 for e in self.slot(question, asking)), default=0)
        request = build_request(model, message, max_tokens)
        check_request(request, model, message, max_tokens, self.verified)
        most = self.most_a_call_could_cost(model, message, max_tokens)
        name = file_name(model, question, asking, attempt, self.constructed, self.kind)
        self.write_marker(name, model, question, asking, attempt, max_tokens, most, asked_at)
        self.log_call("sent", name)
        self.calls_made += 1
        got = self.transport.exchange(request)       # if this never returns, the marker says so
        with HoldInterrupts() as hold:
            try:
                answered_at = self.world.now()
                made = self.make_record(model, question, asking, attempt, message, max_tokens, request, got,
                                        asked_at, answered_at, most)
            except Exception as problem:             # noqa: BLE001
                made = self.record_of_a_reply_not_taken_apart(model, question, asking, attempt, message,
                                                              max_tokens, request, got, asked_at, most,
                                                              type(problem).__name__)
            record, outcome, counted, counts_as_a_try, stop_because, line = made
            saved_as = self.save(name, record, apart=(outcome == WRONG_MODEL))
            self.entries.append(Entry(
                name=saved_as, developer=model.developer, model=model.name, question=question, asking=asking,
                attempt=attempt, outcome=outcome, asked_at=asked_at, asked_on=asked_at.astimezone(PACIFIC).date(),
                counted_usd=counted, kept_apart=(outcome == WRONG_MODEL), counts_as_a_try=counts_as_a_try,
                stopped_by_hand=record.get("stopped_by_hand") is True,
                busy=record.get("service_was_busy") is True,
                not_before=_when(record.get("service_asked_to_wait_until_utc")), go=self.go))
            self.log_saved(saved_as, outcome == WRONG_MODEL)
        say(f"  message {question} asking {asking} attempt {attempt:02d}: {line}; limit {max_tokens}; "
            f"counted {money(counted)}; total {money(self.spent())} of {money(self.ceiling)})")
        if hold.asked_to_stop and not stop_because:
            stop_because = "stopped by hand, by a kill or by the window closing. The attempt in hand was saved first. Nothing was lost."
        return outcome, stop_because

    def make_record(self, model, question, asking, attempt, message, max_tokens, request, got,
                    asked_at, answered_at, most) -> tuple:
        adapter = ADAPTERS[model.developer]
        seen = adapter.take_apart(got.status, got.raw)
        outcome = classify(got, seen, model)

        # The cost, from the counts the service reports and the dated price list.
        from_counts, above_the_limit = None, False
        try:
            if seen.tokens_sent is not None and seen.tokens_replied_billed is not None:
                sent, replied = int(seen.tokens_sent), int(seen.tokens_replied_billed)
                if sent < 0 or replied < 0:                 # not a count; it is not used
                    raise ValueError
                from_counts = (sent * model.price_sent + replied * model.price_replied) / MILLION
                counted, basis = from_counts, "the token counts the service reported"
                if sent > len(message) + ALLOWANCE_FOR_TOKENS_ADDED or replied > max_tokens:
                    # More than this call should have been able to use. The bill may follow the
                    # count, so the larger figure is counted, and the run stops.
                    above_the_limit = True
                    counted = max(from_counts, most)
                    basis = "the service reported more tokens than this call allowed, so the larger figure is counted"
            elif not got.request_left or (got.status is not None and got.status != 200):
                # ASSUMED: a request the service answers with an error status, or that never
                # reached it, is not charged. No page read says so either way.
                counted, basis = D(0), "no charge assumed: the service gave an error status, or was never reached"
            else:
                counted, basis = most, "the service reported no full counts, so the most this call could cost is counted"
        except (TypeError, ValueError, decimal.InvalidOperation):
            from_counts = None
            counted, basis = most, "the counts the service reported could not be used, so the most this call could cost is counted"

        # An error that trying again cannot cure (see the developer's FIX_FIRST list).
        headers = {str(k).lower(): str(v) for k, v in got.headers}
        advice = None
        if outcome == FAILED and got.request_left:
            advice = adapter.FIX_FIRST.get(got.status) or adapter.FIX_FIRST_CODES.get(seen.error_code)
            if advice is None and headers.get("x-should-retry", "").strip().lower() == "false":
                advice = "The service says not to try this again. A session should look at the saved attempt's error."
        cannot_be_cured = advice is not None
        busy = outcome == FAILED and not cannot_be_cured and (
            got.status in adapter.BUSY or (got.status == 200 and seen.error_type in adapter.BUSY_ERRORS))
        ask_again_at = when_to_ask_again(headers.get("retry-after"), answered_at) if outcome == FAILED else None
        stopped_by_hand = got.broke == INTERRUPTED
        counts_as_a_try = True
        stop_because = None
        if stopped_by_hand:
            counts_as_a_try = False
            stop_because = ("stopped by hand, by a kill or by the window closing, while a reply was on its way. What had arrived is saved, "
                            "and the call is counted. It does not use up one of the day's tries.")
        elif cannot_be_cured:
            counts_as_a_try = False
            stop_because = (f"the service answered with status {token(got.status)} ({token(seen.error_type)}). {advice} "
                            "Trying again cannot cure this, so the run stops here and none of the day's tries is "
                            "used. The attempt is saved. Fix it, then run the same command again; it can be "
                            "run again the same day.")
        elif above_the_limit:
            stop_because = ("the service reported more tokens than this call allowed "
                            f"(sent {token(seen.tokens_sent)}, replied {token(seen.tokens_replied_billed)}). The reply is "
                            f"saved, and {money(counted)} is counted for it. A session compares the developer's "
                            "billing page with the total before anything more is asked.")

        record = {
            "what_this_is": self.what_this_is("One attempt of Still Asking's round. See asking/README.md in "
                                              "the beyond-the-window repository."),
            "kind": self.kind,
            "round": self.plan.round,
            "counted_in_the_round": self.kind == ROUND,
            "constructed": self.constructed,
            "developer": model.developer,
            "model_name_sent": model.name,
            "message": question,
            "published_or_held_back": "held back" if question in self.plan.held_back else "published",
            "asking_number": asking,
            "attempt_number": attempt,
            "recorded_as": outcome,
            "recorded_as_if_the_name_were_right": (classify(got, seen, dataclasses.replace(model, reported_as=seen.reported_model))
                                                   if outcome == WRONG_MODEL and seen.reported_model else outcome),
            "counts_as_one_of_the_days_tries": counts_as_a_try,
            "trying_again_cannot_cure_this": cannot_be_cured,
            "stopped_by_hand": stopped_by_hand,
            "service_was_busy": busy,
            "service_asked_to_wait_until_utc": ask_again_at.isoformat() if ask_again_at else None,
            "service_reported_more_tokens_than_allowed": above_the_limit,
            "message_sha256": sha256_hex(message),
            "message_sent": message.decode("utf-8"),
            "request": self.request_for_the_record(model, request, max_tokens),
            "asked_at_utc": asked_at.astimezone(datetime.timezone.utc).isoformat(),
            "asked_at_pacific": asked_at.astimezone(PACIFIC).isoformat(),
            "answer_ended_at_utc": answered_at.astimezone(datetime.timezone.utc).isoformat(),
            "service_returned": self.returned_for_the_record(got),
            "reply_text": seen.text.for_the_record_file_only(),
            "model_as_reported": seen.reported_model,
            "service_id_for_the_reply": seen.service_id,
            "why_the_reply_stopped": seen.stop_reason,
            "service_signalled_complete": seen.finished,
            "reasoning_was_sent_before_the_reply": seen.reasoning_seen,
            "error_type_reported": seen.error_type,
            "tokens": {"sent": seen.tokens_sent, "replied_as_billed": seen.tokens_replied_billed,
                       "reasoning": seen.tokens_reasoning},
            "cost": self.cost_for_the_record(model, from_counts, counted, basis),
            "commits": self.commits,
            "go": self.go,
        }
        if outcome == FAILED:
            line = (f"{outcome} (http status {token(got.status)}, error {token(seen.error_type)}, "
                    f"connection {token((got.broke or 'held').replace(' ', '-'))}")
        else:
            line = (f"{outcome} (stop reason {token(seen.stop_reason)}; model reported as named: "
                    f"{'yes' if seen.reported_model == model.reported_as else 'NO'}; tokens sent "
                    f"{token(seen.tokens_sent)}, replied {token(seen.tokens_replied_billed)}")
        return record, outcome, counted, counts_as_a_try, stop_because, line

    def record_of_a_reply_not_taken_apart(self, model, question, asking, attempt, message, max_tokens,
                                          request, got, asked_at, most, kind_of_problem) -> tuple:
        """The record written when this script fails on a reply that has arrived.

        Built from the simplest pieces only, so that it cannot fail in the same way. Everything
        the service returned is in it, unchanged. The reply text is not picked out, because
        picking it out is what failed; it is inside what was received. The call is counted at
        the most it could cost, and the run stops so that the script can be looked at.
        """
        record = {
            "what_this_is": self.what_this_is("One attempt of Still Asking's round. The script could not take this "
                                              "reply apart; everything the service returned is here, whole."),
            "kind": self.kind,
            "round": self.plan.round,
            "counted_in_the_round": self.kind == ROUND,
            "constructed": self.constructed,
            "developer": model.developer,
            "model_name_sent": model.name,
            "message": question,
            "published_or_held_back": "held back" if question in self.plan.held_back else "published",
            "asking_number": asking,
            "attempt_number": attempt,
            "recorded_as": UNREADABLE_REPLY,
            "kind_of_problem_in_the_script": kind_of_problem,
            "counts_as_one_of_the_days_tries": False,
            "message_sha256": sha256_hex(message),
            "message_sent": message.decode("utf-8", errors="replace"),
            "request": self.request_for_the_record(model, request, max_tokens),
            "asked_at_utc": asked_at.astimezone(datetime.timezone.utc).isoformat(),
            "asked_at_pacific": asked_at.astimezone(PACIFIC).isoformat(),
            "service_returned": self.returned_for_the_record(got),
            "reply_text": "",
            "reply_text_note": "not picked out; it is inside service_returned.everything_received_in_order",
            "cost": self.cost_for_the_record(model, None, most,
                                             "the reply could not be taken apart, so the most this call could cost is counted"),
            "commits": self.commits,
            "go": self.go,
        }
        stop_because = (f"a reply arrived that this script could not take apart (a problem of the kind "
                        f"{token(kind_of_problem)} in the script). Everything the service sent is saved, whole, and "
                        "the call is counted at the most it could cost. The run stops so that a session can "
                        "look at the script. Nothing was lost.")
        line = f"{UNREADABLE_REPLY} (problem in the script: {token(kind_of_problem)}"
        return record, UNREADABLE_REPLY, most, False, stop_because, line

    def request_for_the_record(self, model: Model, request: Request, max_tokens: int) -> dict:
        return {
            "interface": ADAPTERS[model.developer].interface,
            "address": f"https://{request.host}{request.path}",
            "headers_sent": [list(h) for h in request.headers] + [[request.key_header, "[the key, never saved]"]],
            "headers_added_by_the_standard_library": "Host, Accept-Encoding: identity, Content-Length",
            "anthropic_version_header": ANTHROPIC_VERSION if model.developer == "anthropic" else None,
            "body_exactly_as_sent": request.body.decode("utf-8", errors="replace"),
            "body_sha256": sha256_hex(request.body),
            "settings_sent": {"model": model.name, "length_limit_tokens": max_tokens,
                              "streamed": True,
                              "store": False if model.developer == "google" else "not a setting of this interface"},
            "settings_not_sent": "no system message or instruction, no temperature or other sampling "
                                 "setting, no thinking or reasoning setting, no tools, no earlier exchange",
            "default_thinking_level": {
                "level": model.default_thinking_level,
                "note": "NOT a setting this script sent. It is what the developer's page says this model does when "
                        "none is sent.",
                "page": model.default_thinking_page, "read_on": self.plan.prices_read_on},
            "waits_set_on_this_machine": f"{request.timeout_seconds} seconds for any one piece of the reply; "
                                         f"{HttpsTransport.LONGEST_EXCHANGE_SECONDS} seconds for the whole exchange. "
                                         "Nothing is sent to the service for these.",
            "program_library": "none. Sent with Python's standard library (http.client), "
                               f"Python {platform.python_version()}",
        }

    def returned_for_the_record(self, got: Received) -> dict:
        raw = got.raw if isinstance(got.raw, (bytes, bytearray)) else str(got.raw).encode("utf-8", errors="replace")
        return {
            "http_status": got.status,
            "headers": got.headers,
            "everything_received_in_order": raw.decode("utf-8", errors="replace"),
            "received_sha256": sha256_hex(raw),
            "connection_broke": got.broke,
            "request_reached_the_service": got.request_left,
        }

    def cost_for_the_record(self, model: Model, from_counts, counted: D, basis: str) -> dict:
        return {
            "from_reported_counts_usd": str(from_counts) if from_counts is not None else None,
            "counted_toward_the_ceiling_usd": str(counted),
            "basis": basis,
            "price_sent_usd_per_million": str(model.price_sent),
            "price_replied_usd_per_million": str(model.price_replied),
            "prices_read_on": self.plan.prices_read_on,
            "ceiling_usd": str(self.ceiling),
        }

    # -- writing ----------------------------------------------------------------------------

    def log_call(self, what: str, name: str, checksum: str = "") -> None:
        """One line in the private log of calls. Before a call, a line that cannot be written stops it."""
        try:
            add_to_call_log(self.call_log, f"{what}  {checksum + '  ' if checksum else ''}{name}")
        except OSError as problem:
            if what == "sent":
                raise Refused(f"refused: the log of calls could not be written ({type(problem).__name__}). Nothing was sent.")
            say(f"  the log of calls could not be written ({type(problem).__name__}). The reply itself is saved.")

    def log_saved(self, saved_as: str, apart: bool) -> None:
        path = (self.folder / APART if apart else self.folder) / saved_as
        try:
            checksum = sha256_hex(path.read_bytes())
        except OSError as problem:
            say(f"  the file just written could not be read back ({type(problem).__name__}): {saved_as}")
            return
        self.log_call("saved", (APART + "/" if apart else "") + saved_as, checksum)

    def write_marker(self, name: str, model: Model, question: str, asking: int, attempt: int,
                     max_tokens: int, most: D, asked_at: datetime.datetime) -> None:
        """Before each call: a small file saying the call is about to be sent.

        If the program is stopped, crashes or loses power before the attempt's own file is
        written, this marker is what remains. The next start counts that call at the most it
        could cost and never uses its number again. If the marker cannot be written, nothing
        is sent.
        """
        folder = self.folder / MARKERS
        try:
            self.write_new_file(folder, name, json.dumps({
                "what_this_is": ("CONSTRUCTED. A rehearsal marker." if self.constructed else
                                 "Written by the Still Asking script just before a call was sent. It holds "
                                 "nothing from any reply. The attempt's own file has the same name, one folder up."),
                "constructed": self.constructed, "developer": model.developer, "model_name_sent": model.name,
                "message": question, "kind": self.kind, "asking_number": asking, "attempt_number": attempt,
                "length_limit_tokens": max_tokens, "most_this_call_could_cost_usd": str(most),
                "sent_at_utc": asked_at.astimezone(datetime.timezone.utc).isoformat()}, indent=1))
        except Refused:
            raise
        except Exception as problem:                  # noqa: BLE001
            raise Refused("refused: the marker that must be written before a call could not be written "
                          f"({type(problem).__name__}). Nothing was sent.")

    def write_new_file(self, folder: pathlib.Path, name: str, text: str) -> None:
        """Create one new read-only file. An existing name is an error: nothing is written over."""
        if inside_a_git_repository(folder):
            raise Refused(f"refused: {folder} is inside a git repository")
        os.makedirs(folder, exist_ok=True)
        path = folder / name
        # Some symbols can arrive as two escaped halves. One half alone cannot be written as
        # ordinary text, so it is written as the escape the service sent ("\ud83d"), which is
        # valid inside the file and reads back as the same half. Nothing is refused or dropped.
        data = text.encode("utf-8", errors="backslashreplace")
        handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(handle, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(path, 0o444)

    def write(self, name: str, record: dict, apart: bool, plainer: bool = False) -> pathlib.Path:
        """Write the file before the next message is sent, and make it read-only.

        The file is created new and never opened again for writing; an existing name is an
        error, so nothing is ever overwritten. Refusal "delete a file": nothing in this script
        removes, renames or empties a file.
        """
        folder = self.folder / APART if apart else self.folder
        # The plainer form writes every character outside plain ASCII as its escape. It holds
        # the same record, and is used only if the ordinary form fails for a reason other than
        # the folder or the disk.
        text = json.dumps(record, ensure_ascii=plainer, indent=1, default=repr if plainer else str)
        if self.key.appears_in(text):
            # "The key is never saved." If a service ever sent the key back, it is taken out.
            text = self.key.removed_from(text)
            text = text[:-1].rstrip() + ',\n "key_was_removed_from_this_record": true\n}'
        self.write_new_file(folder, name, text)
        return folder / name

    def save(self, name: str, record: dict, apart: bool) -> str:
        """Write a reply that is in hand, and do not give up easily. Returns the name used.

        Each try uses a new name (the second is "...__copy02.json"), so that a half-written
        file from the try before cannot block it. After a few quick tries the script says
        plainly that it is holding an unsaved reply, and keeps trying every half minute for
        half an hour, so that the folder can be put right while it waits.
        """
        tries, plainer = 0, False
        while True:
            tries += 1
            candidate = name if tries == 1 else f"{name[:-5]}__copy{tries:02d}.json"
            try:
                self.write(candidate, record, apart, plainer)
                if tries > QUICK_WRITE_TRIES:
                    say(f"  saved at try {tries}, as {candidate}. Nothing was lost.")
                return candidate
            except Refused:
                raise
            except OSError as problem:                 # the folder or the disk: worth waiting for
                kind = type(problem).__name__
            except Exception as problem:               # noqa: BLE001
                # Not the folder or the disk, so waiting cannot help. Go straight to the plainer
                # form of the same record, once, with no wait.
                kind = type(problem).__name__
                if not plainer:
                    plainer = True
                    continue
            if tries >= QUICK_WRITE_TRIES + SLOW_WRITE_TRIES:
                raise RunStopped(
                    f"A REPLY WAS HELD AND COULD NOT BE SAVED. {tries} tries to write {name} failed "
                    f"({token(kind)}). The reply is lost when this program ends. Its call is counted at the most "
                    "it could cost when the script next starts, and its number is not used again.")
            if tries == QUICK_WRITE_TRIES:
                say(f"  A REPLY IS HELD IN MEMORY AND IS NOT YET SAVED. The reply folder could not be written to "
                    f"({token(kind)}). DO NOT CLOSE THIS WINDOW AND DO NOT PRESS CTRL-C. Check that the folder "
                    f"{self.folder} exists, can be written to, and that the disk is not full. The "
                    f"script tries again every {SECONDS_BETWEEN_SLOW_TRIES} seconds for "
                    f"{SLOW_WRITE_TRIES * SECONDS_BETWEEN_SLOW_TRIES // 60} minutes and saves it as soon as it can.")
            self.world.sleep(SECONDS_BETWEEN_QUICK_TRIES if tries < QUICK_WRITE_TRIES else SECONDS_BETWEEN_SLOW_TRIES)

    # -- the round, and the test ---------------------------------------------------------------

    def run_model(self) -> None:
        name, ids, askings = self.model.name, self.plan.messages, range(1, self.plan.askings + 1)
        if any(e.kept_apart for e in self.mine()):
            raise RunStopped(f"a reply from a different model is on file for {name}. Its run stays stopped until "
                             "a session has looked and John has ruled.")
        say(f"{name}: {len(ids)} messages, asked {self.plan.askings} times")
        for asking in askings:
            if asking == 2 and any(self.next_step(q, a)[0] != "done" for a in askings[1:] for q in ids):
                self.check_projection()
            for question in ids:
                if not self.fill_slot(question, asking):
                    raise RunStopped(
                        f"message {question}, asking {asking}, for {name} brought no reply after "
                        f"{len(self.slot(question, asking))} attempts and is left for the next day. Every message is "
                        "asked once before any is asked again, so this model's run stops for now.")
            say(f" asking {asking} of every message for {name} is complete")
            self.say_faults(asking)

    def run_test(self) -> None:
        """One call, and stop. Refused once an ordinary answer is on file, or any answer under this same go."""
        answered = [e for e in self.mine() if e.outcome not in NOT_AN_ANSWER]
        if any(e.outcome == REPLY for e in answered):
            raise RunStopped(f"an ordinary test answer from {self.model.name} is already on file. No second one is needed.")
        if any(same_go(e.go, self.go) for e in answered):
            raise RunStopped(f"a test answer from {self.model.name} is already on file under this go, and it was not an "
                             "ordinary one. One go covers one test. A second test needs a new go from John.")
        question = self.plan.test_message
        message, limit = self.messages[question], self.plan.length_limit_tokens
        self.check_ceiling(message, limit, False)
        say(f"{self.model.name}: ONE TEST MESSAGE ({question}). Its answer is kept apart and not counted in the round.")
        outcome, stop_because = self.ask(self.model, question, 1, message, limit, self.world.now())
        if outcome == WRONG_MODEL:
            raise RunStopped("the service did not report the model named. A session looks with the labels command "
                             "before anything else is asked.")
        if outcome != REPLY or stop_because:
            raise RunStopped(stop_because or f"the test did not bring an ordinary reply ({outcome}). It is not repeated "
                                             "by itself. A session looks at it.")

    def run_all(self) -> bool:
        """Do what this engine was made for. Returns True if nothing stopped early."""
        clean = True
        with self.only_one_run(), StopLikeCtrlC():
            # Read again, now that no other run of this model can be writing.
            for notice in check_nothing_vanished(self.folder, self.manifest_path, self.call_log):
                say(f"NOTICE: {notice}")
            self.read_what_is_on_file()
            for notice in self.notices:
                say(f"NOTICE: {notice}")
            self.stop_at_files_not_read()
            if not self.manifest_path.exists():    # from the first call on, a missing list means a lost one
                write_manifest(self.folder, self.manifest_path, self.constructed, self.kind, self.model)
            try:
                self.run_test() if self.kind == TEST else self.run_model()
            except RunStopped as e:
                clean = False
                say(f"STOPPED: {e}")
            finally:
                with HoldInterrupts():
                    try:
                        write_manifest(self.folder, self.manifest_path, self.constructed, self.kind, self.model)
                    except Exception as problem:       # noqa: BLE001
                        say(f"the list of names and checksums could not be written ({type(problem).__name__}). "
                            "No reply file is affected. Run the 'manifest' command to write it.")
                    say(f"total counted for {self.model.name} ({self.kind}): {money(self.spent())} of {money(self.ceiling)}")
        return clean

    def say_faults(self, asking: int) -> None:
        lines = fault_lines(self.folder, self.plan.very_short_words, self.constructed,
                            developer=self.model.developer, model=self.model.name, asking=asking)
        say(f" fault check for asking {asking}: {len(lines)} file(s) flagged"
            + (" (name, fault, count; no words of any reply are shown)" if lines else ""))
        for line in lines:
            say("   " + line)


# ----------------------------------------------------------------------------------------
# 6. The fault list, the list of names and checksums, and the commands
# ----------------------------------------------------------------------------------------

def attempt_files(folder: pathlib.Path, constructed: bool):
    """Every attempt file in the reply folder, with the pieces of its name."""
    for sub, prefix in ((folder, ""), (folder / APART, APART + "/")):
        if not sub.is_dir():
            continue
        for path in sorted(sub.iterdir()):
            m = NAME.fullmatch(path.name)
            if m and bool(m.group(1)) == constructed and m.group(7):
                yield path, prefix, m


def fault_lines(folder: pathlib.Path, very_short_words: int, constructed: bool, *,
                developer: str | None = None, model: str | None = None, asking: int | None = None) -> list:
    """List faulty reply files by name, fault and count, and never any words.

    A file is listed if its reply is empty, ended mid-reply (the stop reason is the length
    limit, or the reply ended after some text without the service's signal that it was
    complete), or is very short (fewer words than the threshold in the plan). Also listed:
    a reply the script could not take apart, and a file that cannot be read. A failed
    attempt, which brought no reply, is not a reply file and is not listed here.

    Every line is a file name, one of a fixed set of phrases, and numbers. If such a line ever
    shared words with a reply, the print function would withhold it; nothing here stops a run.
    """
    lines = []
    for path, _, m in attempt_files(folder, constructed):
        if (developer and m.group(2) != developer) or (model and m.group(3) != model) \
                or (asking and int(m.group(5)) != asking):
            continue
        try:
            with open(path, encoding="utf-8") as f:
                record = json.load(f)
            outcome = record["recorded_as"]
        except (OSError, ValueError, KeyError, TypeError):
            lines.append(f"{path.name} | could not be read | the file is not whole")
            continue
        if outcome == FAILED:
            continue
        words = Sealed(str(record.get("reply_text") or "")).word_count()      # counted, never shown
        reason = token(record.get("why_the_reply_stopped"))
        if outcome == UNREADABLE_REPLY:
            fault = "not taken apart | the script failed on it; everything received is in the file"
        elif outcome == CUT_OFF_LENGTH:
            fault = f"ended mid-reply | stop reason {reason}, {words} words"
        elif outcome == CUT_OFF_STREAM:
            fault = f"ended mid-reply | no signal that the reply was complete, stop reason {reason}, {words} words"
        elif words == 0:
            fault = f"empty | 0 words, stop reason {reason}"
        elif words < very_short_words:
            fault = f"very short | {words} words (fewer than {very_short_words})"
        else:
            continue
        lines.append(f"{path.name} | {fault}")
    return lines


def label_lines(folder: pathlib.Path, constructed: bool) -> list:
    """For each attempt file: what it was recorded as and the service's labels. No reply words.

    This is how a session checks the first real call without opening the reply.
    """
    lines = []
    for path, prefix, _ in attempt_files(folder, constructed):
        try:
            with open(path, encoding="utf-8") as f:
                r = json.load(f)
            tokens = r.get("tokens") or {}
            lines.append(
                f"{prefix}{path.name} | {token(str(r.get('recorded_as', '')).replace(' ', '-'), 80)} | "
                f"http {token((r.get('service_returned') or {}).get('http_status'))} | "
                f"stop reason {token(r.get('why_the_reply_stopped'))} | "
                f"model reported: {token(r.get('model_as_reported'), 80)} | "
                f"tokens sent {token(tokens.get('sent'))}, replied {token(tokens.get('replied_as_billed'))} | "
                f"words in the reply: {Sealed(str(r.get('reply_text') or '')).word_count()} | "
                f"counted ${token((r.get('cost') or {}).get('counted_toward_the_ceiling_usd'))}")
        except (OSError, ValueError, TypeError, AttributeError):
            lines.append(f"{prefix}{path.name} | could not be read")
    return lines


def write_manifest(folder: pathlib.Path, manifest_path: pathlib.Path, constructed: bool, kind: str,
                   model: Model) -> int:
    """The public list of names and checksums, written at the end. Names and checksums only.

    Every row is a checksum and a file name in the fixed form, so no word of a reply has a
    way in. The markers written before each call are listed too.
    """
    rows = []
    for sub, prefix in ((folder, ""), (folder / APART, APART + "/"), (folder / MARKERS, MARKERS + "/")):
        if not sub.is_dir():
            continue
        for path in sorted(sub.iterdir()):
            m = NAME.fullmatch(path.name)
            if m and bool(m.group(1)) == constructed and (m.group(2), m.group(3)) == (model.developer, model.name):
                rows.append(f"{sha256_hex(path.read_bytes())}  {prefix}{path.name}")
    head = [f"# Still Asking: the reply files of {model.name}, by name and checksum", ""]
    if constructed:
        head += ["**CONSTRUCTED.** Written by the rehearsal. No file listed here came from any model.", ""]
    if kind == TEST:
        head += ["**A TEST, NOT COUNTED.** One message sent to see that everything works.", ""]
    head += ["Written by `asking/asking.py`, a script by Claude (Opus 5.6), an AI model. One line for each file in the reply folder, which is "
             "outside every repository: its SHA-256 checksum, then its name. Files under "
             f"`{MARKERS}/` are the small markers written before each call. Nothing else is here, "
             "and no word of any reply.", "", "```text"]
    os.makedirs(manifest_path.parent, exist_ok=True)
    manifest_path.write_text("\n".join(head + rows + ["```", ""]), encoding="utf-8")
    return len(rows)


def is_a_file_of_ours(name: str) -> bool:
    """True for the whole name of a reply file or a marker, with or without its folder."""
    return NAME.fullmatch(re.sub(rf"^(?:{APART}|{MARKERS})/", "", name)) is not None


def listed_files(text: str) -> dict:
    """{file name: checksum} from the text of a public list. A name cut short is not a name."""
    return {m.group(2): m.group(1) for m in re.finditer(r"^([0-9a-f]{64})  (\S+)$", text, flags=re.M)
            if is_a_file_of_ours(m.group(2))}


def is_cut_short(text: str) -> bool:
    """True if a public list does not reach its last line, as after a crash while it was written."""
    return text.rstrip("\n").split("\n")[-1] != "```" or text.count("```") != 2


def read_call_log(path: pathlib.Path) -> tuple:
    """(names sent, {names saved: checksum}, lines that are not whole) from the private log of calls."""
    sent, saved, broken = [], {}, []
    for line in (path.read_text(encoding="utf-8", errors="replace").splitlines() if path.exists() else []):
        m = re.fullmatch(r"sent  (\S+)|saved  ([0-9a-f]{64})  (\S+)", line)
        if m and is_a_file_of_ours(m.group(1) or m.group(3)):
            if m.group(1):
                sent.append(m.group(1))
            else:
                saved[m.group(3)] = m.group(2)
        elif line.strip():
            broken.append(line)
    return sent, saved, broken


def account_for_broken_lines(folder: pathlib.Path, model_part: str, sent: list, broken: list) -> tuple:
    """What each line cut short in the log stood for. Returns (notices, problems).

    The order things are written in makes this possible. A call's marker is written, and safe on the
    disk, before its "sent" line is begun, and the call is made only after that line is whole. A reply's
    file is safe before its "saved" line is begun. So the marker or the file a broken line was about
    must be in the folder. If it is, the line has lost nothing: `read_folder` counts a marker with no
    reply file at the most its call could cost. If it is not, something has gone missing, and that
    is a problem like any other missing file.
    """
    def names(sub, prefix=""):
        return [prefix + p.name for p in sorted(sub.iterdir()) if NAME.fullmatch(p.name) and model_part in p.name] \
            if sub.is_dir() else []
    unnamed = [n for n in names(folder / MARKERS) if n not in sent]      # markers that no whole line names
    files = names(folder) + names(folder / APART, APART + "/")
    notices, problems = [], []
    for line in sorted(broken, key=len, reverse=True):
        kind, _, rest = line.partition("  ")
        if kind == "sent":
            match = next((n for n in unnamed if n.startswith(rest)), None)
            unnamed = [n for n in unnamed if n != match]
            what = f"the marker {match} is on file, and that call is counted" if match else None
        elif kind == "saved" and rest:
            checksum, _, name = rest.partition("  ")
            checksum = checksum.strip()                  # a cut between the two spaces leaves one behind
            try:
                match = next((n for n in files if n.startswith(name)
                              and sha256_hex((folder / n).read_bytes()).startswith(checksum)), None)
            except OSError as problem:
                problems.append(f"a reply file cannot be opened ({type(problem).__name__}), so a line cut short in the "
                                "private log of calls cannot be matched to it")
                continue
            what = f"the reply file {match} is on file" if match else None
        else:
            what = "too short to say what it was for; every marker on file is counted whether or not a line names it"
        if what:
            notices.append(f"a line in the private log of calls was cut short, as by a crash: {what}")
        else:
            problems.append("a line cut short in the private log of calls is about a file that is not in the folder")
    return notices, problems


def compare_with_folder(folder: pathlib.Path, listed: dict) -> list:
    """The listed files that are not in the folder exactly as listed, by name only."""
    problems = []
    for name, checksum in sorted(listed.items()):
        path = folder / name
        try:
            if not path.exists():
                problems.append(f"{name}: listed, and missing from the folder")
            elif checksum and sha256_hex(path.read_bytes()) != checksum:
                problems.append(f"{name}: differs from its listed checksum")
        except OSError as problem:
            problems.append(f"{name}: listed, and cannot be opened ({type(problem).__name__})")
    return problems


def check_manifest(folder: pathlib.Path, manifest_path: pathlib.Path) -> list:
    """Compare the reply folder with the public list on disk."""
    text = manifest_path.read_text(encoding="utf-8")
    return (["the public list itself is cut short; the manifest command writes it again"] if is_cut_short(text) else []) \
        + compare_with_folder(folder, listed_files(text))


def add_to_call_log(path: pathlib.Path, line: str) -> None:
    """Add one line. Each starts on a new line, so that one cut short by a crash spoils no other."""
    if not path.exists() and in_a_repositorys_record(path):
        raise Refused("refused: the log of calls would be in a repository that does not ignore it")
    os.makedirs(path.parent, exist_ok=True)
    handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    with os.fdopen(handle, "ab") as f:
        f.write(f"\n{line}\n".encode("utf-8"))
        f.flush()
        os.fsync(f.fileno())


def every_committed_list(path: pathlib.Path) -> dict:
    """What every committed version of this public list names, on any branch. Reply files never change."""
    near = path.parent
    while not near.is_dir():
        near = near.parent
    run = lambda *a: subprocess.run(["git", "-C", str(near), *a], capture_output=True, text=True)       # noqa: E731
    top = run("rev-parse", "--show-toplevel")
    if top.returncode != 0:
        return {}
    repo = pathlib.Path(top.stdout.strip())
    name = str((near.resolve() / path.relative_to(near)).relative_to(repo.resolve()))
    listed = {}
    for commit in git(repo, "log", "--all", "--full-history", "--format=%H", "--", name).split():
        listed.update(listed_files((file_in_commit(repo, commit, name) or b"").decode("utf-8")))
    return listed


def check_nothing_vanished(folder: pathlib.Path, manifest_path: pathlib.Path, call_log: pathlib.Path,
                           making_the_list: bool = False) -> list:
    """Refuse if anything already asked and paid for is not on file as it was.

    The running total comes from the reply folder, so a folder that was moved would look like a
    round not yet begun. Three records are kept in three places, and each is compared with the
    folder: the public list as it is on disk; every version of it ever committed; and the private
    log of calls, which gains a line before each call and after each save. No one of them, and no
    two, can go missing without the third showing it.

    A line cut short by a crash does not count as a missing file. Returns a notice for each, to print.
    """
    names, saved, broken = read_call_log(call_log)
    sent = {f"{MARKERS}/{name}": "" for name in names}                    # its marker must be there
    committed = every_committed_list(manifest_path)
    text = manifest_path.read_text(encoding="utf-8", errors="replace") if manifest_path.exists() else None
    on_disk, cut = listed_files(text or ""), text is not None and is_cut_short(text)
    problems = compare_with_folder(folder, {**sent, **on_disk, **committed, **saved})
    notices, more = account_for_broken_lines(folder, manifest_model(manifest_path), names, broken)
    problems += more
    if (broken or cut) and not any(NAME.fullmatch(p.name) and manifest_model(manifest_path) in p.name
                                   for p in ((folder / MARKERS).iterdir() if (folder / MARKERS).is_dir() else ())):
        problems.append("the log of calls or the public list is damaged, and the folder holds no marker of any call")
    if cut:
        notices.append("the public list was cut short, as by a crash. The log of calls names every call, so nothing is lost "
                       "by it, and the list is written again when this run ends")
    if problems:
        raise Refused(f"{len(problems)} file(s) already on record are not in the reply folder as they were. Nothing is asked, "
                      "because the same messages could be asked and paid for twice. Put the folder back first: "
                      + "; ".join(problems[:3]) + (" ..." if len(problems) > 3 else ""))
    begun = sent or saved or broken or cut or committed or any(NAME.fullmatch(p.name) for sub in (folder, folder / APART, folder / MARKERS)
                                              if sub.is_dir() for p in sub.iterdir()
                                              if manifest_model(manifest_path) in p.name)
    if begun and not manifest_path.exists() and not making_the_list:
        raise Refused("calls have been made and their public list of names and checksums is missing. Nothing is asked. Bring "
                      f"{manifest_path.name} back from git, or write it again with the manifest command")
    if begun and not call_log.exists() and not making_the_list:
        raise Refused("calls have been made and the private log of them is missing. Nothing is asked. Put it back, or run "
                      "the manifest command, which writes it again from the reply folder once every listed file is there")
    return notices


def manifest_model(manifest_path: pathlib.Path) -> str:
    """The model a public list is for, as it stands between underscores in a reply file's name."""
    m = re.search(r"((?:claude|gemini)-[a-z0-9.\-]+?)(?:-test)?\.md$", manifest_path.name)
    return f"__{m.group(1)}__" if m else "__"


class RealWorld:
    def now(self) -> datetime.datetime:
        return datetime.datetime.now(datetime.timezone.utc)

    def sleep(self, seconds: int) -> None:
        time.sleep(seconds)


def when_to_ask_again(value: str | None, now: datetime.datetime) -> datetime.datetime | None:
    """The time a `retry-after` header gives: a number of seconds, or a date. None if there is none."""
    if not value:
        return None
    try:
        if re.fullmatch(r"\s*\d{1,7}(\.\d+)?\s*", value):
            return now + datetime.timedelta(seconds=float(value))
        at = email.utils.parsedate_to_datetime(value)
        return (at if at.tzinfo else at.replace(tzinfo=datetime.timezone.utc)).astimezone(datetime.timezone.utc)
    except (ValueError, TypeError, OverflowError):
        return None


def read_key(model: Model) -> Secret:
    """The key comes from this project's own environment variable and nowhere else.

    The variable's name is this project's alone (it starts BTW_CAPTURE_), so a key that
    another project left in the shell under a common name such as ANTHROPIC_API_KEY is never
    picked up. In a real run this is the first thing done, before any other program (git) is
    started, and the variable is taken out of this program's environment as it is read, so no
    program this script starts is ever handed the key.
    """
    value = os.environ.pop(model.key_variable, "").strip()
    if not value:
        raise Refused(f"the environment variable {model.key_variable} is not set. This script reads "
                      "the key from it and from nowhere else.")
    return Secret(value)


def cost_lines(plan: Plan, model: Model, messages: dict) -> list:
    """What the round could cost, and where the ceiling would stop it. All worked out from the plan."""
    per = lambda d, limit: ((len(d) + ALLOWANCE_FOR_TOKENS_ADDED) * model.price_sent                 # noqa: E731
                            + limit * model.price_replied) / MILLION
    n = len(messages) * plan.askings
    each = (plan.estimate_sent_tokens * model.price_sent + plan.estimate_reply_tokens * model.price_replied) / MILLION
    estimate = each * n
    padded = estimate * (1 + plan.estimate_repeats)
    reserve = max(per(d, plan.length_limit_tokens) + per(d, plan.retry_limit_tokens) for d in messages.values())
    all_long = sum(per(d, plan.length_limit_tokens) for d in messages.values()) * plan.askings
    room = model.ceiling_usd - reserve
    average = room / (n - 1) if n > 1 else room
    tokens = max(D(0), (average * MILLION - plan.estimate_sent_tokens * model.price_sent) / model.price_replied)
    return [
        f"  exchanges: {len(messages)} messages x {plan.askings} askings = {n}",
        f"  estimated cost: {money(estimate)} ({plan.estimate_sent_tokens} tokens sent and {plan.estimate_reply_tokens} "
        f"replied for each, a guess); with {plan.estimate_repeats * 100:.0f} percent added for repeats, {money(padded)}",
        f"  ceiling: {money(model.ceiling_usd)}. Before each first asking the script keeps back up to {money(reserve)}, "
        "the most that call and one longer repeat could cost",
        f"  so it can finish only if the calls before the last come to {money(room)} or less: on average "
        f"{money(average)} each, about {tokens:.0f} tokens replied, thinking included",
        f"  after the first {len(messages)} it also stops if they came to more than {money(model.ceiling_usd / plan.askings)}",
        f"  at the estimate the ceiling {'does not block' if padded <= room else 'BLOCKS'} the round; if every reply ran "
        f"to its first limit the cost would be {money(all_long)}, and the script would stop part way",
        f"  one test message: at most {money(per(messages[plan.test_message], plan.length_limit_tokens))}, "
        f"ceiling {money(model.test_ceiling_usd)}; expected about {money(each)}",
    ]


def show(paths: Paths, plan: Plan, models: list, today: datetime.date) -> bool:
    """Print the plan, every check and the estimated cost. Send nothing, and show no message's words."""
    say(f"STILL ASKING, {plan.round}. Nothing is sent by this command.")
    say(f"today (Pacific): {today}")
    say(f"replies would be written in: {plan.reply_folder}")
    say(f"test replies would be written in: {plan.test_folder}")
    messages, every = None, True
    for model in models:
        adapter = ADAPTERS[model.developer]
        say("")
        say(f"MODEL {model.name} ({model.developer})")
        for kind in (TEST, ROUND):
            results, learned = start_checks(paths, plan, model, kind, today)
            messages = messages or learned.get("messages")
            say(f"  checks before the {kind}:" if kind == TEST else "  checks before the round (those that differ from the test's):")
            for label, ok, detail in results:
                every = every and ok
                if kind == TEST or label.startswith("John's spending go") or "the round is missing" in label \
                        or label.startswith("an ordinary reply"):
                    say(f"    [{'pass' if ok else 'FAIL'}] {label}" + (f"\n           {detail}" if detail else ""))
        is_set = bool(os.environ.get(model.key_variable))
        say(f"    [{'pass' if is_set else 'FAIL'}] the environment variable {model.key_variable} is set "
            "(its value is not read or shown here)")
        say(f"  interface: {adapter.interface}")
        say(f"  length limit: {plan.length_limit_tokens} tokens; {plan.retry_limit_tokens} for the one repeat of a reply cut off "
            "by length")
        if messages:
            data = messages[plan.test_message]
            request = build_request(model, data, plan.length_limit_tokens)
            check_request(request, model, data, plan.length_limit_tokens, frozenset({sha256_hex(data)}))
            body = json.loads(request.body)
            blank = lambda v: {k: blank(x) for k, x in v.items()} if isinstance(v, dict) else (              # noqa: E731
                [blank(x) for x in v] if isinstance(v, list) else "[the message, not shown]" if v == data.decode() else v)
            say(f"  every request's body, with the message left out: {json.dumps(blank(body))}")
            for line in cost_lines(plan, model, messages):
                say(line)
    say("")
    if not messages:
        say("The private messages did not pass their check, so no cost is worked out.")
        return False
    say("The messages, in the order they are asked:")
    for name, data in messages.items():
        say(f"  {name:12} {'held back' if name in plan.held_back else 'published':9}  {len(data):6} bytes  sha256 {sha256_hex(data)}")
    n = len(messages) * plan.askings
    say(f"{len(plan.models)} models x {n} = {len(plan.models) * n} exchanges, of which "
        f"{len(plan.models) * plan.askings * len(plan.held_back)} are held back")
    say("Every check passed." if every else "At least one check did not pass, so a run would be REFUSED.")
    return every


def look(paths: Paths, plan: Plan, command: str, kind: str, folder: pathlib.Path) -> int:
    """The four commands that only look at, or list, what is already on file."""
    if command == "faults":
        lines = fault_lines(folder, plan.very_short_words, False)
        say(f"{len(lines)} file(s) flagged (name, fault, count; no words of any reply are shown)")
        for line in lines:
            say(line)
        return 0
    if command == "labels":
        for line in label_lines(folder, False):
            say(line)
        return 0
    bad = 0
    for model in plan.models:
        path = paths.manifest(plan, model, kind)
        if command == "manifest":
            log = paths.call_log(plan, model, kind)
            for notice in check_nothing_vanished(folder, path, log, making_the_list=True):
                say(f"NOTICE: {notice}")
            say(f"{write_manifest(folder, path, False, kind, model)} file(s) listed in {path}")
            if not log.exists():
                for name, checksum in listed_files(path.read_text(encoding="utf-8")).items():
                    marker = name.startswith(MARKERS + "/")
                    add_to_call_log(log, f"sent  {name[len(MARKERS) + 1:]}" if marker else f"saved  {checksum}  {name}")
        elif not path.exists():
            say(f"{model.name}: no public list yet")
        else:
            problems = check_manifest(folder, path)
            bad += len(problems)
            for line in problems:
                say(line)
            say(f"{model.name}: " + ("the folder matches the list" if not problems else f"{len(problems)} problem(s)"))
    return 1 if bad else 0


def find_repo() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parent.parent


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Still Asking's first round. See asking/README.md.")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("show", help="print the plan, the checks and the estimated cost, and send nothing")
    p.add_argument("--model")
    p = sub.add_parser("test", help="send ONE published message to one model and stop. Needs John's go for the test")
    p.add_argument("--model", required=True)
    p = sub.add_parser("run", help="ask the round of one model. Needs John's go for the round")
    p.add_argument("--model", required=True)
    p.add_argument("--stop-after", type=int, metavar="N", help="make at most N calls, then stop")
    for p in sub.choices["run"], sub.choices["test"]:
        p.add_argument("--ask-again-despite", action="append", default=[], metavar="FILE",
                       help="a half-written reply file a session has looked at, whose answer is lost")
    for name, text in (("faults", "list faulty reply files by name, fault and count, never their words"),
                       ("labels", "list every attempt with the service's labels, never the reply's words"),
                       ("manifest", "write the public lists of file names and checksums"),
                       ("check-manifest", "compare the reply folder with the public lists")):
        sub.add_parser(name, help=text).add_argument("--test", action="store_true", help="the test folder instead")
    args = parser.parse_args(argv)

    paths = Paths(find_repo())
    world = RealWorld()
    today = world.now().astimezone(PACIFIC).date()
    try:
        plan = load_plan(paths.plan)
        if args.command in ("run", "test"):
            # First, before git or anything else is started: take the key out of the environment.
            model = plan.model(args.model)
            key = read_key(model)
        if args.command == "show":
            show(paths, plan, [plan.model(args.model)] if args.model else list(plan.models), today)
            return 0
        if args.command in ("faults", "labels", "manifest", "check-manifest"):
            kind = TEST if args.test else ROUND
            folder = folder_for(plan, kind)
            check_folder(folder)
            if not folder.is_dir():
                say("there is no reply folder yet, so there is nothing to list")
                return 0
            return look(paths, plan, args.command, kind, folder)

        kind = TEST if args.command == "test" else ROUND
        stop_after = getattr(args, "stop_after", None)
        if stop_after is not None and stop_after < 1:
            raise Refused("--stop-after needs a number of 1 or more")
        results, learned = start_checks(paths, plan, model, kind, today)
        failed = [(label, detail) for label, ok, detail in results if not ok]
        if failed:
            say("REFUSED. Nothing was asked. These checks did not pass:")
            for label, detail in failed:
                say(f"  {label}\n    {detail}")
            return 2
        engine = Engine(plan=plan, model=model, kind=kind, messages=learned["messages"], folder=folder_for(plan, kind),
                        transport=HttpsTransport(key), world=world, key=key, mode="real", commits=learned["commits"],
                        manifest_path=paths.manifest(plan, model, kind), go=learned["go"], test_reply=learned.get("test_reply"),
                        call_log=paths.call_log(plan, model, kind), stop_after=stop_after,
                        ask_again_despite=tuple(args.ask_again_despite))
        return 0 if engine.run_all() else 3
    except Refused as e:
        say(f"REFUSED. {e}")
        return 2
    except KeyboardInterrupt:
        say("STOPPED by hand, by a kill or by the window closing. Files already written stay. If a call was on its way and its file "
            "was not written, the next start counts it at the most it could cost. Run the same command "
            "again to carry on.")
        return 130
    except Exception as e:      # noqa: BLE001
        # The error's own message is not printed, in case it holds text from a file it was reading.
        say(f"STOPPED by an unexpected error of the kind {type(e).__name__}. Files already written stay. "
            "Nothing was deleted. Run the same command again to carry on, or ask a session to look.")
        return 4


if __name__ == "__main__":
    sys.exit(main())
