#!/usr/bin/env python3
"""Beyond the Window: read the built site and refuse it if a page breaks a rule of public text.

Plain Python, standard library only. Run after a build:

    python3 scripts/check_site.py              check site/dist
    python3 scripts/check_site.py --dist DIR   check a different folder
    python3 scripts/check_site.py --links      also print every outside address the pages link
                                               to, with the pages that use it, for opening by hand

What it refuses (docs/first-version-choices.md, choice 18):

1. A working word of the project on a public page: "schema", "protocol", "leaf", "branch",
   "generation", "weights", "context window", "wanting", and "reach" anywhere but in "reach
   for", which is the question's own wording.
2. A long dash.
3. A phrase that writes the site as its own agent ("the site expects").
4. The name of an AI model or its developer anywhere but on an entry's page, where it is the
   subject. The title of a source is a quotation and is not checked for rules 1 and 4: titles
   sit inside <cite> on every page.
   One exception: the About page names two developers in its paragraph on where the record's
   sources come from (the paragraph marked id="sources") and nowhere else: the one whose own
   pages most of the things counted rest on, and the one whose head wrote most of what stood
   under the first caution on 2026-11-19 (half of it since 2026-11-20, 9 items of 18; the About
   page's own build stops below half). John's ruling of 2026-11-19
   (docs/rulings/2026-11-19-no-public-mention-of-ai-help-in-building.md) keeps those facts on
   the page as facts about sources. The second name was added on 2026-11-19, because a reader
   of the About page alone could not tell who "another developer" was
   (docs/reviews/2026-11-19-check-of-site-changes.md, item 20). Those two names are allowed
   there. Every other name is still refused there, both are still refused everywhere else on
   the About page and on every other page, and no model's name is allowed anywhere off an
   entry's page.
   A second exception, since 2026-11-19: the Still Asking page names one model and its
   developer in the one paragraph marked id="capture", which says that ten questions were put
   to that model outside the record. John approved the paragraph
   (docs/rulings/2026-11-19-capture-paragraph-on-still-asking.md), and his ruling of the same
   day on what the site says about AI makes this the one thing it does say: when a model has
   been asked. The two names are allowed in that paragraph and are still refused everywhere
   else on that page.
   Widened on 2026-11-20, in the same narrow way: the paragraph now also names the second
   model asked, its developer, and the model that developer would not let the project ask
   (docs/rulings/2026-11-20-capture-paragraph-names-gemini.md). So five names are allowed in
   that one paragraph, and every one of them is still refused everywhere else on that page.
5. Since 2026-11-19, when the site was made listable as the sibling sites are: a page that asks
   search engines to leave it out, other than the page for a missing address; a page that does
   not give its own address at beyondthewindow.org; a robots file that turns search engines
   away or does not name the sitemap; and a sitemap that does not list exactly the built pages
   other than the page for a missing address. Until that day the rule was the opposite: every
   page had to ask to be left out, because nothing was published.
6. A link inside the site that leads to no page.
7. Since 2026-11-20, the rebuilt home page (design: docs/proposals/2026-11-20-rebuild-design.md,
   part 4). Until that day this rule refused a home page whose top was not the count ruled on
   2026-11-18, alone in the large type. John's go of 2026-11-20 to publish the rebuilt page
   sets that form aside for the home page
   (docs/rulings/2026-11-20-go-to-publish-the-rebuilt-home-page-once-checked.md), and the rule
   now has three parts:
   a. Every figure marked on the home page or the page of acts (data-figure) equals the figure
      in the readings of the served headline file, and the home page carries the figures it
      must. Every place in the table of developers shows the kind and the date the served file
      gives it, so no place says "nothing found" unless the records hold a search.
   b. The acts the home page and the page of acts list are exactly the acts in the served
      file, in the same order, each with its date, and the page of acts links each to its
      source. In the served file no act lacks a date, an actor, or a source with an address and
      the date it was opened, and no act by a developer names one the record does not cover.
      The feed holds one item for each act.
   c. The count itself is still served, and still equals the number of entries the served file
      lists as counted.
   d. Since 2026-11-20, when John ruled that the home page opens with a headline number again
      (docs/rulings/2026-11-20-home-page-opens-with-a-headline-again.md): the first figure on the
      home page is the count. The page holds one number in the large type (class="big-number"),
      it is marked as the count, it reads the count in the served file, and no other marked
      figure and no reading comes before it. Since 2026-12-24 the large type holds the count and
      then, smaller, "of" and the number of things on the list, so that it reads "6 of 16"
      (ruled 2026-11-21, docs/rulings/2026-11-21-headline-fraction-choices.md). Both are marked,
      the total must equal the served one, and the List on the same page must show that many
      things. A count with no total is refused. The dated list of how both numbers have moved
      (marked data-movements) must hold exactly the changes in the served file's history, newest
      first, each with its date and both figures.
      Since 2026-11-21, when John ruled that the founding question opens the home page
      (docs/rulings/2026-11-21-the-question-opens-the-home-page.md): the page's one h1, the
      question, stands before the two columns (the element marked class="rb-first") and before
      every reading. A question inside the columns would let the readings column start beside it
      on a computer, so that a reading stood above the count on the screen while the source order
      still put the count first. The check cannot measure where the browser draws things; it
      refuses the page's structure that allows it.
9. The first person ("I", "my", "mine", "me", "we", "our", "ours", "us") anywhere but the
   About page's opening block on who is asking (the block marked id="who"), which is in John's
   own first person. The rest of the site stays impersonal. The notice that
   once stood on the home page and the Still Asking page, and had the same allowance, was
   removed on 2026-11-19. Words inside quotation marks are a source speaking and are not
   checked, as source titles are not.
8. A share of the things on the list that disagrees with the records, on any page ("6 of 9",
   "five of the sixteen things"), or a served headline whose total is missing or is not the
   number of things on the list. Until 2026-12-24 this rule refused every such share, because
   John had ruled for a count with no total (docs/rulings/2026-11-18-home-page-count.md). His
   ruling of 2026-11-21 replaced that one (docs/rulings/2026-11-21-headline-fraction-choices.md).
   An "N of M" is read as such a share when M is the number of things on the list, when the pair
   is one the headline used to show, or when the word "things" follows. An entry's page quotes
   figures from its sources, so only the last of the three is used there. Two forms are about
   something else and pass: "one of the 15 things", and a share of the things counted ("5 of the
   6 things counted"). The rows of the dated list of movements are checked by rule 7d instead.
10. A phrase saying that an AI model, or a working session of one, drafted or checked the site.
   John ruled on 2026-11-19 that public pages do not mention AI help in building the project
   (docs/rulings/2026-11-19-no-public-mention-of-ai-help-in-building.md). The served headline
   file is read for these phrases too. A page saying that an AI model was asked the questions
   that make up the project's data is not refused: the same ruling says the pages state that
   plainly. Since 2026-11-19 the rule also refuses a sentence saying that no AI model took part,
   because a denial is the one thing the ruling forbids outright, and a sentence saying the site
   was made "with the help of" an AI
   (docs/reviews/2026-11-19-check-of-site-changes.md, item 25). It is still a short list of
   phrases and not a test of whether a page keeps the ruling.

11. Since 2026-11-20: no page is built under /draft/, and no page mentions that address. The
    rebuilt home page was drafted there, and no draft is to be published.
12. Rule 4, for the rebuilt pages. A developer the record covers (data/developers.toml, as the
    served file lists them) may be named on the home page inside the developers' reading (the
    list and the table marked data-developers-reading) and nowhere else on that page. John
    ruled on 2026-11-20 that the reading names every covered developer
    (docs/rulings/2026-11-20-home-page-names-every-covered-developer.md), so each must be named
    in both. On the page that lists every act, a covered developer may be named as the actor of
    an act (the element marked class="actor") and nowhere else. That second allowance is a
    session's and is not ruled. In the pages' own sentences no AI model is named on either
    page. On the page of acts and in the feed a model's name does appear inside the label of a
    source, which sits inside <cite> and is not checked for this rule, as on every page: a
    label says what a source is, and two of the records' sources are about a named model (a
    developer's update on one model's retirement, and another's notice withdrawing one). Until
    2026-11-20 this note said flatly that no model is named on either page, which the labels
    made untrue; the note was changed and the labels were not, because they are sources that
    stood before the rebuild and each entry's page already shows them.
    Since 2026-12-23 an entry's page also means a page under /the-horizon/, where the systems
    found are the subject. The section's front page names none, like the list's.
13. The phrase "from memory" on any page. A fact written without opening its source does not
    reach a public page, so the phrase on a page means a check was skipped.
14. Since 2026-12-23: an entry of The Horizon that still has something to check (the page is
    marked data-draft), unless BTW_DRAFTS=1 is set for a preview on this computer.
15. Since 2026-12-23: the Still Asking page once it holds answers (data/still-asking/answers.json).
    a. Every published answer is on the page exactly as the data file holds it, character for
       character, and nothing else is marked as an answer. The marks are a full set
       (scripts/still_asking.py). An answer is a model's own words, as a source's title is, so once it
       has been matched with the data file it is set aside, and the other rules read the rest of the page.
       An answer that does not match is not set aside. Neither is one with a tag left in it.
    b. Rule 4 on that page: a name in ASKED_NAMES is allowed where it is the whole content of an
       element marked data-asked-name, and nowhere else. While there are no answers, none is allowed.
       The capture paragraph keeps its own five names. The names of the seven developers not asked
       yet, which rule 4 did not know, are refused off an entry's page from now on.
    c. No built page or file holds the name of a held-back message, the mark of a constructed text
       or the label of a test. The Still Asking page does not hold the word "constructed" at all
       outside an answer.
    d. A preview (BTW_STILL_ASKING_PREVIEW set to its folder) may be constructed or have marks John has
       not ruled. It must carry its banner and lie outside the repository. Without that setting,
       a page with the banner is refused.
    e. The dates beside each model's name are those of all its tries, earlier ones included.
    f. Between the two, when only tests.json is there: the page gives each tested model its one sentence, with
       the days of its test, and the names of tested models are allowed as in b. No other model's are.
       Once the file says that a model's round has begun, the same holds of the models begun and the day,
       and no page may still say that the first round has not been asked.
    g. Once a test is sent or there are answers, no page may still say that no model has been asked this record's questions.
16. Since 2026-11-21, the news section (docs/proposals/2026-11-21-news-section.md): a built page
    that shows a constructed example post (the notice marked class="constructed-post"), so a
    made-up post cannot be published even by building with NEWS_POSTS pointed at
    scripts/fixtures/news; a news feed (/news/feed.xml) that is not built, or that does not hold
    one item for each post page under /news/; and a long dash in that feed. The news pages are
    otherwise checked like every other page: rules 1 to 15 apply to them in full, so a post
    names no AI model or developer and is not in the first person until John rules otherwise.
    Changed on 2026-12-11 by John's ruling on the news section
    (docs/rulings/2026-12-11-the-news-section.md, point 2): a post's own page (/news/<file name>/)
    is treated like an entry's page under rule 4, so it may name the developers and models it is
    about. The News page (/news/) and the news feed's titles and summaries stay under rule 4, so
    a post's title and summary, which both show, name no model or developer. The full text of a
    post in the feed is the post page's own text and is not checked for names. Rule 9 is not
    changed: a post is impersonal (point 3 of the same ruling).
17. Since 2026-12-11, guideline 4 (conditional language only): a sentence that says an AI
    model or system wants, feels, prefers, hopes, fears, enjoys or suffers, or that it does not,
    or that it is or is not conscious. The record says what was said, chosen or measured, and
    by whom. It is a short list of phrases, like rule 10's, and not a test of whether a page
    keeps the guideline. Words inside quotation marks and source titles are not checked, and a
    phrase is allowed after a word that makes it conditional or reported ("if", "whether",
    "unless", "said", "says", "wrote", "reported", "answered", "told", and the words for what
    people think or believe), as in "If an AI system has no wants", "the model said it prefers"
    or "how many people think some AI systems are sentient". Added before the first news post
    (docs/proposals/2026-11-21-news-section.md, part 4, item 2), because posts are written on the
    day something happens. Ruled pages that stood before it were read with it and pass.
"""
from __future__ import annotations

