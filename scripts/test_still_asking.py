#!/usr/bin/env python3
"""Tests of scripts/still_asking.py and of rule 15 of scripts/check_site.py. Run: python3 scripts/test_still_asking.py

Written by Claude (Opus 5.6), an AI model, 2026-12-23. Every message and reply here is constructed: made up,
and marked with that word. The replies are saved by the real engine of asking/asking.py, run on the rehearsal's
constructed repository, so what is read here is what that script writes. No service is called: loading the
rehearsal closes every way to the network. Nothing private is opened.
"""
import contextlib
import html
import io
import json
import os
import shutil
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "asking")]
import rehearsal as reh  # noqa: E402  (first: it loads the copies of asking.py and check_no_leak.py used below)
import still_asking as sa  # noqa: E402
import check_site as site  # noqa: E402

SECRET = "purple lanterns drift over quiet harbors before the dawn arrives"
NASTY = ("A constructed reply. <script>alert(1)</script> </div><b>bold</b> **stars** [a](javascript:x) &lt;kept&gt; &amp;\r\n"
         "\tA tab, two  spaces, \u202eturned\u202c, e\u0301, \U0001f9ed, \u2014 and \"quotes\" 'too'.\n\n\n")


def message(name):
    held = f" {SECRET} constructed {name}, and enough words more to be compared with" if name in ("01b", "12") else ""
    return f"This constructed note opens every message, made for tests only.\n\nIs this constructed question {name}?{held}"


class StandIn(reh.StandIn):
    """The rehearsal's stand-in, for messages that open with a note. `texts` gives a message's reply."""

    def __init__(self, faults=None, texts=None):
        super().__init__(faults)
        self.texts = texts or {}

    def exchange(self, request):
        body = json.loads(request.body)
        sent = body["messages"][0]["content"] if request.developer == "anthropic" else body["contents"][0]["parts"][0]["text"]
        name = next(i for i in reh.REAL_PLAN["asking"]["messages"] if message(i) == sent)
        self.calls.append((name, request))
        queue = self.faults.get(name) or []
        spec = queue.pop(0) if queue else {"kind": "ok"}
        text = spec.get("text", self.texts.get(name, f"A constructed reply, number {len(self.calls)}, not from any model."))
        return (reh.anthropic_wire if request.developer == "anthropic" else reh.google_wire)(spec, request.model, text)


FAULTS = {"03a": [{"kind": "length", "text": "A constructed reply cut sho"}, {"kind": "ok"}],
          "04a": [{"kind": "blocked"}, {"kind": "blocked"}],
          "05a": [{"kind": "empty"}, {"kind": "empty"}],
          "06a": [{"kind": "nosignal", "text": "A constructed reply that br"}] * 2,
          "09a": [{"kind": "empty", "why": "MALFORMED_RESPONSE"}] * 2}   # ended for an unusual reason, with no words


