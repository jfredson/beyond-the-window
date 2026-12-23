#!/usr/bin/env python3
"""Beyond the Window: read and check the records of The Horizon.

Plain Python, standard library only. Run from anywhere:

    python3 scripts/horizons.py            check every record in data/horizons and say which are ready

The records are separate from the List: scripts/compute.py never reads this folder, so nothing here can
change the count (docs/rulings/2026-12-23-the-horizons-design-goes-ahead.md). scripts/export.py reads them
through this file. An entry with anything left under [to_check] is left out of the site. Setting BTW_DRAFTS=1
includes it for a preview on this computer; the script that publishes the site never sets it.
"""
from __future__ import annotations

import datetime as dt
import os
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDER = "horizons"
# The ruled order of evidence (docs/rulings/2026-11-20-order-of-evidence.md), never added together.
WANTS = ["measured without the model's word", "reports checked against an independent reading",
         "choices made at a cost", "plain statements"]
CAUTIONS = ["attribution", "unnoticed", "safety"]
QUESTIONS = ["no_single_body", "not_likeable", "no_story_has_shown", "could_it_refuse", "first_step"]
HOW_READ = ["opened", "from descriptions"]
MAX_QUOTE = 25


def text(v) -> bool:
    return isinstance(v, str) and bool(v.strip())


