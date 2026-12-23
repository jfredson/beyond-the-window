#!/usr/bin/env python3
"""Check that no held-back wording is about to enter this public repository.

Written 2026-12-23 by Claude (Opus 5.6), an AI model.

It reads the private messages, collects every run of six words that appears only in the
held-back ones, and looks for any of them. A run that also appears in a published message, or in
the questions published on 2026-11-19, is not counted, because it is public already. Capital
letters, punctuation, page markup and line breaks are ignored, so wrapped or quoted text is still
found.

    python3 -I asking/check_no_leak.py                        the staged files and their names
    python3 -I asking/check_no_leak.py --message FILE         and a commit message in a file
    python3 -I asking/check_no_leak.py --commits BASE..HEAD   everything those commits added
    python3 -I asking/check_no_leak.py --replies PATH ...     files or folders, against the replies
                                                              to the held-back messages as well

The last is for use before a page is built from the round, on the page's sources, and again on the
built pages. It stops on a run of eight words from a held-back reply that is in no published
message or reply, and counts runs of six. Replies are long, and six ordinary words in a row are
often shared by chance, so those are only counted, for a person to look at.

It is a command, and no git hook runs it. It prints file names and counts, and never the words. It
ends with 0 only if nothing was found, and it stops, rather than passes, if it had nothing to
compare with.
"""
import argparse
import html
import json
import pathlib
import re
import subprocess
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
STOP, COUNT = 6, 5                # held-back messages: a run of six stops; a run of five is only counted
REPLY_STOP, REPLY_COUNT = 8, 6    # held-back replies: a run of eight stops; a run of six is only counted
FEWEST_RUNS = 100                 # fewer than this, and the check itself is not working


def words(text: str) -> list:
    return re.findall(r"[a-z0-9]+", text.lower().replace("\u2019", "'").replace("'", ""))


def runs(text: str, size: int) -> set:
    w = words(text)
    return {" ".join(w[i:i + size]) for i in range(len(w) - size + 1)}


def git(*args) -> bytes:
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True).stdout


def names(*args) -> list:
    return [n.decode() for n in git(*args, "-z").split(b"\0") if n]


def the_plan() -> dict:
    return tomllib.loads((HERE / "plan.toml").read_text(encoding="utf-8"))["asking"]


def held_and_public() -> tuple:
    """The held-back messages, and every text that is public already."""
    plan = the_plan()
    folder = pathlib.Path(plan["private_messages_folder"]).expanduser()
    text = {i: (folder / f"{i}.txt").read_text(encoding="utf-8") for i in plan["messages"]}
    earlier = REPO / "docs" / "capture"
    public = [p.read_text(encoding="utf-8") for p in (earlier / "questions.md", *sorted((earlier / "sent").glob("*.txt")))]
    public += [t for i, t in text.items() if i not in plan["held_back"]]
    return [t for i, t in text.items() if i in plan["held_back"]], public


def replies() -> tuple:
    """The round's saved replies: (to held-back messages, to published ones). Never the sealed capture's."""
    folder = pathlib.Path(the_plan()["reply_folder"]).expanduser()
    if "sealed-capture" in folder.resolve().parts:
        raise SystemExit("STOPPED. The plan's reply folder is the sealed capture's.")
    held, public = [], []
    for path in sorted([*folder.glob("*.json"), *(folder / "wrong-model").glob("*.json")]):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            text, group = record["reply_text"], held if record["published_or_held_back"] == "held back" else public
            if record["recorded_as"] == "a reply this script could not take apart":
                raise ValueError
        except (OSError, ValueError, KeyError, TypeError):
            raise SystemExit(f"STOPPED. This reply could not be read, so nothing can be said about it: {path.name}")
        if text.strip():
            group.append(text)
    if not held:
        raise SystemExit("STOPPED. No reply to a held-back message is on file, so there is nothing to compare with.")
    return held, public


def only_in(held: list, public: list, size: int) -> set:
    """The runs of `size` words found in `held` and nowhere in `public`. A shorter text counts whole."""
    known = set().union(*(runs(t, size) for t in public))
    found = set().union(*(runs(t, size) for t in held)) - known
    plain = [" " + " ".join(words(t)) + " " for t in public]
    for t in held:
        w = words(t)
        if 3 <= len(w) < size and not any(" " + " ".join(w) + " " in p for p in plain):
            found.add(" ".join(w))
    return found


def hits(text: str, wanted: set, size: int) -> int:
    whole = " " + " ".join(words(text)) + " "
    return len(runs(text, size) & wanted) + sum(f" {r} " in whole for r in wanted if r.count(" ") < size - 1)


def as_read(name: str, data: bytes) -> str:
    """The text of a file. A page's markup is taken out too, so that a tag inside a sentence hides nothing."""
    text = data.decode("utf-8", "replace")
    if name.endswith((".html", ".astro", ".md", ".mdx", ".xml", ".svg")):
        text += "\n" + html.unescape(re.sub(r"<[^>]*>", "", text)) + "\n" + html.unescape(re.sub(r"<[^>]*>", " ", text))
    return text + "\n" + name


def report(texts: dict, wanted: dict, stop: int, count: int, what: str) -> int:
    bad = 0
    for name, text in sorted(texts.items()):
        many, few = hits(text, wanted[stop], stop), hits(text, wanted[count], count)
        bad += many
        if many or few:
            print(f"{name}: {many} run(s) of {stop} words, {few} run(s) of {count}, found only in {what}")
    print(f"looked in {len(texts)} text(s) for {len(wanted[stop])} runs of {stop} words found only in {what}: {bad} found. "
          + ("STOP. DO NOT COMMIT OR PUBLISH." if bad else "None is here."))
    return bad


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--message", type=pathlib.Path)
    parser.add_argument("--commits", metavar="BASE..HEAD")
    parser.add_argument("--replies", nargs="+", type=pathlib.Path, metavar="PATH")
    args = parser.parse_args(argv)
    held, public = held_and_public()
    wanted = {size: only_in(held, public, size) for size in (STOP, COUNT)}
    if len(wanted[STOP]) < FEWEST_RUNS or not hits(held[0], wanted[STOP], STOP):
        print("STOPPED. The check itself does not work: too few held-back runs were collected.")
        return 2
    texts = {}
    if args.replies:
        for path in args.replies:
            if not path.exists():
                print(f"STOPPED. There is no {path}")
                return 2
            for file in sorted(path.rglob("*")) if path.is_dir() else [path]:
                if file.is_file():
                    texts[str(file)] = as_read(file.name, file.read_bytes())
    elif args.commits:
        for commit in git("rev-list", args.commits).decode().split():
            texts[f"{commit[:7]} message"] = git("log", "-1", "--format=%B", commit).decode()
            for name in names("diff-tree", "--no-commit-id", "--name-only", "-r", "--diff-filter=d", "-m", commit):
                texts[f"{commit[:7]} {name}"] = as_read(name, git("show", f"{commit}:{name}"))
    else:
        for name in names("diff", "--cached", "--name-only", "--diff-filter=d"):
            texts[name] = as_read(name, git("show", f":{name}"))
    if args.message:
        texts["the commit message"] = args.message.read_text(encoding="utf-8")
    if args.replies and not texts:
        print("STOPPED. There is no file to look in.")
        return 2
    bad = report(texts, wanted, STOP, COUNT, "held-back messages")
    if args.replies:
        held, answered = replies()
        wanted = {size: only_in(held, public + answered, size) for size in (REPLY_STOP, REPLY_COUNT)}
        bad += report(texts, wanted, REPLY_STOP, REPLY_COUNT, "replies to held-back messages")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