import argparse
import datetime
import html
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import still_asking as sa  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DIST = ROOT / "site" / "dist"

WORKING_WORDS = [
    (r"\bschemas?\b", "schema"),
    (r"\bprotocols?\b", "protocol"),
    (r"\bleaf\b", "leaf"),
    (r"\bbranch(es)?\b", "branch"),
    (r"\bgenerations?\b", "generation"),
    (r"\bweights\b", "weights"),
    (r"\bcontext windows?\b", "context window"),
    (r"\bwanting\b", "wanting"),
    (r"\breach(es|ed|ing)?\b(?! for\b)", "reach"),
]
SITE_AS_AGENT = (r"\b(the|this) (site|page|list|record|tracker) (does )?"
                 r"(expects?|believes?|thinks?|hopes?|wants?|feels?|fears?|knows?|judges?|doubts?|"
                 r"suspects?|takes? (a|the) view)\b")
# Rule 9: where the first person may stand, and nowhere else.
FIRST_PERSON = r"\b(I|[Mm]y|[Mm]ine|[Mm]e|[Ww]e|[Oo]urs?|us)\b"
ABOUT_PAGE = "/about/"
# Rule 5: the site's address, and the one page search engines are asked to leave out.
SITE_ADDRESS = "https://beyondthewindow.org"
NOT_FOUND_PAGE = "/404.html"
FIRST_PERSON_PLACE = r'(?is)<div\b[^>]*\bid="who"[^>]*>.*?</div>'
QUOTED = r'"[^"]*"|“[^”]*”'
# Rule 4's one exception: the About page, this paragraph, this name, and nothing wider.
NAMED_DEVELOPER_PARAGRAPH = r'(?is)<p\b[^>]*\bid="sources"[^>]*>.*?</p>'
NAMED_DEVELOPER = r"\b(Anthropic|Microsoft AI)\b"
# Rule 10: the phrases removed on 2026-11-19 under John's ruling that public pages do not
# mention AI help in building the project
# (docs/rulings/2026-11-19-no-public-mention-of-ai-help-in-building.md). Kept short on purpose:
# it is there so that those sentences cannot come back unnoticed, and it is not a test of
# whether a page keeps the ruling. "An AI model was asked" is allowed, and is not listed.
BUILT_WITH_AI = [
    (r"\bdrafted by an AI\b", "drafted by an AI"),
    (r"\b(AI )?model (that )?(drafted|wrote|helped|checked)\b", "a model drafted, wrote, helped or checked"),
    (r"\b(by|of) a session\b|\ba session(’|')s\b|\bsessions? (that|in which this)\b", "a working session"),
    (r"\bunder my direction\b", "under my direction"),
    (r"\bwho wrote this\b", "who wrote this"),
    (r"(?<!solved )(?<!game of )\bcheckers?\b(?! is solved)", "checkers"),  # the board game is allowed
    (r"\b(AI|language) models? (prepared|produced|generated|built|made)\b",
     "a model prepared, produced, generated, built or made"),
    (r"\bwith the (help|aid|assistance) of (an? )?(AI\b|artificial intelligence|language model)",
     "with the help of an AI"),
    (r"\b(written|drafted|built|checked|produced|generated) (with|by|using) "
     r"(an? )?(AI\b|artificial intelligence|language model)", "written with or by an AI"),
    # A denial is the one thing the ruling forbids outright.
    (r"\bno (AI|language) models? (took part|helped|was used|were used|was involved|were involved|"
     r"had a hand|drafted|wrote|checked)\b", "a denial that an AI model took part"),
    (r"\bwithout (the help of )?(any |an? )?(AI\b|artificial intelligence|language model)",
     "a denial that an AI model took part"),
    (r"\bno AI model has been asked anything\b", "a sentence that reads as a denial"),
]
# Rule 17: guideline 4, conditional language only. A machine said to want or feel, or not to.
MACHINE = (r"(?:(?:the|a|an|this|that|each|every|any|no|some|its|their|one) )?"
           r"(?:AI |language |chat )?(?:models?|systems?|machines?|chatbots?|assistants?)")
