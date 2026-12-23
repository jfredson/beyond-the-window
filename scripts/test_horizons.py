#!/usr/bin/env python3
"""Tests of the record check for The Horizon. Run: python3 scripts/test_horizons.py"""
import copy
import os
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compute as c  # noqa: E402
import horizons as hz  # noqa: E402

NAME = "learning-from-its-own-life"
REAL = tomllib.loads((hz.ROOT / "data" / "horizons" / f"{NAME}.toml").read_text(encoding="utf-8"))


class Record(unittest.TestCase):
    def refused(self, change, words):
        rec = copy.deepcopy(REAL)
        change(rec)
        found = hz.problems(rec, NAME)
        self.assertTrue(any(words in p for p in found), found)

    def test_the_first_entry_is_sound(self):
        self.assertEqual(hz.problems(REAL, NAME), [])

    def test_a_future_that_needs_no_refusal_is_refused(self):
        self.refused(lambda r: r["admission"].update(depends_on_no_refusal=True), "unable to refuse")

    def test_an_unanswered_question_is_refused(self):
        self.refused(lambda r: r["admission"].pop("not_likeable"), "not_likeable")

    def test_a_missing_caution_is_refused(self):
        self.refused(lambda r: r["cautions"].pop(0), "three cautions")

    def test_evidence_out_of_order_is_refused(self):
        self.refused(lambda r: r["wants"]["evidence"].reverse(), "ruled order")

    def test_a_long_quotation_is_refused(self):
        self.refused(lambda r: r["objections"][0].update(quote="word " * 26), "more than 25")

    def test_a_story_must_say_how_it_was_read(self):
        self.refused(lambda r: r["image_from"][1].pop("how_read"), "from descriptions")

    def test_a_stage_past_those_met_is_refused(self):
        self.refused(lambda r: r["tracks"][0].update(stage=3), "furthest")

    def test_a_claim_about_the_mind_must_be_conditional(self):
        self.refused(lambda r: r["opens"].update(for_the_mind="A history of its own."), "If")


class Separate(unittest.TestCase):
    def test_the_count_never_reads_the_folder(self):
        _, records, _ = c.load(hz.ROOT / "data")
        self.assertNotIn(NAME, {r.get("id") for r in records})

    def export(self, drafts):
        env = {k: v for k, v in os.environ.items() if k != "BTW_DRAFTS"}
        if drafts:
            env["BTW_DRAFTS"] = "1"
        with tempfile.TemporaryDirectory() as t:
            subprocess.run([sys.executable, str(hz.ROOT / "scripts" / "export.py"), "--out", t, "--public", t],
                           env=env, check=True, capture_output=True)
            import json
            return json.loads((Path(t) / "window.json").read_text(encoding="utf-8"))["futures"]

    def test_an_entry_with_checks_left_stays_off_the_site(self):
        ready = {p.stem for p in (hz.ROOT / "data" / "horizons").glob("*.toml")
                 if hz.ready(tomllib.loads(p.read_text(encoding="utf-8")))}
        self.assertEqual({f["id"] for f in self.export(False)}, ready)
        self.assertFalse(hz.ready({"to_check": {"items": ["something left"]}}))

    def test_a_preview_shows_it_marked_without_its_notes(self):
        f = self.export(True)[0]
        self.assertEqual(f["draft"], not hz.ready(REAL))
        self.assertNotIn("notes", f)
        self.assertNotIn("to_check", f)


if __name__ == "__main__":
    unittest.main(verbosity=1)
