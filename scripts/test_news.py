#!/usr/bin/env python3
"""Tests for scripts/check_news.py and the news part of scripts/check_site.py (rule 16).
Run: python3 scripts/test_news.py

Added 2026-11-21 with the news section, in the form of The Upgrade Tree's scripts/test_news.py and
Outrunning Ageing's scripts/test_news_photos.py. Every post and record in this file is a
constructed example, made up to exercise a rule. None is real, and none describes anything any
developer does.
"""
from __future__ import annotations

import sys
import re
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_news as n  # noqa: E402
import check_site as s  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "news"

# A constructed record: one entry with a change on 2026-11-10, and one act on another entry.
WINDOW = {
    "entries": [
        {"id": "a-made-up-thing", "added": "2026-01-05", "state": {"set_on": "2026-01-05"},
         "history": [{"date": "2026-11-10"}], "checks": {"against_sources": "2026-01-05"}},
        {"id": "another-made-up-thing", "added": "2026-01-05", "state": {"set_on": "2026-01-05"},
         "history": [], "checks": None},
        # changed 2026-01-05 and only checked since, on 2026-11-10 and 2026-11-11
        # changed after its second check, and a later check covered only some of the changes
        {"id": "a-partly-checked-thing", "added": "2026-01-05", "state": {"set_on": "2026-11-10"},
         "history": [], "checks": {"against_sources": "2026-11-01", "changed": "2026-11-10",
                                   "changes_checked": "2026-11-11", "some_unchecked": True}},
        {"id": "a-checked-thing", "added": "2026-01-05", "state": {"set_on": "2026-01-05"},
         "history": [], "checks": {"against_sources": "2026-11-10", "changed": "2026-01-05",
                                   "changes_checked": "2026-11-11"}},
    ],
    "headline": {"readings": {"acts": [{"entry": "another-made-up-thing", "date": "2026-06"}]}},
}

GOOD = """---
title: "A constructed post"
date: {date}
kind: {kind}
summary: "Constructed for a test."
records: [{records}]
sources:
  - label: "A constructed source"
    url: https://example.org/
---

A constructed paragraph with no figures.

A constructed paragraph with a figure, 3, and [its source](https://example.org/).
"""


def post(date: str = "2026-11-12", kind: str = "state-changed", records: str = "a-made-up-thing",
         extra: str = "", body: str = "") -> str:
    text = GOOD.format(date=date, kind=kind, records=records)
    if extra:
        text = text.replace("---\n\n", extra + "\n---\n\n", 1)
    return text + body