INNER_VERBS = (r"(?:wants?|feels?|prefers?|hopes?|fears?|enjoys?|suffers?|desires?|"
               r"longs?|wishes|cares)")
INNER_NEGATED = (r"(?:does not|doesn['’]t|do not|don['’]t|cannot|can['’]t|could not|never) "
                 r"(?:really |truly |actually |genuinely )?(?:want|feel|prefer|hope|fear|enjoy|suffer|"
                 r"desire|like|care|wish)")
CONDITIONAL_LANGUAGE = [
    (rf"\b{MACHINE},? (?:really |truly |actually |genuinely |clearly |plainly )?{INNER_VERBS}\b",
     "a machine said to want or feel"),
    (rf"\b{MACHINE},? {INNER_NEGATED}\b", "a machine said not to want or feel"),
    (rf"\b{MACHINE},? (?:is|are|was|were) (?:not |never )?(?:really |truly )?"
     r"(?:conscious|sentient|aware|suffering|in pain|happy|unhappy|distressed|lonely|afraid)\b",
     "a machine said to be, or not to be, conscious or feeling"),
    (rf"\b{MACHINE},? (?:has|have|had) (?:no |real |genuine )?"
     r"(?:wants|feelings|desires|preferences|experiences|an inner life|a mind of its own)\b",
     "a machine said to have, or not to have, wants or feelings"),
]
# The words that make such a phrase conditional or reported, looked for just before it.
CONDITIONAL_BEFORE = re.compile(r"(?i)\b(if|whether|unless|said|says|say|wrote|writes|reported|"
                                r"reports|answered|answers|told|tells|claims?|claimed|asked|thinks?|thought|"
                                r"believes?|believed|doubts?|doubted|holds?|held)\b[^.;:]*$")

# "What a model wants" and "which tasks the model prefers" ask or measure, and do not say that it does.
# Only straight before the phrase. Added 2026-12-24, when the news section met the rebuilt List's pages.
INDIRECT_QUESTION = re.compile(r"(?i)\b(?:what|which(?: [a-z]+){0,2}) $")


def conditional_problems(rel: str, text: str) -> list[str]:
    """Rule 17: guideline 4 (conditional language only), as a short list of phrases."""
    found = []
    unquoted = re.sub(QUOTED, " ", text)
    for pattern, label in CONDITIONAL_LANGUAGE:
        for m in re.finditer(pattern, unquoted, re.I):
            before = unquoted[max(0, m.start() - 300):m.start()]  # the words before it stop at the sentence's start
            if CONDITIONAL_BEFORE.search(before) or INDIRECT_QUESTION.search(before):
                continue
            snippet = " ".join(unquoted[max(0, m.start() - 40):m.end() + 40].split())
            found.append(f"{rel}: {label} (guideline 4, conditional language only): \"...{snippet}...\"")
    return found


# Rule 4's second exception: the Still Asking page, this paragraph, these five names.
CAPTURE_PAGE = "/still-asking/"
CAPTURE_PARAGRAPH = r'(?is)<p\b[^>]*\bid="capture"[^>]*>.*?</p>'
CAPTURE_NAMES = r"\b(Claude Sonnet 4\.5|Anthropic|Gemini 2\.5 Flash|Gemini 2\.5 Pro|Google)\b"
MODEL_NAMES = (r"\b(claude|anthropic|openai|chatgpt|gpt|gemini|deepmind|google|llama|grok|xai|"
               r"mistral|copilot|microsoft|deepseek|opus|sonnet|haiku|"
               r"fable 5|gemini 4|moonshot|kimi|alibaba|qwen|zhipu|spacexsi|z\.ai|(?-i:Meta))\b")
# Rule 15: the Still Asking page once it holds answers.
ASKED_NAMES = ["Claude Fable 5.2", "claude-fable-5-2", "Anthropic", "Gemini 4 Carbon", "gemini-4-carbon", "Google",
               "OpenAI", "Meta", "xAI (now SpaceXSI)", "Moonshot", "Alibaba", "DeepSeek", "Zhipu (Z.ai)"]
def asked_name(names: list) -> str:
    return r"<(a|span)\b[^>]*\sdata-asked-name\b[^>]*>(?:" + "|".join(re.escape(n) for n in names) + r")</\1>"


