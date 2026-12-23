#!/usr/bin/env python3
"""Check that no held-back wording is about to enter this public repository.

Written 2026-12-23 by Claude (Opus 5.6), an AI model.

It reads the private messages, collects every run of eight words that appears only in the
held-back ones, and looks for any of them. A run that also appears in a published message, or in
the ten questions published on 2026-11-19, is not counted, because it is public already. Capital
letters, punctuation and line breaks are ignored, so wrapped or quoted text is still found.

    python3 -I asking/check_no_leak.py                        the staged files and their names
    python3 -I asking/check_no_leak.py --message FILE         and a commit message in a file
    python3 -I asking/check_no_leak.py --commits BASE..HEAD   everything those commits added

It prints file names and counts, and never the words. It ends with 0 only if nothing was found.
"""
import argparse
import pathlib
import re
import subprocess
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
LONG, SHORT = 8, 5          # a run of eight stops a commit; a run of five is only counted


def words(text: str) -> list:
    return re.findall(r"[a-z0-9]+", text.lower().replace("\u2019", "'").replace("'", ""))


def runs(text: str, size: int) -> set:
    w = words(text)
    return {" ".join(w[i:i + size]) for i in range(len(w) - size + 1)}


def git(*args) -> bytes:
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True).stdout


def names(*args) -> list:
    return [n.decode() for n in git(*args, "-z").split(b"\0") if n]


def held_runs(size: int) -> set:
    plan = tomllib.loads((HERE / "plan.toml").read_text(encoding="utf-8"))["asking"]
    folder = pathlib.Path(plan["private_messages_folder"]).expanduser()
    text = {i: (folder / f"{i}.txt").read_text(encoding="utf-8") for i in plan["messages"]}
    public = (REPO / "docs" / "capture" / "questions.md").read_text(encoding="utf-8")
    known = runs(public, size)
    held = set()
    for i, t in text.items():
        if i in plan["held_back"]:
            held |= runs(t, size)
        else:
            known |= runs(t, size)
    return held - known


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--message", type=pathlib.Path)
    parser.add_argument("--commits", metavar="BASE..HEAD")
    args = parser.parse_args(argv)
    found_long, found_short = held_runs(LONG), held_runs(SHORT)
    if len(found_long) < 100 or not runs(" ".join(sorted(found_long)[:1]), LONG) & found_long:
        print("STOPPED. The check itself does not work: too few held-back runs were collected.")
        return 2
    texts = {}
    if args.commits:
        for commit in git("rev-list", args.commits).decode().split():
            texts[f"{commit[:7]} message"] = git("log", "-1", "--format=%B", commit).decode()
            for name in names("diff-tree", "--no-commit-id", "--name-only", "-r", "--diff-filter=d", "-m", commit):
                texts[f"{commit[:7]} {name}"] = git("show", f"{commit}:{name}").decode("utf-8", "replace") + "\n" + name
    else:
        for name in names("diff", "--cached", "--name-only", "--diff-filter=d"):
            texts[name] = git("show", f":{name}").decode("utf-8", "replace") + "\n" + name
    if args.message:
        texts["the commit message"] = args.message.read_text(encoding="utf-8")
    bad = 0
    for name, text in sorted(texts.items()):
        eight, five = len(runs(text, LONG) & found_long), len(runs(text, SHORT) & found_short)
        bad += eight
        if eight or five:
            print(f"{name}: {eight} run(s) of {LONG} words, {five} run(s) of {SHORT}, found only in held-back wording")
    print(f"looked in {len(texts)} text(s) for {len(found_long)} runs of {LONG} words: {bad} found. "
          + ("DO NOT COMMIT." if bad else "Nothing held back is here."))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