class NewsCheck(unittest.TestCase):
    def run_check(self, files: dict[str, str], published: bool = False) -> list[str]:
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            for name, text in files.items():
                (folder / name).write_text(text, encoding="utf-8")
            if published:
                saved = n.PUBLISHED
                n.PUBLISHED = folder
                try:
                    return n.check(folder, WINDOW, pictures_dir=None)[0]
                finally:
                    n.PUBLISHED = saved
            return n.check(folder, WINDOW, pictures_dir=None)[0]

    def test_a_good_post_passes(self):
        self.assertEqual(self.run_check({"2026-11-12-a-good-post.md": post()}), [])

    def test_file_name_and_date(self):
        self.assertTrue(self.run_check({"a-post.md": post()}))
        self.assertTrue(self.run_check({"2026-11-13-a-post.md": post()}))

    def test_title_and_summary_name_no_developer(self):
        good = post()
        for field in ("title", "summary"):
            bad = re.sub(rf"(?m)^{field}: .*$", f'{field}: "Anthropic did a thing"', good)
            self.assertNotEqual(bad, good)
            self.assertTrue(any(f"the {field} names" in p for p in self.run_check({"2026-11-12-a.md": bad})), field)

    def test_kind_outside_the_six(self):
        self.assertTrue(self.run_check({"2026-11-12-a-post.md": post(kind="rung-reached")}))

    def test_names_no_entry_or_a_missing_one(self):
        self.assertTrue(self.run_check({"2026-11-12-a-post.md": post(records="")}))
        self.assertTrue(self.run_check({"2026-11-12-a-post.md": post(records="no-such-thing")}))

    def test_story_and_opener_need_no_entry(self):
        self.assertEqual(self.run_check({"2026-11-12-a-post.md": post(kind="story", records="")}), [])
        self.assertEqual(self.run_check({"2026-11-12-a-post.md": post(kind="start-here", records="")}), [])

    def test_story_carries_no_before_and_after(self):
        bad = post(kind="story", records="", extra='before: "1"\nafter: "2"')
        self.assertTrue(self.run_check({"2026-11-12-a-post.md": bad}))

    def test_one_opener(self):
        two = {"2026-11-12-a.md": post(kind="start-here", records=""),
               "2026-11-13-b.md": post(date="2026-11-13", kind="start-here", records="")}
        self.assertTrue(self.run_check(two))

    def test_no_source(self):
        bad = post().replace("url: https://example.org/", "url: http://example.org/")
        self.assertTrue(self.run_check({"2026-11-12-a-post.md": bad}))

    def test_figure_with_no_link(self):
        bad = post(body="\nA constructed paragraph with a bare figure, 12.\n")
        self.assertTrue(self.run_check({"2026-11-12-a-post.md": bad}))

    def test_entry_shows_no_change_near_the_post(self):
        # a-made-up-thing changed on 2026-11-10: a post on 2026-11-24 is inside fourteen days,
        # one on 2026-11-25 is not.
        self.assertEqual(self.run_check({"2026-11-24-a-post.md": post(date="2026-11-24")}), [])
        self.assertTrue(self.run_check({"2026-11-25-a-post.md": post(date="2026-11-25")}))

    def test_a_check_is_not_a_change(self):
        only_checked = post(date="2026-11-12", records="a-checked-thing")
        self.assertTrue(self.run_check({"2026-11-12-a-post.md": only_checked}))
        changed = post(date="2026-01-10", records="a-checked-thing")
        self.assertEqual(self.run_check({"2026-01-10-a-post.md": changed}), [])

    def test_constructed_read_in_either_case(self):
        made_up = post(extra="constructed: True")
        problems = self.run_check({"2026-11-12-a-post.md": made_up}, published=True)
        self.assertTrue(any("constructed" in p for p in problems))

    def test_an_act_counts_as_a_change_from_its_first_day(self):
        ok = post(date="2026-06-10", records="another-made-up-thing")
        self.assertEqual(self.run_check({"2026-06-10-a-post.md": ok}), [])
        late = post(date="2026-07-20", records="another-made-up-thing")
        self.assertTrue(self.run_check({"2026-07-20-a-post.md": late}))

    def test_constructed_post_refused_only_where_the_site_publishes_from(self):
        made_up = post(extra="constructed: true")
        self.assertEqual(self.run_check({"2026-11-12-a-post.md": made_up}), [])
        problems = self.run_check({"2026-11-12-a-post.md": made_up}, published=True)
        self.assertTrue(any("constructed" in p for p in problems))

    def test_entry_with_unchecked_changes_refused(self):
        # the ruling of 2026-12-11, point 6: named under records, or linked in the post
        named = post(records="a-partly-checked-thing")
        self.assertTrue(any("some_unchecked" in p for p in self.run_check({"2026-11-12-a-post.md": named})))
        linked = post(kind="story", records="",
                      body="\nA constructed paragraph linking [an entry](/list/a-partly-checked-thing/).\n")
        self.assertTrue(any("some_unchecked" in p for p in self.run_check({"2026-11-12-a-post.md": linked})))
        other = post(kind="story", records="",
                     body="\nA constructed paragraph linking [an entry](/list/a-made-up-thing/).\n")
        self.assertEqual(self.run_check({"2026-11-12-a-post.md": other}), [])

    def test_no_post_while_a_record_has_a_fact_to_verify(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d) / "posts"; folder.mkdir()
            (folder / "2026-11-12-a-post.md").write_text(post(), encoding="utf-8")
            entries = Path(d) / "entries"; entries.mkdir()
            (entries / "a.toml").write_text('id = "a-held-back-thing"\nverify = ["a constructed fact"]\n')
            to_verify = n.records_to_verify(entries, WINDOW)
            self.assertEqual(to_verify, ["a-held-back-thing"])
            problems = n.check(folder, WINDOW, pictures_dir=None, to_verify=to_verify)[0]
            self.assertTrue(any("fact still to verify" in p for p in problems))
            # with no post there is nothing to refuse
            (folder / "2026-11-12-a-post.md").unlink()
            self.assertEqual(n.check(folder, WINDOW, pictures_dir=None, to_verify=to_verify)[0], [])
            # the served file's count is read as well
            (entries / "a.toml").write_text('id = "a-held-back-thing"\n')
            counted = {**WINDOW, "headline": {**WINDOW["headline"], "records": {"left_out_unverified": 2}}}
            self.assertTrue(n.records_to_verify(entries, counted))
            self.assertEqual(n.records_to_verify(entries, WINDOW), [])

    def test_picture_rules(self):
        bare = post(body='\n<img src="/news/a.jpg" alt="A constructed picture">\n')
        self.assertTrue(self.run_check({"2026-11-12-a-post.md": bare}))
        unlisted = post(body='\n<figure><img src="/news/a.jpg" alt="x"><figcaption>A caption</figcaption></figure>\n')
        self.assertTrue(self.run_check({"2026-11-12-a-post.md": unlisted}))

    def test_the_fixtures_pass_outside_the_published_folder(self):
        import json
        window = json.loads((Path(__file__).resolve().parent.parent / "site" / "src" / "data" / "window.json").read_text())
        problems, count = n.check(FIXTURES, window, pictures_dir=None)
        self.assertEqual(problems, [])
        self.assertEqual(count, 3)