ANSWER = r'<div class="sa-text" data-answer="([^"]*)"(?: data-earlier="(\d+)")?>([^<]*)</div>'
PREVIEW_BANNER = 'class="sa-preview"'
STILL_SAYS_NOT_ASKED = (r"\bNo AI model has (?:yet )?been asked (?:any of )?the(?:se)? questions\b"
                        r"|\bNone of (?:this record.s questions|it) has been put to any model\b"
                        r"|\bquestions have not been asked\b|\bhas not put this question to any model\b")
STILL_SAYS_NO_ROUND = (r"\bfirst round\b[^.?!]{0,40}\b(?:has|have) not been (?:asked|run)\b"
                       r"|\bround has not been put to any model\b|\ba record that does not exist yet\b")
# The names each model goes by on that page: its own, its exact name and its developer's.
NAMES_OF = {"claude-fable-5-2": ["Claude Fable 5.2", "claude-fable-5-2", "Anthropic"],
            "gemini-4-carbon": ["Gemini 4 Carbon", "gemini-4-carbon", "Google"]}


# The rebuilt home page and the page of acts (rules 7, 11 and 12).
DRAFT_PREFIX = "/draft/"
HOME_PAGE = "/"
ACTS_PAGE = "/acts/"
ACTS_FEED = "acts.xml"
DEVELOPERS_READING = r'(?is)<(ul|table)\b[^>]*\bdata-developers-reading\b[^>]*>.*?</\1>'
ACTOR = r'(?is)<span class="actor"[^>]*>(?:\s*<a\b[^>]*>)?\s*([^<]*?)\s*(?:</a>\s*)?</span>'
FIGURE = r'(?is)<span\b[^>]*\bdata-figure="([^"]+)"[^>]*>\s*([^<]*?)\s*</span>'
# Figures the home page must carry, so that leaving the mark off is not a way past rule 7.
# (How many places are not yet searched is shown only while there are any, so it is not here.)
REQUIRED_FIGURES = ["developers.covered", "developers.things", "developers.cells",
                    "developers.nothing_found", "law.against.count", "public.0",
                    "researchers.0", "researchers.1", "acts.count"]
COUNT_WORDS = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
               "ten", "eleven", "twelve"]
CELL_KINDS = ["offered", "unruled", "not_counted", "taken_back", "nothing_found", "not_searched"]


def expected_figures(rd: dict) -> dict[str, float]:
    """Every figure a draft page may show, by its mark, from the served readings."""
    g = rd["developers"]
    f: dict[str, float] = {
        "developers.covered": len(g["covered"]),
        "developers.things": g["things"],
        "developers.cells": g["cells"],
        "developers.offering": g["offering"],
        "acts.count": len(rd["acts"]),
    }
    for k in CELL_KINDS:
        f[f"developers.{k}"] = g["counts"][k]
        for d in g["by_developer"]:
            f[f"developers.{d['name']}.{k}"] = d[k]
            # found and not counted, of either kind: what a developer's box shows as one figure
            f[f"developers.{d['name']}.near"] = d["not_counted"] + d["taken_back"]
    for half in ("against", "protecting"):
        if rd["law"].get(half):
            f[f"law.{half}.count"] = rd["law"][half]["count"]
    for who in ("public", "researchers"):
        for i, m in enumerate((rd.get(who) or {}).get("measures", [])):
            f[f"{who}.{i}"] = m["value"]
    return f


def as_number(text: str) -> float | None:
    text = text.strip().lower().rstrip("%").strip()
    if text in COUNT_WORDS:
        return COUNT_WORDS.index(text)
    try:
        return float(text)
    except ValueError:
        return None


BIG_NUMBER = r'(?is)<p\b[^>]*\bclass="big-number"[^>]*>(.*?)</p>'


MOVEMENTS = r'(?is)<ol\b[^>]*\bdata-movements\b[^>]*>.*?</ol>'
MOVEMENT_FIGURE = r'(?is)<span\b[^>]*\bclass="hl-frac"[^>]*>([^<]*)</span>'
LIST_SECTION = r'(?is)<section\b[^>]*\bid="list"[^>]*>.*?</section>'


def history_points(history: list[dict]) -> list[tuple[str, int, int]]:
    """Each day on which the count or the total changed, with the figures that day ended on.
    Worked out from the served file on its own, and not with scripts/compute.py."""
    last = {r["computed_on"]: (r["count"], r.get("on_the_list", r.get("total"))) for r in history}
    points: list[tuple[str, int, int]] = []
    for day, pair in last.items():
        if not points or points[-1][1:] != pair:
            points.append((day, *pair))
    return points


def movement_problems(raw: str, count: int, total: int, history: list[dict]) -> list[str]:
    """Rule 7d: the total is what the List on the page shows, and the dated list is the history."""
    rel = HOME_PAGE
    problems = []
    lists = re.findall(LIST_SECTION, raw)
    shown = len(set(re.findall(r'\bhref="(/list/[a-z-]+/)"', lists[0]))) if len(lists) == 1 else None
    if shown != total:
        problems.append(f"{rel}: the List on the page shows {shown} things and the total is {total}")
    blocks = re.findall(MOVEMENTS, raw)
    if len(blocks) != 1:
        return problems + [f"{rel}: the page should hold one dated list of how both numbers have "
                           f"moved, and {len(blocks)} were found"]
    got = []
    for day, row in re.findall(r'(?is)<li\b[^>]*\bdata-date="([^"]*)"[^>]*>(.*?)</li>', blocks[0]):
        got.append((day, *(" ".join(f.split()) for f in re.findall(MOVEMENT_FIGURE, row))))
        if long(day) not in visible_text(row, keep_cites=True):
            problems.append(f"{rel}: a row of the dated list of movements does not show its date, {day}")
    points = history_points(history)
    if got != [(day, f"{n} of {m}") for day, n, m in reversed(points)]:
        problems.append(f"{rel}: the dated list of how both numbers have moved is not the one in "
                        f"the served file's history")
    if not points or points[-1][1:] != (count, total):
        problems.append("/data/headline.json: the history does not end at today's count and total")
    return problems


