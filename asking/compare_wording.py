#!/usr/bin/env python3
"""How much wording each of the 22 messages shares with the sealed capture's ten questions.

Written 2026-12-23 by Claude (Opus 5.6), an AI model.

    python3 -I asking/compare_wording.py

It compares the question part of each private message (without the opening note) with the ten
questions in docs/capture/questions.md, and prints names and counts only, never any words:

  longest   the longest run of words, in the same order, that both share
  runs of 4 how many different runs of four words the message shares with any of the ten
  of        how many different runs of four words the message has
  nearest   the earlier question it shares the most runs of four with
  uncommon  how many different words both share, leaving out very common words, and out of how many

The sealed capture's answers are not opened. This looks at questions only.
"""
import pathlib
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
from build_messages import earlier_ten, quotes_under      # noqa: E402
from check_no_leak import runs, words                      # noqa: E402

COMMON = set("""a about all an and any are as at be been before but by can could did do does doing for from had has
have how i if in into is it its me more most my no not of on one or other our over own said say she so some something
than that the their them then there these they thing things this those to too up us was we were what when where which
who whom why will with would you your yours yourself anything""".split())


def longest_shared(a: list, b: list) -> int:
    best, row = 0, [0] * (len(b) + 1)
    for x in a:
        row = [0] + [row[j] + 1 if x == y else 0 for j, y in enumerate(b)]
        best = max(best, max(row))
    return best


def compare(text: str, earlier: dict) -> str:
    mine, four = words(text), runs(text, 4)
    longest = max(longest_shared(mine, words(t)) for t in earlier.values())
    shared = {n: len(four & runs(t, 4)) for n, t in earlier.items()}
    every = set().union(*(runs(t, 4) for t in earlier.values()))
    nearest = max(shared, key=shared.get)
    content = set(mine) - COMMON
    theirs = set().union(*(set(words(t)) for t in earlier.values()))
    return (f"{longest:7} {len(four & every):9} {len(four):4}   "
            f"{(nearest + ' (' + str(shared[nearest]) + ')') if shared[nearest] else 'none':10} "
            f"{len(content & theirs):4} of {len(content)}")


def main() -> int:
    plan = tomllib.loads((HERE / "plan.toml").read_text(encoding="utf-8"))["asking"]
    folder = pathlib.Path(plan["private_messages_folder"]).expanduser()
    published = (HERE.parent / "docs" / "capture" / "questions.md").read_text(encoding="utf-8")
    ten = earlier_ten(published, "as published")
    earlier = {f"q{n:02d}": " ".join(item) for n, item in enumerate(ten, 1)}
    print("Overlap with the sealed capture's ten questions. Names and counts only.")
    print("Written by asking/compare_wording.py, a script by Claude (Opus 5.6), an AI model, 2026-12-23.")
    print(f"{'message':12} longest runs of 4   of   nearest    uncommon")
    for name in plan["messages"]:
        text = (folder / f"{name}.txt").read_text(encoding="utf-8")
        question = text.partition("\n\n")[2]
        print(f"{name:12} {compare(question, earlier)}" + ("   holds all ten by design" if name == "12" else ""))
    note = (folder / f"{plan['messages'][0]}.txt").read_text(encoding="utf-8").partition("\n\n")[0]
    old_note = " ".join(quotes_under(published, "The opening note", "###")[0])
    print(f"{'opening note':12} {compare(note, {'old note': old_note})}   compared with the earlier opening note")
    return 0


if __name__ == "__main__":
    sys.exit(main())