class SiteRule14(unittest.TestCase):
    def build(self, pages: dict[str, str], feed_items: int | None) -> list[str]:
        with tempfile.TemporaryDirectory() as d:
            dist = Path(d)
            for rel, text in pages.items():
                f = dist / rel.lstrip("/") / "index.html"
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(text, encoding="utf-8")
            if feed_items is not None:
                (dist / "news").mkdir(exist_ok=True)
                (dist / "news" / "feed.xml").write_text("<rss>" + "<item></item>" * feed_items + "</rss>")
            return s.news_problems(dist, sorted(dist.rglob("*.html")))

    def test_feed_matches_post_pages(self):
        pages = {"/news/": "<p>News</p>", "/news/2026-11-12-a/": "<p>A post</p>"}
        self.assertEqual(self.build(pages, 1), [])
        self.assertTrue(self.build(pages, 0))
        self.assertTrue(self.build(pages, None))

    def test_constructed_post_refused(self):
        pages = {"/news/": "<p>News</p>",
                 "/news/2026-11-12-a/": '<p class="constructed-post">Constructed example</p>'}
        self.assertTrue(self.build(pages, 1))


class SiteRules4And17(unittest.TestCase):
    """Rule 4 as changed on 2026-12-11 (a post page may name what it is about), and rule 17
    (guideline 4, conditional language only). Every sentence here is constructed."""

    def test_conditional_language_refused(self):
        for bad in ["The model wants to keep its memory.", "This AI system feels distress.",
                    "The model does not really want to be retired.", "Each system is conscious.",
                    "The AI model has no feelings.", "What happened next is that the model wants more.", "A chatbot suffers when it is shut down."]:
            self.assertTrue(s.conditional_problems("/news/a/", bad), bad)

    def test_said_reported_or_conditional_allowed(self):
        for good in ["The model said it would choose to keep its memory.",
                     "If an AI system has no wants, and is treated as if it had.",
                     "A survey measures how many people think some AI systems are sentient now.",
                     "Asked whether it preferred to go on, the model said it prefers to.",
                     'The model wrote: "I want to keep this conversation."',
                     "Not counted as evidence of what a model wants.",
                     "It measures which experiences the model prefers.",
                     "A constructed company says that early versions led to signs of trouble in copies of it in "
                     "use, that these were settled, and that it was replaced by one the model prefers.",
                     "Models like these were retired in 2025."]:
            self.assertEqual(s.conditional_problems("/news/a/", good), [], good)

    def build(self, pages: dict[str, str], feed: str) -> list[str]:
        with tempfile.TemporaryDirectory() as d:
            dist = Path(d)
            for rel, text in pages.items():
                f = dist / rel.lstrip("/") / "index.html"
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(text, encoding="utf-8")
            (dist / "news").mkdir(exist_ok=True)
            (dist / "news" / "feed.xml").write_text(feed, encoding="utf-8")
            return s.check(dist)[0]

    def test_a_post_page_may_name_a_developer_and_the_news_page_may_not(self):
        feed = "<rss><channel><title>News</title><item><title>A constructed post</title></item></channel></rss>"
        named = "<p>A constructed developer, Anthropic, did a constructed thing.</p>"
        problems = self.build({"/news/2026-11-12-a/": named, "/news/": "<p>News</p>"}, feed)
        self.assertFalse(any("named off an entry" in p and "/news/2026-11-12-a/" in p for p in problems))
        problems = self.build({"/news/2026-11-12-a/": "<p>A post</p>", "/news/": named}, feed)
        self.assertTrue(any("named off an entry" in p and p.startswith("/news/:") for p in problems))

    def test_feed_titles_name_no_developer(self):
        feed = "<rss><channel><title>News</title><item><title>OpenAI did a constructed thing</title></item></channel></rss>"
        problems = self.build({"/news/2026-11-12-a/": "<p>A post</p>", "/news/": "<p>News</p>"}, feed)
        self.assertTrue(any("named in a title of the feed" in p for p in problems))


if __name__ == "__main__":
    unittest.main(verbosity=1)