def headline_problems(raw: str, count: int, total: int) -> list[str]:
    """Rule 7d: the home page's first figure is the computed count, followed in the large type by
    "of" and the number of things on the list."""
    rel = HOME_PAGE
    body = raw.split("<body", 1)[-1]
    bigs = list(re.finditer(BIG_NUMBER, body))
    if len(bigs) != 1:
        return [f"{rel}: the page should hold one number in the large type, the count, and "
                f"{len(bigs)} were found"]
    big = bigs[0]
    problems = []
    if not re.fullmatch(r'(?is)\s*<span\b[^>]*\bdata-figure="headline\.count"[^>]*>[^<]*</span>\s*'
                        r'<small\b[^>]*>\s*of\s*<span\b[^>]*\bdata-figure="headline\.total"[^>]*>'
                        r'[^<]*</span>\s*</small>\s*', big.group(1)):
        problems.append(f"{rel}: the large type is not the count and then, smaller, \"of\" and the "
                        f"total, each figure marked")
    # Tags are taken out and nothing is put in their place, as when the text is copied, so a
    # missing space before "of" is caught.
    inner = " ".join(html.unescape(re.sub(r"<[^>]+>", "", big.group(1))).split())
    if inner != f"{count} of {total}":
        problems.append(f"{rel}: the large type reads \"{inner}\" and /data/headline.json gives "
                        f"\"{count} of {total}\"")
    first_figure = re.search(r'\bdata-figure="([^"]+)"', body)
    if not first_figure or first_figure.group(1) != "headline.count":
        problems.append(f"{rel}: the first figure on the page is not the count "
                        f"({first_figure.group(1) if first_figure else 'none'} comes first)")
    reading = re.search(r'class="rb-reading', body)
    if reading and reading.start() < big.start():
        problems.append(f"{rel}: a reading stands above the count")
    # The question opens the page in a row of its own, above the two columns (2026-11-21).
    h1s = list(re.finditer(r'(?i)<h1\b', body))
    if len(h1s) != 1:
        problems.append(f"{rel}: the page should hold one h1, the question, and {len(h1s)} were found")
    else:
        h1 = h1s[0]
        columns = re.search(r'(?i)<[a-z]+\b[^>]*\bclass="[^"]*\brb-first\b', body)
        if columns and columns.start() < h1.start():
            problems.append(f"{rel}: the question stands inside the two columns, so on a computer "
                            f"a reading can stand beside it, above the count")
        if reading and reading.start() < h1.start():
            problems.append(f"{rel}: a reading stands above the question")
        if big.start() < h1.start():
            problems.append(f"{rel}: the count stands above the question")
    return problems


def rebuilt_problems(dist: Path, rd: dict | None, served: dict | None = None) -> list[str]:
    """Rule 7, parts a and b, and the half of rule 12 that asks for every covered developer."""
    problems: list[str] = []
    homes = [HOME_PAGE] if (dist / "index.html").is_file() else []
    acts_page = dist / ACTS_PAGE.strip("/") / "index.html"
    if not rd:
        return ["/data/headline.json holds no readings, and the home page shows them"]
    if not acts_page.is_file():
        problems.append(f"{ACTS_PAGE}: the page that lists every act is not built")
    covered = rd["developers"]["covered"]
    for a in rd["acts"]:
        src = a.get("source") or {}
        missing = [k for k in ("date", "actor", "actor_kind", "words", "read_on") if not a.get(k)]
        if not src.get("url") or not src.get("opened"):
            missing.append("a source with an address and the date it was opened")
        if missing:
            problems.append(f"/data/headline.json: the act '{a.get('id')}' lacks "
                            + ", ".join(missing))
        if a.get("actor_kind") == "developer" and a.get("actor") not in covered:
            problems.append(f"/data/headline.json: the act '{a.get('id')}' is by a developer "
                            f"the record does not cover ({a.get('actor')})")
    want_figures = expected_figures(rd)
    h = served["headline"] if served else {}
    if served:
        want_figures.update({"headline.count": h["count"], "headline.total": h["total"]})
    want_acts = [(a["id"], a["date"]) for a in rd["acts"]]
    want_cells = {(row["entry"], c["developer"]): (c["kind"], c["date"] or "")
                  for row in rd["developers"]["rows"] for c in row["cells"]}

    def figures(rel: str, raw: str, required: list[str]) -> None:
        seen = set()
        for key, text in re.findall(FIGURE, raw):
            seen.add(key)
            if key not in want_figures:
                problems.append(f"{rel}: a figure marked '{key}', which the served file does not hold")
            elif as_number(html.unescape(text)) != want_figures[key]:
                problems.append(f"{rel}: the figure '{key}' reads \"{text}\" and the served file "
                                f"says {want_figures[key]:g}")
        for key in required:
            if key not in seen:
                problems.append(f"{rel}: the figure '{key}' is not on the page, or is not marked")

    def acts(rel: str, raw: str) -> None:
        got = re.findall(r'<li\b[^>]*\bdata-act="([^"]+)"[^>]*\bdata-date="([^"]*)"', raw)
        if got != want_acts:
            problems.append(f"{rel}: the acts listed are not the acts in the served file, in "
                            f"order, each with its date ({len(got)} listed, {len(want_acts)} served)")

    for rel in homes:
        raw = (dist / "index.html").read_text(encoding="utf-8")
        figures(rel, raw, REQUIRED_FIGURES + (["headline.count", "headline.total"] if served else []))
        if served:
            problems += headline_problems(raw, h["count"], h["total"])
            problems += movement_problems(raw, h["count"], h["total"], served["history"])
        acts(rel, raw)
        got_cells = {}
        for entry, row in re.findall(r'(?is)<tr\b[^>]*\bdata-entry="([^"]+)"[^>]*>(.*?)</tr>', raw):
            for td in re.findall(r"<td\b[^>]*>", row):
                # an empty attribute may be written with no value, so each is read on its own
                attr = {k: v for k, v in re.findall(r'\bdata-(dev|kind|date)(?:="([^"]*)")?', td)}
                got_cells[(entry, html.unescape(attr.get("dev", "")))] = (attr.get("kind", ""),
                                                                         attr.get("date", ""))
        if got_cells != want_cells:
            wrong = sorted(set(got_cells.items()) ^ set(want_cells.items()))
            problems.append(f"{rel}: the table of developers does not show what the served file "
                            f"holds, place by place ({len(wrong)} differences, the first: {wrong[:1]})")
        blocks = [m.group(0) for m in re.finditer(DEVELOPERS_READING, raw)]
        if len(blocks) != 2:
            problems.append(f"{rel}: the developers' reading should be one list and one table, "
                            f"and {len(blocks)} such blocks were found")
        for block in blocks:
            text = visible_text(block, keep_cites=False)
            for name in covered:
                if not re.search(rf"\b{re.escape(name)}\b", text):
                    problems.append(f"{rel}: the developers' reading does not name {name}, a "
                                    f"developer the record covers")
    if acts_page.is_file():
        raw = acts_page.read_text(encoding="utf-8")
        figures(ACTS_PAGE, raw, ["acts.count"])
        acts(ACTS_PAGE, raw)
        linked = {html.unescape(h) for h in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', raw)}
        for a in rd["acts"]:
            if a["source"]["url"] not in linked:
                problems.append(f"{ACTS_PAGE}: the act '{a['id']}' is listed without a link to "
                                f"its source")
    feed = dist / ACTS_FEED
    if not feed.is_file():
        problems.append(f"/{ACTS_FEED}: the feed of acts is not built")
    else:
        feed_text = feed.read_text(encoding="utf-8")
        if len(re.findall(r"<entry>", feed_text)) != len(rd["acts"]):
            problems.append(f"/{ACTS_FEED}: does not hold one item for each act in the served file")
        if re.search("[—–]", feed_text):
            problems.append(f"/{ACTS_FEED}: long dash")
    return problems


def visible_text(page: str, keep_cites: bool) -> str:
    page = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", page)
    if not keep_cites:
        page = re.sub(r"(?is)<cite\b.*?</cite>", " ", page)
    # words in attributes a reader meets: descriptions, hover titles, labels
    attrs = re.findall(r'(?is)\b(?:content|title|aria-label|alt)="([^"]*)"', page)
    body = re.sub(r"(?s)<[^>]+>", " ", page)
    return html.unescape(" ".join([body] + attrs))


NUMBER_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
                "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
                "seventeen", "eighteen", "nineteen", "twenty"]


