#!/usr/bin/env python3
"""Build the exact messages of Still Asking's first round, into a private folder.

Written 2026-12-23 by Claude (Opus 5.6), an AI model.

It reads the wording John approved (a private file, checked against its checksum first) and the
ten questions already published in docs/capture/questions.md. It writes one file for each message
into the private folder the plan names, and one public list of names and checksums,
asking/message-checksums.txt. It never prints any wording, and none is written in this script:
where the approved file gives an instruction, the instruction is read from the file.

    python3 -I asking/build_messages.py            compare what is on disk with a fresh build
    python3 -I asking/build_messages.py --write    write the private files and the public list

How a message is put together, following the sealed capture's messages (docs/capture/sent/):
wrapped lines are joined with single spaces; the opening note comes first, then one blank line,
then the question; there is no line end after the last character. It calls no service.
"""
import argparse
import hashlib
import os
import pathlib
import re
import subprocess
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
LIST_NAME = "message-checksums.txt"


class Stopped(Exception):
    """The approved file is not in the form this builder understands. Nothing is guessed."""


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def quotes_under(text: str, heading: str, level: str) -> list:
    """The block quotations between the heading that matches `heading` and the next one.

    Each quotation is returned as a list of paragraphs, with wrapped lines joined by one space.
    """
    lines, inside, starts = [], False, 0
    for line in text.splitlines():
        if re.match(r"^#{1,%d} " % len(level), line):
            inside = re.match(f"{level} {heading}", line) is not None
            starts += inside
            continue
        if inside:
            lines.append(line)
    if starts != 1:
        raise Stopped(f"expected one heading {heading!r}, found {starts}")
    quotes, current = [], None
    for line in lines + [""]:
        if line.startswith(">"):
            current = [[]] if current is None else current
            words = line[1:].split()
            if words:
                current[-1].extend(words)
            elif current[-1]:
                current.append([])
        elif current is not None:
            quotes.append([" ".join(p) for p in current if p])
            current = None
    return quotes


def one_paragraph(text: str, heading: str, how_many: int) -> list:
    quotes = quotes_under(text, heading, "##")
    if len(quotes) != how_many or any(len(q) != 1 for q in quotes):
        raise Stopped(f"under {heading!r}: expected {how_many} quotation(s) of one paragraph each")
    return [q[0] for q in quotes]


def reversed_choice(question: str) -> str:
    """The choice with its nine things in exactly the reverse order, and "and" before the last."""
    m = re.fullmatch(r"([^:]*: )(.*?)(\. .*)", question)
    items = m.group(2).split("; ") if m else []
    if len(items) != 9 or not items[-1].startswith("and ") or any(i.startswith("and ") for i in items[:-1]):
        raise Stopped("the choice does not hold nine things separated by semicolons, the last after 'and'")
    items[-1] = items[-1][4:]
    items.reverse()
    items[-1] = "and " + items[-1]
    return m.group(1) + "; ".join(items) + m.group(3)


def changed_note(approved: str, note: str) -> str:
    """The note for message 12, using the change the approved file states in its own words."""
    found = re.findall(r'For message 12 only, "([^"]+)" becomes "([^"]+)"', " ".join(approved.split()))
    if len(found) != 1 or note.count(found[0][0]) != 1:
        raise Stopped("the change to the note for message 12 could not be applied exactly once")
    return note.replace(found[0][0], found[0][1])


def earlier_ten(published: str, tenth: str) -> list:
    """The ten questions published on 2026-11-19, each as one list item (a list of paragraphs)."""
    ten = []
    for n in range(1, 11):
        quotes = quotes_under(published, rf"{n}\s*$", "###")
        if not quotes:
            raise Stopped(f"no wording found for earlier question {n}")
        ten.append(quotes[0])
    if any(len(q) != 1 for q in ten[:9]):
        raise Stopped("one of the first nine earlier questions is not one paragraph")
    holders = [i for i, p in enumerate(ten[9]) if re.fullmatch(r"\[questions 1 to 9, .*\]", p)]
    if len(holders) != 1:
        raise Stopped("the earlier tenth question should hold one bracketed note")
    if tenth == "as published":
        ten[9] = [" ".join(ten[9])]
    elif tenth == "as sent":
        inner = [f"{i}. {q[0]}" for i, q in enumerate(ten[:9], 1)]
        ten[9] = ten[9][:holders[0]] + inner + ten[9][holders[0] + 1:]
    else:
        raise Stopped(f"earlier_question_10 cannot be {tenth!r}")
    return ten