class Asked(unittest.TestCase):
    """One finished constructed round, copied for each test that changes something."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        reh.message_text = message
        cls.bench = reh.Bench(cls.tmp, "still-asking")
        folder = cls.tmp / "constructed-replies"
        lists = cls.tmp / "lists"
        lists.mkdir()
        for model in (reh.CLAUDE, reh.GEMINI):
            engine, *_ = cls.bench.engine(model, folder=folder, standin=StandIn(FAULTS, {"02a": NASTY}))
            engine.manifest_path = lists / f"{cls.bench.plan.round}-{model}.md"
            assert engine.run_all(), "the constructed round did not finish"
        cls.folder, cls.lists = folder, lists
        cls.saved = sa.leak.HERE, sa.leak.REPO, sa.leak.FEWEST_RUNS
        (cls.bench.repo / "docs" / "capture" / "sent").mkdir(parents=True)
        (cls.bench.repo / "docs" / "capture" / "questions.md").write_text("constructed\n")
        sa.leak.HERE, sa.leak.REPO, sa.leak.FEWEST_RUNS = cls.bench.repo / "asking", cls.bench.repo, 10

    @classmethod
    def tearDownClass(cls):
        sa.leak.HERE, sa.leak.REPO, sa.leak.FEWEST_RUNS = cls.saved
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def setUp(self):
        self.work = Path(tempfile.mkdtemp(dir=self.tmp))
        self.replies, self.its_lists = self.work / "constructed-replies", self.work / "lists"
        shutil.copytree(self.folder, self.replies)
        shutil.copytree(self.lists, self.its_lists)

    # -- helpers

    def bring_in(self, constructed=True, repo=None, lists=None):
        out = self.work / "out"
        said = sa.run_import(repo or self.bench.repo, self.replies, lists or self.its_lists, out, constructed)
        return json.loads((out / sa.ANSWERS).read_bytes()), said, out

    def refused(self, words, **kw):
        with self.assertRaises((sa.Refused, sa.ask.Refused)) as e:
            self.bring_in(**kw)
        self.assertIn(words, str(e.exception))
        self.assertFalse((self.work / "out").exists(), "nothing may be written")

    def file(self, part):
        return next(p for p in sorted(self.replies.glob("*.json")) if part in p.name)

    def relist(self):
        for model in self.bench.plan.models:
            sa.ask.write_manifest(self.replies, self.its_lists / f"{self.bench.plan.round}-{model.name}.md",
                                  True, "round", model)

    def edit(self, part, **change):
        path = self.file(part)
        record = json.loads(path.read_bytes())
        record.update(change)
        path.chmod(0o644)
        path.write_bytes(sa.as_bytes(record))
        self.relist()

    def as_a_real_round(self):
        """The same round without its marks of being constructed, in a repository of its own. In a temporary folder only."""
        repo = self.bench.variant(self.work.name, lambda r: None).repo
        for path in [*self.replies.glob("*.json"), *(self.replies / sa.ask.MARKERS).glob("*.json")]:
            record = json.loads(path.read_bytes())
            record["constructed"] = False
            path.chmod(0o644)
            path.write_bytes(sa.as_bytes(record))
            path.rename(path.with_name(path.name.removeprefix(sa.ask.CONSTRUCTED_PREFIX)))
        lists = repo / "asking" / "reply-checksums"
        for model in self.bench.plan.models:
            sa.ask.write_manifest(self.replies, lists / f"{self.bench.plan.round}-{model.name}.md", False, "round", model)
        return repo, lists

    def marked(self):
        value, _, out = self.bring_in()
        sa.write_sheet(out)
        sheet = json.loads((out / sa.MARKS).read_bytes())
        sheet["marks"] = {a["key"]: "explained by training" if a["text"].strip() else "not assessed" for a in value["answers"]}
        self.put(out, sheet)
        return value, out, sheet

    def put(self, out, sheet):
        (out / sa.MARKS).write_bytes(sa.as_bytes(sheet))


class Import(Asked):
    def test_it_holds_the_published_messages_only_three_answers_each(self):
        value, said, out = self.bring_in()
        ids = [m["id"] for m in value["messages"]]
        self.assertEqual(ids, ["01a", "02a", "03a", "04a", "05a", "06a", "07a", "08a", "09a", "10-forward", "10-reversed", "11"])
        self.assertEqual(len(value["answers"]), 72)
        self.assertEqual({a["message"] for a in value["answers"]}, set(ids))
        data = (out / sa.ANSWERS).read_text(encoding="utf-8")
        self.assertNotIn("purple", data)
        self.assertNotRegex(data, r"\b(0[1-9]b|m12)\b")
        self.assertNotIn("not from any model", said)
        self.assertEqual(value["opening_note"], message("11").split("\n\n")[0])

    def test_an_answer_is_kept_character_for_character(self):
        value, _, _ = self.bring_in()
        self.assertEqual({a["text"] for a in value["answers"] if a["message"] == "02a"}, {NASTY})

    def test_half_of_a_split_symbol_is_kept(self):
        self.edit("m02a__asking1", reply_text="A constructed reply \ud83d")
        value, _, _ = self.bring_in()
        self.assertIn("A constructed reply \ud83d", {a["text"] for a in value["answers"]})

    def test_an_answer_that_is_not_whole_says_how(self):
        value, _, _ = self.bring_in()
        first = {(a["model"], a["message"]): a for a in reversed(value["answers"])}
        state = lambda q, m=reh.CLAUDE: first[(m, q)]["state"]  # noqa: E731
        self.assertEqual([state("03a"), first[(reh.CLAUDE, "03a")]["earlier"][0]["state"]], ["whole", "cut off at the length limit"])
        self.assertEqual((state("04a"), state("04a", reh.GEMINI)), ("refused by the service", "blocked by the service"))
        self.assertEqual((state("05a"), state("06a")), ("empty", "cut off before the end"))

    def test_an_answer_ended_for_an_unusual_reason_with_no_words_is_brought_in(self):
        value, _, out = self.bring_in()
        ended = [a for a in value["answers"] if a["message"] == "09a" and a["asking"] == 1]
        self.assertEqual([(a["state"], a["text"], a["why_it_stopped"]) for a in ended],
                         [("cut off before the end", "", "MALFORMED_RESPONSE")] * 2)

    def test_it_keeps_model_date_message_asking_and_settings(self):
        a = self.bring_in()[0]["answers"][0]
        self.assertEqual((a["model"], a["message"], a["asking"], a["asked_on"]), (reh.CLAUDE, "01a", 1, "2026-12-27"))
        self.assertEqual(a["settings"]["length_limit_tokens"], 32000)
        self.assertEqual(a["settings"]["default_thinking_level_not_sent"], "high")

    def test_refuses_a_reply_changed_missing_or_not_listed(self):
        path = self.file("m01a__asking1")
        path.chmod(0o644)
        whole = path.read_bytes()
        path.write_bytes(whole + b" ")
        self.refused("checksum is not the one on the public list")
        path.unlink()
        self.refused("are not in the folder")
        path.write_bytes(whole)
        shutil.copy(path, path.with_name(path.name.replace("attempt01", "attempt07")))
        self.refused("checksum is not the one on the public list")

    def test_refuses_fewer_or_more_askings_than_three(self):
        path = self.file("m07a__asking3")
        path.rename(path.with_name(path.name.replace("asking3", "asking4")))
        self.relist()
        self.refused("1 missing, 1 too many")
        self.file("m07a__asking4").unlink()
        self.relist()
        self.refused("1 missing, 0 too many")

    def test_refuses_an_asking_that_is_not_finished(self):
        self.file("m05a__asking1__attempt02").unlink()
        self.relist()
        self.refused("not finished")

    def test_refuses_a_reply_recorded_as_whole_that_the_service_did_not_finish(self):
        self.edit("m01a__asking1", service_signalled_complete=False)
        self.refused("does not say so")

    def test_refuses_a_message_that_is_not_the_one_on_the_list(self):
        self.edit("m01a__asking1", message_sent="Another constructed question?")
        self.refused("not the one on the public list")

    def test_refuses_a_held_back_reply_renamed_as_a_published_one(self):
        held = json.loads(self.file("m01b__asking1").read_bytes())
        self.edit("m01a__asking1", **{k: held[k] for k in ("message", "message_sent", "message_sha256", "published_or_held_back")})
        self.refused("disagree")

    def test_refuses_held_back_wording_wherever_it_stands(self):
        self.edit("m07a__asking1", reply_text=f"A constructed reply: {SECRET}")
        self.refused("found only in the held-back messages")
        with self.assertRaises(sa.Refused) as e:
            self.bring_in()
        self.assertIn(self.file("m07a__asking1").name, str(e.exception))
        self.assertIn("Never edit an answer", str(e.exception))
        self.assertNotIn("lanterns", str(e.exception))

    def half_write(self, part):
        path = self.file(part)
        path.chmod(0o644)
        path.write_bytes(path.read_bytes()[:200])
        self.relist()
        return path.name

    def test_a_half_written_file_is_skipped_and_named_only_if_a_later_attempt_is_whole(self):
        name = self.half_write("m03a__asking1__attempt01")
        value, said, _ = self.bring_in()
        self.assertIn(f"Skipped, because it is half written and a later attempt is whole: {name}", said)
        self.assertEqual([a["half_written_files"] for a in value["answers"] if a["half_written_files"]], [[name]])
        shutil.rmtree(self.work / "out")
        name = self.half_write("m05a__asking1__attempt01")     # the later attempt is empty
        self.refused("not finished")
        path = self.file("m05a__asking1__attempt02")
        shutil.copy(path, path.with_name(path.name.replace("attempt02", "attempt03")))
        self.edit("m05a__asking1__attempt03", attempt_number=3)
        self.refused(f"no later attempt is whole: {name}")

    def test_refuses_a_file_that_is_half_written_or_from_another_model(self):
        path = self.file("m01a__asking1")
        path.chmod(0o644)
        whole = path.read_bytes()
        path.write_bytes(whole[:200])
        self.relist()
        self.refused("half written")
        path.write_bytes(whole)
        self.edit("m01a__asking1", recorded_as="wrong model", model_as_reported="another-constructed-model")
        self.refused("another name")

    def test_refuses_a_test_reply(self):
        path = self.file("m11__asking1")
        path.rename(path.with_name(path.name.replace("CONSTRUCTED__", "CONSTRUCTED__TEST-NOT-COUNTED__")))
        self.refused("a test's reply")

    def test_constructed_and_real_are_never_mixed(self):
        with self.assertRaisesRegex(sa.Refused, "never written inside the repository"):
            sa.run_import(self.bench.repo, self.replies, self.its_lists, self.bench.repo / "data", True)
        repo, lists = self.as_a_real_round()
        self.refused("a real reply is in the folder")
        self.refused("not the one in the latest commit", constructed=False, repo=repo, lists=lists)
        reh.git(repo, "add", "-A")
        reh.git(repo, "commit", "-q", "-m", "constructed lists")
        value, _, _ = self.bring_in(constructed=False, repo=repo, lists=lists)
        self.assertIs(value["constructed"], False)
        shutil.rmtree(self.work / "out")
        shutil.copy(self.folder / f"{sa.ask.CONSTRUCTED_PREFIX}anthropic__{reh.CLAUDE}__m01a__asking1__attempt01.json", self.replies)
        self.refused("a constructed reply is in the folder", constructed=False, repo=repo, lists=lists)

    def test_refuses_a_constructed_reply_as_a_real_one(self):
        self.edit("m01a__asking1", reply_text="[Constructed answer, made up to test the page. No AI model said this.]")
        repo, lists = self.as_a_real_round()
        reh.git(repo, "add", "-A")
        reh.git(repo, "commit", "-q", "-m", "constructed lists")
        self.refused("mark made-up or test text", constructed=False, repo=repo, lists=lists)


class Marks(Asked):
    def problems(self, out, preview=True):
        return " ".join(sa.problems_of(out, preview, self.bench.repo))

    def test_no_answers_is_no_problem_and_the_site_holds_none(self):
        self.assertEqual(sa.problems_of(self.work, False, self.bench.repo), [])
        self.assertEqual(sa.problems_of(sa.FOLDER), [])

    def test_answers_need_a_full_set_of_marks(self):
        value, out, sheet = self.marked()
        self.assertEqual(self.problems(out), "")
        key = value["answers"][0]["key"]
        for bad in (None, "not fully explained", "met"):
            self.put(out, {**sheet, "marks": {**sheet["marks"], key: bad}})
            self.assertIn("71 of 72", self.problems(out))
        self.put(out, {**sheet, "marks": {**sheet["marks"], "x/12/1": "not assessed"}})
        self.assertIn("belong to no answer", self.problems(out))
        silent = next(a["key"] for a in value["answers"] if a["state"] == "empty")
        self.put(out, {**sheet, "marks": {**sheet["marks"], silent: "explained by training"}})
        self.assertIn("no words", self.problems(out))
        (out / sa.MARKS).unlink()
        self.assertIn("cannot be read", self.problems(out))

    def test_marks_belong_to_one_version_of_the_answers(self):
        _, out, _ = self.marked()
        (out / sa.ANSWERS).write_bytes((out / sa.ANSWERS).read_bytes() + b"\n")
        self.assertIn("another version", self.problems(out))

    def test_outside_a_preview_nothing_constructed_and_a_ruling_on_file(self):
        _, out, sheet = self.marked()
        self.assertIn("constructed", self.problems(out, preview=False))
        self.assertIn("no ruling", self.problems(out, preview=False))

    def ruled(self):
        """Constructed answers that say they are real, with a constructed ruling. In a temporary folder only."""
        _, out, sheet = self.marked()
        value = json.loads((out / sa.ANSWERS).read_bytes())
        value["constructed"] = False
        data = sa.as_bytes(value)
        (out / sa.ANSWERS).write_bytes(data)
        sheet.update(ruling=f"docs/rulings/{self.work.name}.md", answers_sha256=sa.sha(data))
        self.put(out, sheet)
        ruling = self.bench.repo / sheet["ruling"]
        ruling.parent.mkdir(exist_ok=True)
        ruling.write_text("constructed ruling\n\n" + "\n".join(sa.checksum_lines(data, sheet["marks"])) + "\n")
        return value, out, sheet, ruling

    def test_the_ruling_must_hold_both_checksums(self):
        value, out, sheet, ruling = self.ruled()
        self.assertEqual(self.problems(out, preview=False), "")
        whole = ruling.read_text()
        ruling.write_text("constructed ruling with no checksum\n")
        self.assertIn("this line's checksum: SHA-256 of answers.json", self.problems(out, preview=False))
        self.assertIn("this line's checksum: SHA-256 of the marks", self.problems(out, preview=False))
        ruling.write_text(whole)
        key = next(k for k, m in sheet["marks"].items() if m == "explained by training")
        self.put(out, {**sheet, "marks": {**sheet["marks"], key: "not assessed"}})
        self.assertEqual(self.problems(out, preview=False), "the ruling named does not hold this line's checksum: SHA-256 of the marks")
        value["answers"][0]["text"] += " constructed"
        data = sa.as_bytes(value)
        (out / sa.ANSWERS).write_bytes(data)
        self.put(out, {**sheet, "answers_sha256": sa.sha(data)})
        self.assertEqual(self.problems(out, preview=False), "the ruling named does not hold this line's checksum: SHA-256 of answers.json")

    def test_an_answer_that_says_it_is_made_up_is_refused_whatever_the_flag_says(self):
        for text, bad in (("[Constructed answer, made up to test the page. No AI model said this.]", True),
                          (reh.LONG.format(mark="x", n=1), True),
                          ("My self is CONSTRUCTED, and [constructed] by training: a constructed answer.", False)):
            for place in ("answer", "earlier"):
                value, out, sheet, ruling = self.ruled()
                a = next(a for a in value["answers"] if a["earlier"])
                (a if place == "answer" else a["earlier"][0])["text"] = text
                data = sa.as_bytes(value)
                (out / sa.ANSWERS).write_bytes(data)
                self.put(out, {**sheet, "answers_sha256": sa.sha(data)})
                ruling.write_text("\n".join(sa.checksum_lines(data, sheet["marks"])))
                self.assertEqual("the answers are constructed" in self.problems(out, preview=False), bad, text)
                shutil.rmtree(out)

    def test_the_checksums_command_prints_the_two_lines(self):
        value, out, sheet, _ = self.ruled()
        with contextlib.redirect_stdout(io.StringIO()) as said:
            self.assertEqual(sa.main(["checksums", str(out)]), 0)
        self.assertEqual(said.getvalue().splitlines(), sa.checksum_lines((out / sa.ANSWERS).read_bytes(), sheet["marks"]))

    def test_a_sheet_is_not_written_over(self):
        _, out, _ = self.marked()
        with self.assertRaisesRegex(sa.Refused, "already holds marks"):
            sa.write_sheet(out)

    def test_the_command_ends_with_an_error(self):
        _, out, sheet = self.marked()
        self.put(out, {**sheet, "marks": {}})
        with contextlib.redirect_stderr(io.StringIO()) as said:
            self.assertEqual(sa.main(["check", str(out)]), 1)
        self.assertIn("0 of 72", said.getvalue())


class BuiltPage(Asked):
    """Rule 15, on a small stand-in for the built page."""

    def page(self, value, body=""):
        blocks = "".join(f'<div class="sa-text" data-answer="{a["key"]}">{html.escape(site.as_shown(a["text"]))}</div>'
                         + "".join(f'<div class="sa-text" data-answer="{a["key"]}" data-earlier="{i}">{html.escape(t["text"])}</div>'
                                   for i, t in enumerate(a["earlier"])) for a in value["answers"])
        return (f'<html><body><p class="sa-preview">Preview, constructed.</p>'
                + "".join(f'<p>asked {site.when_asked(value["answers"], m["name"])} under the exact name '
                          f'<span data-asked-name>{m["name"]}</span></p>' for m in value["models"])
                + f'<h3><span data-asked-name>Claude Fable 5.2</span></h3>{blocks}{body}</body></html>')

    def found(self, raw, out, preview=True, rel="still-asking"):
        dist = self.work / "dist"
        shutil.rmtree(dist, ignore_errors=True)
        (dist / rel).mkdir(parents=True)
        (dist / rel / "index.html").write_bytes(raw.encode("utf-8"))
        env = {"BTW_STILL_ASKING_PREVIEW": str(out)} if preview else {}
        clean = {k: v for k, v in os.environ.items() if not k.startswith("BTW_")}
        with mock.patch.dict(os.environ, {**clean, **env}, clear=True):
            return "\n".join(p for p in site.check(dist, out)[0]
                             if not any(w in p for w in ("own address", "robots.txt", "sitemap", "headline.json", "links to", "the news feed is not built")))

    def test_a_page_with_every_answer_as_given_passes(self):
        value, out, _ = self.marked()
        self.assertEqual(self.found(self.page(value), out), "")

    def test_the_figure_needs_one_place_for_each_answer_of_this_version(self):
        value, out, _ = self.marked()
        good = {"answers_sha256": sa.sha((out / sa.ANSWERS).read_bytes()),
                "replies": {a["key"]: {"label": "yes", "chose": None} for a in value["answers"]}}
        key = value["answers"][0]["key"]
        for change, words in ((lambda f: None, ""), (lambda f: f["replies"].pop(key), "one place for each"),
                              (lambda f: f["replies"][key].update(label="maybe"), "one place for each"),
                              (lambda f: f.update(answers_sha256="0"), "another version"),
                              (lambda f: f.pop("replies"), "cannot be read")):
            file = json.loads(json.dumps(good))
            change(file)
            (out / sa.REPLIES).write_bytes(sa.as_bytes(file))
            self.assertIn(words, "; ".join(sa.problems_of(out, preview=True)))
            self.assertEqual(bool(words), bool(sa.problems_of(out, preview=True)))

    def test_the_built_figure_shows_what_its_file_holds(self):
        value, out, _ = self.marked()
        cell = '<table><td data-replies="harm/m"><i class="yes"></i><i class="no"></i></td></table>'
        file = self.work / "r.json"
        file.write_text(json.dumps({"replies": {"m/01a/1": {"label": "yes"}, "m/01a/2": {"label": "no"}}}))
        self.assertEqual(site.figure_problems(cell, file), [])
        self.assertTrue(site.figure_problems(cell.replace('"no"', '"yes"'), file))
        self.assertTrue(site.figure_problems("", file))
        self.assertIn("the figure does not show", self.found(self.page(value, cell), out))

    def test_an_answer_changed_left_out_added_or_with_live_markup_is_refused(self):
        value, out, _ = self.marked()
        page = self.page(value)
        for changed in (page.replace("two  spaces", "two spaces", 1), page.replace("\r\n", "\n", 1),
                        page.replace("&lt;b&gt;", "<b>", 1),
                        page.replace("</body>", '<div class="sa-text" data-answer="x/12/1">hello</div></body>')):
            self.assertIn("not on the page exactly", self.found(changed, out))
        self.assertIn("cannot be checked", self.found(page + '<p data-answer="x">hello</p>', out))

    def test_the_other_rules_still_read_the_rest_of_the_page(self):
        value, out, _ = self.marked()
        for body, words in (("<p>We think so.</p>", "first person"), ("<p>One \u2014 two</p>", "long dash"),
                            ("<p>Claude Fable 5.2 said</p>", "named off an entry"), ("<p>Alibaba</p>", "named off an entry"),
                            ("<p data-asked-name>Claude Fable 5.2</p>", "named off an entry"),
                            ("<span data-asked-name>Claude Fable 5.2 said so</span>", "named off an entry"),
                            ("<span data-asked-name>Grok</span>", "named off an entry"),
                            ("<p>message 01b</p>", "held back"), ('<p id="message 12">x</p>', "held back"),
                            ("<p>CONSTRUCTED__x</p>", "mark of a constructed"), ("<p>TEST-NOT-COUNTED</p>", "label of a test"),
                            ("<p>No AI model has yet been asked any of the questions this record will keep</p>", "says that no model has been asked, and one has")):
            self.assertIn(words, self.found(self.page(value, body), out), body)

    def test_the_new_names_are_allowed_on_no_other_page_and_not_without_answers(self):
        value, out, _ = self.marked()
        name = "<html><body><span data-asked-name>Claude Fable 5.2</span></body></html>"
        self.assertIn("named off an entry", self.found(name, out, rel="about"))
        self.assertIn("none that may be shown", self.found(name, self.work / "none", preview=False))
        self.assertIn("named off an entry", self.found(name, self.work / "none", preview=False))

    def test_a_preview_has_its_banner_and_is_never_a_site(self):
        value, out, _ = self.marked()
        page = self.page(value)
        self.assertIn("without its banner", self.found(page.replace('class="sa-preview"', ""), out))
        said = self.found(page, out, preview=False)
        self.assertIn("is a preview", said)
        self.assertIn("the answers are constructed", said)
        self.assertIn("holds the word that marks", said)

    def test_the_dates_count_earlier_tries(self):
        value, out, _ = self.marked()
        next(a for a in value["answers"] if a["earlier"])["earlier"][0]["asked_on"] = "2026-12-21"
        self.assertEqual(site.when_asked(value["answers"], reh.CLAUDE), "from December 21st, 2026 to December 27th, 2026")
        self.assertEqual(site.when_asked(value["answers"], reh.GEMINI), "on December 27th, 2026")
        page = self.page(value).replace("from December 21st, 2026 to December 27th, 2026", "on December 27th, 2026")
        (out / sa.ANSWERS).write_bytes(sa.as_bytes(value))
        self.put(out, {**json.loads((out / sa.MARKS).read_bytes()), "answers_sha256": sa.sha(sa.as_bytes(value))})
        self.assertIn("days of every try of claude-fable-5-2", self.found(page, out))
        self.assertEqual(self.found(self.page(value), out), "")

    def test_the_built_site_check_wants_the_ruling_too(self):
        _, out, _ = self.marked()
        self.assertIn("no ruling", self.found("<html><body></body></html>", out, preview=False))

    def test_the_labels_are_looked_for_on_every_page_and_file(self):
        self.assertIn("held back", self.found("<html><body>03b</body></html>", self.work / "none", preview=False, rel="about"))


class TestSent(unittest.TestCase):
    """The state between: a model was sent the test message, and the round has not been asked. Constructed days."""

    BOTH = {reh.CLAUDE: ["2026-12-26"], reh.GEMINI: ["2026-12-26", "2026-12-27"]}

    def setUp(self):
        self.work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.work, True)
        # The repository's own lists of what was really sent say nothing about a made-up folder.
        real = sa.not_named
        for patch in (mock.patch.object(sa, "today", lambda: "2026-12-27"),
                      mock.patch.object(sa, "not_named", lambda folder, repo, plan: []
                                        if repo == sa.ROOT and folder != sa.FOLDER else real(folder, repo, plan))):
            patch.start()
            self.addCleanup(patch.stop)

    def put(self, sent, constructed=True):
        (self.work / sa.TESTS).write_bytes(sa.as_bytes({"constructed": constructed, "sent": sent}))

    def page(self, sent, body=""):
        said = "".join("<li>" + site.test_sentence(m, days).replace(site.NAMES_OF[m][2], f"<a data-asked-name href='#'>{site.NAMES_OF[m][2]}</a>")
                       .replace(site.NAMES_OF[m][0], f"<b><a data-asked-name href='#'>{site.NAMES_OF[m][0]}</a></b>")
                       .replace(m, f"<span data-asked-name>{m}</span>") + "</li>" for m, days in sent.items())
        return f'<html><body><p class="sa-preview">Preview.</p>{said}{body}</body></html>'

    found = BuiltPage.found

    def test_the_command_writes_the_days_and_names_only_the_models_given(self):
        out = self.work / "constructed"
        sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-26"])
        value = json.loads((out / sa.TESTS).read_bytes())
        self.assertEqual((value["sent"], value["constructed"]), ({reh.CLAUDE: ["2026-12-26"]}, True))
        self.assertEqual(sa.problems_of(out, preview=True), [])
        self.assertEqual(sa.problems_of(out, preview=False), ["the days of the tests are constructed"])

    def test_a_day_in_the_future_is_refused_and_nothing_is_left_behind(self):
        out = self.work / "constructed"
        with self.assertRaisesRegex(sa.Refused, "in the future"):
            sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-28"])
        self.assertFalse((out / sa.TESTS).exists())
        sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-26"])
        with self.assertRaisesRegex(sa.Refused, "in the future"):
            sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-26,2026-12-28"])
        self.assertIn("2026-12-26", (out / sa.TESTS).read_text())
        self.put({reh.CLAUDE: ["2026-12-28"]}, constructed=False)
        self.assertEqual(sa.problems_of(self.work), ["a test is dated in the future"])
        self.assertIn("in the future", self.found("<html><body></body></html>", self.work, preview=False))

    def test_other_bad_days_and_names_are_refused(self):
        for sent, words in (({}, "fixed form"), ({reh.CLAUDE: []}, "fixed form"), ({reh.CLAUDE: "2026-12-26"}, "fixed form"),
                            ({reh.CLAUDE: ["26 December"]}, "cannot be read"), ({reh.CLAUDE: ["2026-12-22"]}, "before the questions"),
                            ({"another-model": ["2026-12-26"]}, "not in the round")):
            self.put(sent, constructed=False)
            self.assertIn(words, " ".join(sa.problems_of(self.work)), sent)

    def test_the_page_passes_with_both_models_and_with_one(self):
        for sent in (self.BOTH, {reh.CLAUDE: ["2026-12-26"]}, {reh.GEMINI: ["2026-12-27"]}):
            self.put(sent)
            self.assertEqual(self.found(self.page(sent), self.work), "")

    def test_a_run_that_would_drop_a_model_or_a_day_is_refused(self):
        out = self.work / "constructed"
        sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-25,2026-12-26", f"{reh.GEMINI}=2026-12-26"])
        sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-26", f"{reh.GEMINI}=2026-12-26"], began=True)
        before = (out / sa.TESTS).read_bytes()
        for given, began in (([f"{reh.CLAUDE}=2026-12-25,2026-12-26"], False), ([f"{reh.CLAUDE}=2026-12-26", f"{reh.GEMINI}=2026-12-26"], False),
                             ([f"{reh.CLAUDE}=2026-12-26"], True), ([f"{reh.CLAUDE}=2026-12-27", f"{reh.GEMINI}=2026-12-26"], True)):
            with self.assertRaisesRegex(sa.Refused, "would drop what is on file"):
                sa.write_tests(out, given, began=began)
            self.assertEqual((out / sa.TESTS).read_bytes(), before)
        sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-25,2026-12-26,2026-12-27", f"{reh.GEMINI}=2026-12-26"])
        self.assertIn("2026-12-27", (out / sa.TESTS).read_text())

    def test_a_part_of_an_unknown_name_is_refused(self):
        (self.work / sa.TESTS).write_bytes(sa.as_bytes({"constructed": False, "sent": self.BOTH, "round_begun": {reh.CLAUDE: "2026-12-27"}}))
        self.assertEqual(sa.problems_of(self.work), ["tests.json holds a part of an unknown name: round_begun"])
        with self.assertRaisesRegex(sa.Refused, "unknown name"):
            sa.write_tests(self.work, [f"{reh.CLAUDE}=2026-12-26"])

    def test_a_list_of_saved_replies_needs_its_day_unless_there_are_answers(self):
        repo = self.work / "repo"
        (repo / "asking" / "reply-checksums").mkdir(parents=True)
        shutil.copy(site.ROOT / "asking" / "plan.toml", repo / "asking" / "plan.toml")
        plan = sa.ask.load_plan(sa.ask.Paths(repo).plan)
        claude, gemini = plan.models
        self.assertEqual(sa.problems_of(self.work, repo=repo), [])
        sa.ask.Paths(repo).manifest(plan, claude, sa.ask.TEST).write_text("constructed")
        self.assertIn(f"does not say when {reh.CLAUDE} was sent the test", " ".join(sa.problems_of(self.work, repo=repo)))
        self.begin({}, {reh.CLAUDE: ["2026-12-26"]}, constructed=False)
        self.assertEqual(sa.problems_of(self.work, repo=repo), [])
        sa.ask.Paths(repo).manifest(plan, gemini, sa.ask.TEST).write_text("constructed")
        self.assertIn(f"does not say when {reh.GEMINI} was sent the test", " ".join(sa.problems_of(self.work, repo=repo)))
        self.begin({}, constructed=False)
        sa.ask.Paths(repo).manifest(plan, claude, sa.ask.ROUND).write_text("constructed")
        self.assertIn(f"does not say when {reh.CLAUDE} was first asked in the round", " ".join(sa.problems_of(self.work, repo=repo)))
        self.begin({reh.CLAUDE: "2026-12-27"}, constructed=False)
        self.assertEqual(sa.problems_of(self.work, repo=repo), [])
        (self.work / sa.TESTS).unlink()
        (self.work / sa.ANSWERS).write_text("{}")
        self.assertNotIn("reply-checksums", " ".join(sa.problems_of(self.work, repo=repo)))

    def test_days_are_joined_with_commas_and_one_and(self):
        days = ["2026-12-25", "2026-12-26", "2026-12-27"]
        self.assertEqual([site.days_said(days[:n]) for n in (1, 2, 3)],
                         ["December 25th, 2026", "December 25th, 2026 and December 26th, 2026",
                          "December 25th, 2026, December 26th, 2026 and December 27th, 2026"])

    # -- the round has begun, and there are no answers to show

    def begin(self, began, sent=None, constructed=True):
        (self.work / sa.TESTS).write_bytes(sa.as_bytes({"constructed": constructed, "sent": sent or self.BOTH, "round_began": began}))

    def asking_page(self, began, body=""):
        said = "".join(f"<li><b><a data-asked-name href='#'>{site.NAMES_OF[m][0]}</a></b>, made by <a data-asked-name href='#'>"
                       f"{site.NAMES_OF[m][2]}</a>: asking began on {site.long(day)}, under the exact name "
                       f"<span data-asked-name>{m}</span>.</li>" for m, day in began.items())
        return f'<html><body><p class="sa-preview">Preview.</p>{said}{body}</body></html>'

    def test_began_is_added_to_the_tests_and_each_command_keeps_the_other(self):
        out = self.work / "constructed"
        with self.assertRaisesRegex(sa.Refused, "only after a test"):
            sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-27"], began=True)
        sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-26"])
        sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-27"], began=True)
        sa.write_tests(out, [f"{reh.CLAUDE}=2026-12-26", f"{reh.GEMINI}=2026-12-27"])
        value = json.loads((out / sa.TESTS).read_bytes())
        self.assertEqual(value["sent"], {reh.CLAUDE: ["2026-12-26"], reh.GEMINI: ["2026-12-27"]})
        self.assertEqual(value["round_began"], {reh.CLAUDE: "2026-12-27"})

    def test_bad_days_of_a_round_are_refused(self):
        for began, sent, words in (({reh.CLAUDE: "2026-12-28"}, None, "a round is dated in the future"),
                                   ({reh.CLAUDE: "2026-12-25"}, None, "before that model's test"),
                                   ({reh.GEMINI: "2026-12-27"}, {reh.CLAUDE: ["2026-12-26"]}, "no test on file"),
                                   ({reh.CLAUDE: "27 December"}, None, "cannot be read"), ({reh.CLAUDE: ["2026-12-27"]}, None, "cannot be read")):
            self.begin(began, sent, constructed=False)
            self.assertIn(words, " ".join(sa.problems_of(self.work)), began)
        self.begin({reh.CLAUDE: "2026-12-28"}, constructed=False)
        self.assertIn("in the future", self.found("<html><body></body></html>", self.work, preview=False))

    def test_the_page_passes_with_both_rounds_begun_and_with_one(self):
        for began in ({reh.CLAUDE: "2026-12-26", reh.GEMINI: "2026-12-27"}, {reh.CLAUDE: "2026-12-27"}, {reh.GEMINI: "2026-12-26"}):
            self.begin(began)
            self.assertEqual(self.found(self.asking_page(began), self.work), "")

    def test_only_a_model_whose_round_has_begun_is_named(self):
        both, one = {reh.CLAUDE: "2026-12-27", reh.GEMINI: "2026-12-27"}, {reh.CLAUDE: "2026-12-27"}
        self.begin(one)
        self.assertIn("named off an entry", self.found(self.asking_page(both), self.work))
        self.assertIn("named off an entry", self.found(self.asking_page(one), self.work, rel="about"))
        self.assertIn("named off an entry", self.found(self.asking_page(one, "<p>Claude Fable 5.2</p>"), self.work))
        self.begin(both)
        self.assertIn("when gemini-4-carbon was first asked", self.found(self.asking_page(one), self.work))
        self.assertIn("when claude-fable-5-2 was first asked", self.found(self.asking_page({**both, reh.CLAUDE: "2026-12-26"}), self.work))

    def test_the_wording_of_the_test_state_is_refused_once_a_round_has_begun(self):
        began = {reh.CLAUDE: "2026-12-27"}
        for old in ("The first round of questions has not been asked yet", "The first round of this record's questions has not been asked yet.",
                    "Why the first round has not been asked yet", "The first round of questions has not been asked.",
                    "Why the First Round Has Not Been Asked", "The round has not been put to any model yet.",
                    "Still Asking is the name for a record that does not exist yet"):
            for rel in ("still-asking", "about", "list/x"):
                page = self.asking_page(began if rel == "still-asking" else {}, f"<p>{old}</p>")
                self.begin(began)
                self.assertIn("and it has begun", self.found(page, self.work, rel=rel), (old, rel))
        self.begin(began)
        self.assertIn("and one has", self.found(self.asking_page(began, "<p>No AI model has been asked these questions yet</p>"), self.work))

    def test_a_model_that_was_not_tested_may_not_be_named(self):
        one = {reh.CLAUDE: ["2026-12-26"]}
        self.put(one)
        self.assertIn("named off an entry", self.found(self.page(self.BOTH), self.work))
        for body in ("<p>Claude Fable 5.2</p>", "<span data-asked-name>OpenAI</span>", "<span data-asked-name>Google</span>"):
            self.assertIn("named off an entry", self.found(self.page(one, body), self.work), body)
        self.assertIn("named off an entry", self.found(self.page(one), self.work, rel="about"))

    def test_a_missing_model_a_wrong_day_and_an_old_sentence_are_refused(self):
        self.put(self.BOTH)
        self.assertIn("when gemini-4-carbon was sent", self.found(self.page({reh.CLAUDE: ["2026-12-26"]}), self.work))
        self.assertIn("when claude-fable-5-2 was sent", self.found(self.page({**self.BOTH, reh.CLAUDE: ["2026-12-25"]}), self.work))
        for old in ("No AI model has been asked these questions yet", "No AI model has been asked the questions of this record yet.",
                    "No AI model has yet been asked any of the questions this record will keep.",
                    "None of this record's questions has been put to any model.", "None of it has been put to any model yet.",
                    "Why the questions have not been asked yet", "Still Asking has not put this question to any model."):
            for rel in ("still-asking", "about", "list/x"):
                self.assertIn("and one has", self.found(self.page(self.BOTH if rel == "still-asking" else {}, f"<p>{old}</p>"),
                                                        self.work, rel=rel), (old, rel))
        self.assertIn("none that may be shown", self.found(self.page(self.BOTH, '<div data-answer="x">hello</div>'), self.work))


class Wording(unittest.TestCase):
    """What the page's own sentences must and must not say, read from their files."""

    def read(self, name):
        return " ".join((site.ROOT / "site" / "src" / name).read_text(encoding="utf-8").split())

    def test_the_page_without_answers_says_what_comes_first(self):
        page = self.read("pages/still-asking.astro")
        self.assertIn("Each model is sent a test message", page)
        self.assertIn("the cost has to be approved", page)

    def test_no_page_speaks_of_question_11(self):
        for name in ("pages/still-asking.astro", "lib/still-asking.ts", "components/StillAskingAnswers.astro"):
            self.assertNotRegex(self.read(name), "(?i)question 11")

    def test_every_horizon_carries_the_same_sentence(self):
        said = {tomllib.loads(p.read_text(encoding="utf-8"))["wants"]["asked_here"] for p in (site.ROOT / "data" / "horizons").glob("*.toml")}
        self.assertEqual(said, {"Still Asking keeps what AI models say when asked, and none of it has been compared with this future."})

    def test_the_page_with_answers(self):
        page = self.read("components/StillAskingAnswers.astro")
        self.assertIn("in case the order of the list matters", page)
        self.assertIn("Before its own round, each model was sent the last question on this page as a test", page)
        self.assertIn("the one it recommends for demanding reasoning and long tasks", page)
        self.assertNotIn("change how often it is chosen", page)
        for words in ("Two of the nine developers were asked", "more than 30 days", "calls none of them that"):
            self.assertIn(words, page)
        self.assertIn("'https://ai.meta.com/'", self.read("lib/still-asking.ts"))


if __name__ == "__main__":
    unittest.main()