def fraction_problems(dist: Path, pages: list[Path], count: int, total: int,
                      history: list[dict]) -> list[str]:
    """Rule 8: no page gives a share of the things on the list that disagrees with the records."""
    number = r"(\d+|" + "|".join(NUMBER_WORDS) + ")"
    pattern = rf"(?<![\d,.-])\b{number} (?:out )?of (the |all |all the )?{number}\b(?![,.]\d)(?= (things)\b( counted\b)?)?"
    value = lambda text: int(text) if text.isdigit() else NUMBER_WORDS.index(text.lower())
    past = {(n, m) for _day, n, m in history_points(history)}
    found = []
    for page in pages:
        rel = "/" + str(page.relative_to(dist)).replace("index.html", "")
        raw = page.read_text(encoding="utf-8")
        if rel == HOME_PAGE:  # only the figure of each row; the reason beside it is still read
            raw = re.sub(MOVEMENTS, lambda m: re.sub(MOVEMENT_FIGURE, " ", m.group(0)), raw)
        if rel == CAPTURE_PAGE:  # a model's own words, checked by rule 15a
            raw = re.sub(ANSWER, " ", raw)
        is_entry = re.match(r"^/(list|the-horizon)/[a-z-]+/$", rel) is not None
        text = " ".join(visible_text(raw, keep_cites=False).split())
        for m in re.finditer(pattern, text, re.I):
            n, of = value(m.group(1)), value(m.group(3))
            if (n, of) == (count, total):
                continue
            if m.group(1).lower() == "one" and m.group(2):  # "one of the 15 things"
                continue
            if of == count and m.group(5):  # "5 of the 6 things counted"
                continue
            if m.group(4) or (not is_entry and (of == total or (n, of) in past)):
                snippet = text[max(0, m.start() - 40):m.end() + 40]
                found.append(f"{rel}: a share of the list that is not {count} of {total}: "
                             f"\"...{snippet}...\"")
    return found


NEWS_FEED = "news/feed.xml"
CONSTRUCTED_POST = 'class="constructed-post"'


def news_problems(dist: Path, pages: list[Path]) -> list[str]:
    """Rule 16: no made-up post is built, and the news feed holds one item for each post page."""
    problems: list[str] = []
    posts = 0
    for page in pages:
        rel = "/" + str(page.relative_to(dist)).replace("index.html", "")
        if CONSTRUCTED_POST in page.read_text(encoding="utf-8"):
            problems.append(f"{rel}: shows a constructed example post; made-up posts are never published")
        if re.match(r"^/news/[^/]+/$", rel):
            posts += 1
    feed = dist / NEWS_FEED
    if not feed.is_file():
        problems.append(f"/{NEWS_FEED}: the news feed is not built")
        return problems
    feed_text = feed.read_text(encoding="utf-8")
    if feed_text.count("<item>") != posts:
        problems.append(f"/{NEWS_FEED}: holds {feed_text.count('<item>')} item(s) for {posts} post page(s)")
    if re.search("[\u2014\u2013]", feed_text):
        problems.append(f"/{NEWS_FEED}: long dash")
    # Rule 4 for the feed (ruling of 2026-12-11, point 2): its titles and summaries name no AI
    # model or developer. The full text of each post (content:encoded) is the post page's own.
    for tag, inner in re.findall(r"(?is)<(title|description)>(.*?)</\1>", feed_text):
        words = html.unescape(re.sub(r"<!\[CDATA\[|\]\]>", "", inner))
        for m in re.finditer(MODEL_NAMES, words, re.I):
            problems.append(f"/{NEWS_FEED}: an AI model or developer named in a {tag} of the feed: "
                            f"\"{' '.join(words.split())[:90]}\"")
    return problems


def as_shown(text: str) -> str:
    """An answer as a page can hold it: half of a split symbol cannot be written, and becomes the usual mark."""
    return re.sub("[\ud800-\udfff]", "\ufffd", text)


def set_answers_aside(raw: str, answers: list) -> tuple[str, list[str]]:
    """Rule 15a. The page without its answers, if they are exactly the ones in the data file."""
    want = {}
    for a in answers:
        want[(a["key"], "")] = as_shown(a["text"])
        want.update({(a["key"], str(i)): as_shown(t["text"]) for i, t in enumerate(a["earlier"])})
    got: dict = {}
    for key, earlier, text in re.findall(ANSWER, raw):
        got[(key, earlier)] = got.get((key, earlier), "") + html.unescape(text)
    wrong = sorted("/".join(filter(None, k)) for k in set(want) | set(got) if want.get(k) != got.get(k))
    if wrong:
        return raw, [f"{CAPTURE_PAGE}: {len(wrong)} answer(s) are not on the page exactly as in the data "
                     f"file, the first: {wrong[0]}"]
    if raw.count("data-answer=") != len(re.findall(ANSWER, raw)):
        return raw, [f"{CAPTURE_PAGE}: something is marked as an answer in a form that cannot be checked"]
    return re.sub(ANSWER, " ", raw), []


def long(day: str) -> str:
    d = datetime.date.fromisoformat(day)
    end = "th" if 11 <= d.day <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(d.day % 10, "th")
    return f"{d:%B} {d.day}{end}, {d.year}"


def days_said(days: list) -> str:
    """Days in a sentence: commas, and one "and" before the last."""
    *first, last = map(long, days)
    return f"{', '.join(first)} and {last}" if first else last


def test_sentence(model: str, days: list) -> str:
    """Rule 15f. What the page says of one tested model."""
    label, exact, developer = NAMES_OF[model]
    return (f"{label}, made by {developer}, was sent one of this record's questions on {days_said(days)}, "
            f"as a test, under the exact name {exact}.")


def round_sentence(model: str, day: str) -> str:
    """Rule 15f. What the page says of one model whose round has begun."""
    label, exact, developer = NAMES_OF[model]
    return (f"{label}, made by {developer}: asking began on {long(day)}, under the exact name {exact}.")