def build(approved: str, published: str, choices: dict) -> dict:
    """Return {message id: bytes} for every message."""
    note = one_paragraph(approved, "The opening note", 1)[0]
    questions = {}
    for n in range(1, 10):
        questions[f"{n:02d}a"], questions[f"{n:02d}b"] = one_paragraph(approved, rf"{n}\. ", 2)
    questions["10-forward"] = one_paragraph(approved, r"10\. ", 1)[0]
    questions["10-reversed"] = reversed_choice(questions["10-forward"])
    questions["11"] = one_paragraph(approved, r"11\. ", 1)[0]

    check = one_paragraph(approved, r"12\. ", 1)[0]
    pieces = re.split(r"\s*\[[^\]]*\]\s*", check)
    if len(pieces) != 2 or not all(pieces):
        raise Stopped("message 12 should hold exactly one bracketed instruction, with text on both sides")
    ours = [q for name, q in questions.items() if name != "10-reversed" or choices["list_both_orders"]]
    paragraphs = [f"{i}. {q}" for i, q in enumerate(ours, 1)]
    first = 1 if choices["earlier_questions_start_again_at_1"] else len(ours) + 1
    for i, item in enumerate(earlier_ten(published, choices["earlier_question_10"]), first):
        paragraphs += [f"{i}. {item[0]}"] + item[1:]

    messages = {name: f"{note}\n\n{q}" for name, q in questions.items()}
    messages["12"] = "\n\n".join([changed_note(approved, note), pieces[0], *paragraphs, pieces[1]])
    # Square brackets in the source files are instructions and editors' notes, never wording.
    noted = sorted(name for name, text in messages.items() if "[" in text or "]" in text)
    if noted and choices["earlier_question_10"] != "as published":
        raise Stopped("an editor's note in brackets would reach a model, in message(s) " + ", ".join(noted))
    return {name: text.encode("utf-8") for name, text in messages.items()}


def checksum_list(messages: dict, plan: dict) -> str:
    """The public list. Names, "published" or "held-back", and checksums, and nothing else."""
    head = [
        "# Still Asking, first round: the checksum of every message.",
        "# Written by asking/build_messages.py, a script by Claude (Opus 5.6), an AI model, 2026-12-23.",
        "# One line for each message: its SHA-256 checksum, its name, and whether it is published",
        "# with its answers or held back. John ruled which on 2026-12-23:",
        "# docs/rulings/2026-12-23-still-asking-first-round-five-decisions.md (decision 2).",
        "# A checksum is worked out from the exact text and changes if one character does.",
    ]
    rows = [f"{sha(messages[i])}  {i}  {'held-back' if i in plan['held_back'] else 'published'}"
            for i in plan["messages"]]
    return "\n".join(head + rows) + "\n"


def ignored_by_git(path: pathlib.Path) -> bool:
    """True if `path` is outside every repository, or inside one that is told to ignore it."""
    near = path
    while not near.is_dir():
        near = near.parent
    inside = subprocess.run(["git", "-C", str(near), "rev-parse", "--is-inside-work-tree"],
                            capture_output=True, text=True)
    if inside.stdout.strip() != "true":
        return True
    return subprocess.run(["git", "-C", str(near), "check-ignore", "-q", str(path)]).returncode == 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Build the private message files. See asking/README.md.")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    try:
        whole_plan = tomllib.loads((HERE / "plan.toml").read_text(encoding="utf-8"))
        plan = whole_plan["asking"]
        source = pathlib.Path(plan["private_questions_file"]).expanduser().read_bytes()
        if sha(source) != plan["private_questions_sha256"]:
            raise Stopped("the private file is not the one John approved: its checksum differs")
        published = (HERE.parent / "docs" / "capture" / "questions.md").read_text(encoding="utf-8")
        messages = build(source.decode("utf-8"), published, whole_plan["check_message"])
        if set(messages) != set(plan["messages"]):
            raise Stopped("the plan's list of messages is not the list this builder makes")
        listing = checksum_list(messages, plan)
        folder = pathlib.Path(plan["private_messages_folder"]).expanduser()
        problems = []
        for name, data in messages.items():
            path = folder / f"{name}.txt"
            if not ignored_by_git(path):
                raise Stopped("the private folder is in a repository that does not ignore it")
            if args.write and not path.exists():
                os.makedirs(folder, exist_ok=True)
                with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o400), "wb") as f:
                    f.write(data)
            if not path.exists() or path.read_bytes() != data:
                problems.append(f"{name}: the private file is missing or differs from a fresh build")
        if args.write and not problems:
            (HERE / LIST_NAME).write_text(listing, encoding="utf-8")
        if not (HERE / LIST_NAME).exists() or (HERE / LIST_NAME).read_text(encoding="utf-8") != listing:
            problems.append(f"asking/{LIST_NAME} is missing or differs from a fresh build")
        for line in problems:
            print(line)
        if problems:
            print("Nothing is written over. To rebuild after a change, move the private folder aside first.")
            return 1
        for name in plan["messages"]:
            print(f"{name:12} {len(messages[name]):6} bytes  {sha(messages[name])[:16]}...")
        print(f"{len(messages)} messages match a fresh build, and the public list matches them.")
        return 0
    except Stopped as e:
        print(f"STOPPED. {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