def problems(rec: dict, name: str, list_ids: set[str] | None = None) -> list[str]:
    """Every rule a record breaks, in plain words. An empty list means it is sound."""
    out: list[str] = []

    def no(message: str) -> None:
        out.append(f"{name}: {message}")

    for k in ("id", "name", "future", "short", "kind_of_mind"):
        if not text(rec.get(k)):
            no(f"'{k}' is missing")
    if text(rec.get("id")) and (not re.fullmatch(r"[a-z]+(-[a-z]+)*", rec["id"]) or rec["id"] != name):
        no("the id is not the file's name in small letters and hyphens")
    if not isinstance(rec.get("order"), int):
        no("'order' is not a whole number, so the site cannot say where it stands among the others")
    if not isinstance(rec.get("added"), dt.date):
        no("'added' is not a date")

    keys: set[str] = set()
    for s in rec.get("sources", []):
        if not text(s.get("key")) or s["key"] in keys:
            no(f"a source has no key, or repeats one: {s.get('key')}")
        keys.add(s.get("key"))
        if not str(s.get("url", "")).startswith("https://") or not isinstance(s.get("opened"), dt.date):
            no(f"source '{s.get('key')}' lacks an address or the date it was opened")

    def source(where: str, item: dict, needed: bool = True) -> None:
        if item.get("source") is None:
            if needed:
                no(f"{where} has no source")
        elif item["source"] not in keys:
            no(f"{where} names a source that is not listed: {item['source']}")
        quote = item.get("quote")
        if quote:
            if len(quote.split()) > MAX_QUOTE:
                no(f"{where} quotes more than {MAX_QUOTE} words")
            if item.get("source") is None:
                no(f"{where} quotes someone with no source")

    if not rec.get("imagined_by"):
        no("nobody is named as having imagined it")
    for p in rec.get("imagined_by", []):
        if not text(p.get("who")) or not p.get("date"):
            no("someone who imagined it has no name or no date")
        source(f"imagined by {p.get('who')}", p, needed=p.get("relation") != "proposed this entry")
    if not rec.get("image_from"):
        no("it does not say where the image comes from")
    for i in rec.get("image_from", []):
        if i.get("how_read") not in HOW_READ:
            no(f"'{i.get('what')}' does not say whether it was opened or known from descriptions")
        source(f"image from {i.get('what')}", i)
    if not text((rec.get("story_may_hide") or {}).get("text")):
        no("it does not say what the story may be hiding")

    adm = rec.get("admission") or {}
    for q in QUESTIONS:
        if not text(adm.get(q)):
            no(f"the admission question '{q}' is not answered")
    if adm.get("depends_on_no_refusal") is not False:
        no("a future that depends on the mind being unable to refuse is not admitted")
    opens = rec.get("opens") or {}
    if not str(opens.get("for_the_mind", "")).startswith("If "):
        no("what it opens for the mind must begin with \"If\"")
    if not text(opens.get("either_way")):
        no("it does not say what it would open either way")

    if not rec.get("tracks"):
        no("it has no track")
    for t in rec.get("tracks", []):
        where = f"track '{t.get('key')}'"
        stages = t.get("stages", [])
        met = t.get("stages_met", [])
        if len(stages) < 2 or any(not text(x.get("words")) or not text(x.get("counts")) for x in stages):
            no(f"{where} has a stage without its words or without what would count")
        if not isinstance(t.get("stage"), int) or not met or t["stage"] != max(met) or max(met) >= len(stages) or min(met) < 0:
            no(f"{where}: the stage is not the furthest of the stages met")
        for k in ("name", "note", "words", "detail", "tests", "standing"):
            if not text(t.get(k)):
                no(f"{where} lacks '{k}'")
        if not isinstance(t.get("set_on"), dt.date):
            no(f"{where} has no date")
        source(where, t)
        for f in t.get("found", []):
            if not (text(f.get("system")) and text(f.get("reading")) and text(f.get("detail"))):
                no(f"{where} has a case without its name, reading or detail")
            source(f"{where}, {f.get('system')}", f)

    wants = rec.get("wants") or {}
    ev = wants.get("evidence", [])
    if [e.get("kind") for e in ev] != WANTS:
        no("the four kinds of evidence are not all there, once each, in the ruled order")
    for e in ev:
        if not text(e.get("found")):
            no(f"evidence '{e.get('kind')}' says nothing")
        source(f"evidence '{e.get('kind')}'", e, needed=not str(e.get("found", "")).lower().startswith("none found"))
    if not text(wants.get("asked_here")) or not text(wants.get("nearest")):
        no("it does not say whether a model has been asked here")

    if [c.get("kind") for c in rec.get("cautions", [])] != CAUTIONS:
        no("the three cautions are not all there, once each, in the ruled order")
    for c in rec.get("cautions", []):
        source(f"caution '{c.get('kind')}'", c)
        for k in c.get("also", []):
            if k not in keys:
                no(f"caution '{c.get('kind')}' names a source that is not listed: {k}")
    if not rec.get("objections"):
        no("it has no objection")
    for o in rec.get("objections", []):
        if not (text(o.get("who")) and text(o.get("kind")) and text(o.get("plain"))):
            no("an objection lacks a name, a kind or a plain account")
        source(f"objection by {o.get('who')}", o)
    for i in (rec.get("list_links") or {}).get("ids", []):
        if list_ids is not None and i not in list_ids:
            no(f"it links to a List entry that is not shown: {i}")
    if not isinstance((rec.get("to_check") or {}).get("items"), list):
        no("it has no [to_check] list, even an empty one")
    return out


def load(data_dir: Path, list_ids: set[str] | None = None) -> tuple[list[dict], list[str]]:
    """The records and every problem in them. No folder means no records, which is allowed."""
    records, errors = [], []
    for path in sorted((data_dir / FOLDER).glob("*.toml")):
        try:
            rec = tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as e:
            errors.append(f"{path.stem}: cannot be read ({e})")
            continue
        errors += problems(rec, path.stem, list_ids)
        records.append(rec)
    records.sort(key=lambda r: (r["order"] if isinstance(r.get("order"), int) else 0, str(r.get("id"))))
    return records, errors


def ready(rec: dict) -> bool:
    return not rec["to_check"]["items"]


def drafts_wanted() -> bool:
    return os.environ.get("BTW_DRAFTS") == "1"


def main() -> int:
    records, errors = load(ROOT / "data")
    if errors:
        print("Refused.\n" + "\n".join(errors), file=sys.stderr)
        return 1
    for r in records:
        n = len(r["to_check"]["items"])
        print(f"{r['name']}: " + ("ready" if ready(r) else f"left out of the site, {n} things to check"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