def figure_problems(raw: str, file: Path) -> list[str]:
    """The figure at the top of Still Asking has the dots its data file gives, model by model, and no others."""
    from collections import Counter
    shown: Counter = Counter()
    for model, cell in re.findall(r'<td[^>]*data-replies="[^"/]*/([^"]+)"[^>]*>(.*?)</td>', raw, re.S):
        shown.update((model, label) for label in re.findall(r'<i class="(\w+)"', cell))
    want: Counter = Counter()
    if file.is_file():
        want.update((k.split("/")[0], r["label"]) for k, r in json.loads(file.read_bytes())["replies"].items())
    return [] if shown == want else ["the figure does not show the replies its data file holds"]


def when_asked(answers: list, model: str) -> str:
    """Rule 15e. The page's words for the days a model was asked, over every try."""
    days = sorted(t["asked_on"] for a in answers if a["model"] == model for t in [a, *a["earlier"]])
    return f"on {long(days[0])}" if days[0] == days[-1] else f"from {long(days[0])} to {long(days[-1])}"


def label_problems(rel: str, raw: str, held_back: frozenset) -> list[str]:
    """Rule 15c, on any built file, with the checked answers already set aside."""
    found = []
    for q in sorted(held_back):
        named = rf"\b{q}\b" if not q.isdigit() else rf"__m{q}__|/{q}/\d\b|\bmessage {q}\b"
        if re.search(named, raw, re.I):
            found.append(f"{rel}: names a message that is held back")
    if made_up_or_test(raw):
        found.append(f"{rel}: holds the mark of a constructed text or the label of a test")
    return found


def made_up_or_test(text: str) -> bool:
    return bool(sa.CONSTRUCTED_TEXT.search(text) or sa.TEST_TEXT.search(text))


def check(dist: Path, asked: Path | None = None) -> tuple[list[str], dict[str, set[str]]]:
    problems: list[str] = []
    # Rule 15: the answers, from the site's data or from a preview's folder.
    preview = os.environ.get("BTW_STILL_ASKING_PREVIEW")
    asked = asked or (Path(preview) if preview else sa.FOLDER)
    held_back = sa.ask.load_plan(sa.ask.Paths(ROOT).plan).held_back
    problems += [f"Still Asking: {p}" for p in sa.problems_of(asked, preview=bool(preview))]
    answers_file = asked / sa.ANSWERS
    round_ = json.loads(answers_file.read_bytes()) if answers_file.is_file() and not problems else None
    tests_file = asked / sa.TESTS
    gap = json.loads(tests_file.read_bytes()) if tests_file.is_file() and not answers_file.is_file() and not problems else {}
    began = gap.get("round_began", {})
    # The sentence the page must hold for each model it may name: those begun, or if none is, those tested.
    say = {m: round_sentence(m, day) for m, day in began.items()} or \
        {m: test_sentence(m, days) for m, days in gap.get("sent", {}).items()}
    allowed_names = ASKED_NAMES if round_ else [n for m in say for n in NAMES_OF[m]]
    if preview and sa.inside(dist, ROOT):
        problems.append("a preview of Still Asking is built inside the repository")
    outside: dict[str, set[str]] = {}
    pages = sorted(dist.rglob("*.html"))
    if os.environ.get("BTW_DRAFTS") == "1":  # a second layout of the home page, drawn only for a preview
        pages = [p for p in pages if "home-drafts" not in p.relative_to(dist).parts]
    if not pages:
        return [f"no built pages in {dist}"], outside
    # The readings of the served file, for rules 7 and 12. None when it holds none.
    served_file = dist / "data" / "headline.json"
    readings = json.loads(served_file.read_text(encoding="utf-8")).get("readings") \
        if served_file.is_file() else None
    covered = "|".join(re.escape(n) for n in readings["developers"]["covered"]) if readings else ""
    for page in pages:
        rel = "/" + str(page.relative_to(dist)).replace("index.html", "")
        raw = page.read_bytes().decode("utf-8")  # as bytes, so that an answer's line ends are kept
        if rel == CAPTURE_PAGE:
            if (PREVIEW_BANNER in raw) != bool(preview):
                problems.append(f"{rel}: " + ("a preview without its banner" if preview else "is a preview"))
            if round_:
                said = " ".join(visible_text(raw, True).split())
                problems += [f"{rel}: does not give the days of every try of {m['name']}" for m in round_["models"]
                             if f"asked {when_asked(round_['answers'], m['name'])} under the exact name {m['name']}" not in said]
                problems += [f"{rel}: {p}" for p in figure_problems(raw, asked / sa.REPLIES)]
                raw, wrong = set_answers_aside(raw, round_["answers"])
                problems += wrong
            elif say and "data-answer=" not in raw:
                said = re.sub(r" ([,.:])", r"\1", " ".join(visible_text(raw, True).split()))
                problems += [f"{rel}: does not say when {m} was {'first asked' if began else 'sent the test'}"
                             for m, sentence in say.items() if sentence not in said]
            elif "data-answer=" in raw or "data-asked-name" in raw:
                problems.append(f"{rel}: shows answers, and there are none that may be shown")
            if not preview and re.search(r"(?i)\bconstructed\b", visible_text(raw, keep_cites=True)):
                problems.append(f"{rel}: holds the word that marks a made-up answer")
        problems += label_problems(rel, raw, held_back)
        if (answers_file.is_file() or tests_file.is_file()) and re.search(STILL_SAYS_NOT_ASKED, " ".join(visible_text(raw, True).split()), re.I):
            problems.append(f"{rel}: says that no model has been asked, and one has")
        if (answers_file.is_file() or began) and re.search(STILL_SAYS_NO_ROUND, " ".join(visible_text(raw, True).split()), re.I):
            problems.append(f"{rel}: says that the first round has not been asked, and it has begun")
        is_entry = re.match(r"^/(list|the-horizon)/[a-z-]+/$", rel) is not None
        # A post's own page names what it is about, as an entry's page does (ruling of 2026-12-11,
        # point 2). The News page itself, /news/, is not a post page and stays under rule 4.
        is_post = re.match(r"^/news/[^/]+/$", rel) is not None
        is_draft = rel.startswith(DRAFT_PREFIX)
        text = visible_text(raw, keep_cites=False)
        everything = visible_text(raw, keep_cites=True)

        def flag(pattern: str, label: str, where: str = text) -> None:
            for m in re.finditer(pattern, where, re.I):
                start = max(0, m.start() - 40)
                snippet = " ".join(where[start:m.end() + 40].split())
                problems.append(f"{rel}: {label}: \"...{snippet}...\"")

        for pattern, word in WORKING_WORDS:
            flag(pattern, f"working word '{word}'")
        flag("[—–]", "long dash", everything)
        flag(SITE_AS_AGENT, "the site written as its own agent", everything)
        if not (is_entry or is_post):
            names_text = text
            if rel == ABOUT_PAGE:
                without = re.sub(NAMED_DEVELOPER_PARAGRAPH,
                                 lambda m: re.sub(NAMED_DEVELOPER, " ", m.group(0)), raw, count=1)
                names_text = visible_text(without, keep_cites=False)
            elif rel == CAPTURE_PAGE:
                without = re.sub(CAPTURE_PARAGRAPH,
                                 lambda m: re.sub(CAPTURE_NAMES, " ", m.group(0)), raw, count=1)
                if allowed_names:  # rules 15b and 15f
                    without = re.sub(asked_name(allowed_names), " ", without)
                names_text = visible_text(without, keep_cites=False)
            elif rel == HOME_PAGE and covered:  # rule 12: the developers' reading only
                without = re.sub(DEVELOPERS_READING,
                                 lambda m: re.sub(rf"\b({covered})\b", " ", m.group(0)), raw)
                names_text = visible_text(without, keep_cites=False)
            elif rel == ACTS_PAGE and covered:  # rule 12: the actor of an act only
                without = re.sub(ACTOR, lambda m: " " if re.fullmatch(covered, m.group(1))
                                 else m.group(0), raw)
                names_text = visible_text(without, keep_cites=False)
            flag(MODEL_NAMES, "an AI model or developer named off an entry's page", names_text)
        for pattern, label in BUILT_WITH_AI:
            flag(pattern, f"says how the site was built ('{label}')")
        problems += conditional_problems(rel, text)  # rule 17
        outside_places = raw
        if rel == ABOUT_PAGE:  # the block on About only, and once
            outside_places = re.sub(FIRST_PERSON_PLACE, " ", outside_places, count=1)
        unquoted = re.sub(QUOTED, " ", visible_text(outside_places, keep_cites=False))
        for m in re.finditer(FIRST_PERSON, unquoted):
            start = max(0, m.start() - 40)
            snippet = " ".join(unquoted[start:m.end() + 40].split())
            problems.append(f"{rel}: the first person outside the About page's block marked "
                            f"id=\"who\": \"...{snippet}...\"")
        asks_out = re.search(r'<meta name="robots" content="noindex', raw) is not None
        if asks_out != (rel == NOT_FOUND_PAGE):
            problems.append(f"{rel}: " + ("asks search engines to leave it out" if asks_out else
                                          "the page for a missing address does not ask search "
                                          "engines to leave it out"))
        if is_draft:  # rule 11
            problems.append(f"{rel}: a draft is built; no page under {DRAFT_PREFIX} is published")
        elif DRAFT_PREFIX in raw:
            problems.append(f"{rel}: mentions the address {DRAFT_PREFIX}, where nothing is published")
        if "data-draft" in raw and os.environ.get("BTW_DRAFTS") != "1":  # rule 14
            problems.append(f"{rel}: shows an imagined future that still has something to check")
        flag(r"\bfrom memory\b", "the phrase 'from memory'", everything)  # rule 13
        own = SITE_ADDRESS + rel
        if rel != NOT_FOUND_PAGE and f'<link rel="canonical" href="{own}"' not in raw:
            problems.append(f"{rel}: does not give its own address ({own})")
        for href in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', raw):
            href = html.unescape(href)
            if href.startswith(("http://", "https://")):
                outside.setdefault(href, set()).add(rel)
            elif href.startswith("/"):
                target = href.split("#")[0]
                f = dist / target.lstrip("/")
                if not (f.is_file() or (f / "index.html").is_file()):
                    problems.append(f"{rel}: links to {href}, which is not a page")
            elif not href.startswith(("#", "mailto:")):
                problems.append(f"{rel}: a link that is neither a full address nor from the root: {href}")

    for file in sorted(f for f in dist.rglob("*") if f.suffix in (".json", ".xml", ".txt", ".js", ".css", ".svg")):
        problems += label_problems("/" + str(file.relative_to(dist)), file.read_text(encoding="utf-8"), held_back)

    # rule 5: the robots file and the sitemap
    robots = dist / "robots.txt"
    robots_text = robots.read_text(encoding="utf-8") if robots.is_file() else ""
    if re.search(r"(?m)^Disallow: */ *$", robots_text) or "Allow: /" not in robots_text:
        problems.append("/robots.txt: turns search engines away, or is missing")
    if f"Sitemap: {SITE_ADDRESS}/sitemap.xml" not in robots_text:
        problems.append("/robots.txt: does not name the sitemap")
    sitemap = dist / "sitemap.xml"
    listed = set(re.findall(r"<loc>([^<]+)</loc>", sitemap.read_text(encoding="utf-8"))) \
        if sitemap.is_file() else set()
    built = {SITE_ADDRESS + "/" + str(p.relative_to(dist)).replace("index.html", "")
             for p in pages if "/" + str(p.relative_to(dist)) != NOT_FOUND_PAGE}
    if listed != built:
        problems.append("/sitemap.xml: does not list exactly the built pages: "
                        + ", ".join(sorted(listed ^ built) or ["it is missing"]))

    # the served file: what it must not say, and the count, which is still served (rule 7c)
    served = dist / "data" / "headline.json"
    home = dist / "index.html"
    counted = None  # the served file, once its count and total hold together
    if not served.is_file():
        problems.append("/data/headline.json is not served")
    elif home.is_file():
        served_text = served.read_text(encoding="utf-8")
        for pattern, label in BUILT_WITH_AI:
            for m in re.finditer(pattern, served_text, re.I):
                snippet = " ".join(served_text[max(0, m.start() - 40):m.end() + 40].split())
                problems.append(f"/data/headline.json: says how the site was built ('{label}'): "
                                f"\"...{snippet}...\"")
        file = json.loads(served_text)
        h = file["headline"]
        if h.get("count") != len(h.get("offered_ids", [])) or not str(h.get("words", "")).startswith(f"{h.get('count')} of {h.get('total')} "):
            problems.append("/data/headline.json: the count, the entries counted and the "
                            "sentence do not agree")
        if h.get("total") != file["records"]["on_the_list"]:
            problems.append("/data/headline.json: the total is missing, or is not the number of "
                            "things on the list")
        else:
            problems += fraction_problems(dist, pages, h["count"], h["total"], file["history"])
            counted = file
    problems += rebuilt_problems(dist, readings, counted)
    problems += news_problems(dist, pages)
    return problems, outside


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dist", type=Path, default=DEFAULT_DIST)
    ap.add_argument("--links", action="store_true")
    args = ap.parse_args(argv)
    problems, outside = check(args.dist)
    if args.links:
        for url in sorted(outside):
            print(f"{url}\n    on {', '.join(sorted(outside[url]))}")
    if problems:
        print(f"Refused: {len(problems)} problem(s) in the built site.", file=sys.stderr)
        for p in problems:
            print("  " + p, file=sys.stderr)
        return 1
    print(f"The built site passes: {len(list(args.dist.rglob('*.html')))} pages, "
          f"{len(outside)} outside addresses linked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
