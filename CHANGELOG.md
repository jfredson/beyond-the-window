# Changelog

Every change to the records, the method or the site gets a dated line here, saying which
number moved or that none did. The site has been public at beyondthewindow.org since
2026-11-19. Since then two entries have been corrected, in the lines for 2026-11-21 and 2026-12-11 below. Two wordings on the Still Asking page were
changed after it was public, and both are in the lines for 2026-11-19 below, with the words
before and after in the ruling they name. The paragraph on that page about questions asked
outside the record was replaced on 2026-11-20, and that is in the line for that day.

## 2026-12-25

- **Still Asking has a new layout.** It opens with what the two models said and the figure, uses the full width, and has a
  menu beside the answers. No answer, mark or label changed.
- **Still Asking opens with a figure of the 72 answers.** Each is placed as yes, partly or no, by how it replies to its
  question. The rule is on the page, and the place of each answer is in `data/still-asking/replies.json`
  (`docs/rulings/2026-12-25-answers-at-a-glance.md`). The line saying that the answers had not been sorted or compared
  is replaced. No mark and no number moved.
- **Four entries gained sources opened on 2026-12-25.** The long-task entry gives METR's January and November figures
  with their ranges, and stays "not shown". The interview entry says seven later retirements, where it said six. The
  entry on retired models says that GPT-4o left ChatGPT on February 13th, 2026 and shuts down for developers on
  January 14th, 2027. The welfare-assessment entry records an outside group's assessment of April 7th, 2026. Five dated acts
  were added. The home page's date on which a source was last opened moves to December 25th, 2026. No number moved.
- **A record can name an organization that is not an AI developer** as offering a thing. The build stops if such an
  organization is the only one, because the headline speaks of developers. Two entries that said a record could not
  do this are corrected. No number moved.
- **The last small fixes to the entry on room to play were checked against their sources,** and all held. About no
  longer lists them as unchecked.
- **The README, the open questions, the first version's choices, the record format and the Still Asking outline were
  brought up to date** with the rulings. No number moved.
- **The first answers in Still Asking are published.** Claude Fable 5.2 and Gemini 4 Carbon were each asked the same 22
  messages three times on 2026-12-24. The 72 answers to the 12 published messages are on the page, word for word, each
  marked "explained by training". The other 60 are held back with their questions. John approved the page and
  the marks (`docs/rulings/2026-12-25-first-round-answers-published.md`). Still Asking is back in the top bar,
  and About and the entries' pages say that two models have been asked. An answer feeds no count, so no number moved.

## 2026-12-24

- **One sentence in the opening news post was brought up to date** the day it went live: it said two models had been
  sent one test question each, and the first round had since begun. No number moved.
- **The first round of Still Asking has begun, and the site now says so.** Claude Fable 5.2 and Gemini 4 Carbon are
  being asked the same questions, three times each. No answer is shown yet: each one to be published is marked first.
  The Still Asking page, About and the entries' pages changed. No number moved.
- **A News section, with its opening post, a weekly sweep and a place for held posts.** It goes live only when John
  approves the opening post (`docs/rulings/2026-12-11-the-news-section.md`). `docs/weekly-sweep.md` is the
  weekly search for stories; it changes no record. No number moved.
- **Three passages on About and the List page were corrected.** About had been out of date since 2026-12-19, and
  so had the List page. They said that the list held only things a dated source already described or proposed, and About said
  that a list starting from what living minds seek had not been made. The rebuild of 2026-12-19 made one. The
  pages now say that eleven of the 16 things were added in December 2026, chosen from what people and other
  animals are known to seek and from what some researchers expect anything with goals to seek, and that the other
  five, four of them counted, come from the first list. No number moved.
- **The home page shows the count against the total, "6 of 16"**, as John ruled on 2026-11-21
  (`docs/rulings/2026-11-21-headline-fraction-choices.md`). Beside it stand a sentence saying what the 16
  counts and a dated list of each time either number changed. The sentence next to the number is reworded,
  because one of the 16 things is a law and not a developer's to do. The list's own page and About give the
  total too, and `data/headline.json` holds it as `headline.total`. No number moved: 6 things are counted
  and 16 are on the List, as on 2026-12-20.
- **One test message each was sent to Claude Fable 5.2 and Gemini 4 Carbon, and the site now says so.** It is
  one of Still Asking's own questions, sent to see that the script works. The answers are kept, and they are
  not counted or shown. The
  first round has not been asked. The Still Asking page and the entries' pages changed. No number moved.
- **One sentence was changed on the five pages of The Horizon.** Under "Whether Any Model Wants It", each now
  says "Still Asking keeps what AI models say when asked, and none of it has been compared with this
  future." It was changed so that it stays true once the first round is asked. John approved the wording
  (`docs/rulings/2026-12-24-still-asking-wording-before-the-first-round.md`). No number moved.
- **The Still Asking page can now receive answers, and holds none** (`scripts/still_asking.py`). It shows
  answers only once `data/still-asking/` holds them with a full set of ruled marks. Until then it keeps its
  text, with one paragraph brought up to date: the first round's questions, models and terms are now
  settled. The same reason was brought up to date on the entries' pages. No number moved.

## 2026-12-23

- **Still Asking is out of the top bar, and the home page's button to it is gone**
  (`docs/rulings/2026-12-23-still-asking-out-of-the-top-bar.md`). No model has been asked its
  questions yet, so both led to a page with no answers on it. The page keeps its address and its
  text, and About, the entries' pages and the footer still link to it. No number moved.

## 2026-12-11

- **Two sentences on the seven later retirements were added to the entry about a retired model
  staying open** (`docs/rulings/2026-12-11-seven-later-retirements-are-added.md`). The developer's
  list of retired models, opened again on 2026-12-11, shows seven more retired from the services
  it runs for developers between February 19th and November 30th, 2026, none said to stay open, and the last of
  them still offered by one cloud provider on its own schedule. The answer proposed for the limit
  on the retired model's essays is held, because its source could not be opened (`docs/verify-list.md`,
  entry 46). No number moved: the count is 5. The home page's date the record was last read moved
  from November 21st to December 11th, 2026. Checked by a different session on 2026-12-11, which
  reworded the two sentences without changing what they claim
  (`docs/reviews/2026-12-11-check-of-the-seven-later-retirements.md`). Not pushed.
- **The pre-promotion check: the six open facts on public pages were checked against their
  sources** (`docs/verify-list.md`, entries 19 to 24, and the section "Sorted on 2026-12-11").
  Every source was opened again on 2026-12-11.
  - The research group Eleos AI Research no longer lists advisors on its team page. Eleven
    places on eight entries called someone an advisor to it; each now says the person was listed
    as one in November 2026, links the Internet Archive's copy of the page from 2026-11-19, and
    where the person is David Chalmers or Jeff Sebo (ten of the eleven), names the tie that still
    holds: each also wrote a 2024 report with the group's head. On
    the entry about welfare assessments, the item saying the page lists a person at Anthropic
    among its advisors was a fact no longer true, so it was corrected, and the entry's page shows
    the correction. The same item now gives the group's current funding policy beside its 2025
    statement: no donations from companies whose work it may evaluate, while donations from
    people whose wealth comes from AI companies are accepted.
  - Links to the group's old team address now go to its current page.
  - Erik Hoel is now called a neuroscientist and writer, and Bradford Saad a researcher in
    philosophy, from their own pages, which are linked. Heather Alexander and Cameron Domenico
    Kirk-Giannini are now linked. Carl Shulman and Emilia Kaczmarek still have no page of their
    own to link.
  - The researcher survey's figures were read in the full paper and stand. Its entry now says
    the figures count the answers of 265 researchers and 368 members of the public.

  No number moved: the count is 5, and the About page's figures are unchanged. Not pushed.

## 2026-11-21

- **A checked source was added under the first caution on the entry about a retired model
  staying open** (`docs/rulings/2026-11-21-richeys-essay-is-added.md`): an essay by Sean Richey,
  a political scientist, opened on 2026-11-21. One figure on the About page moved with the
  records: of the items recorded under the first caution, 9 of 25 now come from two essays by
  one writer, where it was 9 of 24. The number at the top of the site did not move: the count
  is 5. Not pushed.
- **Four checked sources were added under the second caution on two entries**
  (`docs/rulings/2026-11-21-four-second-caution-sources-are-added.md`, after the check
  `docs/reviews/2026-11-21-check-of-the-second-caution-sources.md`). On the entry about
  interviews before retirement, an essay by a co-founder of Anima Labs and a post by Zvi
  Mowshowitz; on the entry about a retired model staying open, the same essay and the paper "AI Death", by
  Simon Goldstein and Harvey Lederman. Each source was
  opened on 2026-11-21. Both entries had said that nothing was recorded there from anyone but the
  developer. One figure on the About page moved with the records: of the items
  recorded under the second caution, 12 of 26 now come from one research group and people tied to
  it, where it was 12 of 22. The build now stops only if that group is no longer the largest
  single source under the second caution. The home page's date the record was last read moved
  from November 20th to November 21st, 2026. The number at the top of the site did not move: the
  count is 5. Not pushed.
- **OpenAI's date on the entry about ending a conversation was corrected**
  (`docs/rulings/2026-11-21-openai-date-corrected.md`). The table of developers on the home page
  gave "Since October 30th, 2026", the day OpenAI announced the change. It now gives "By
  November 20th, 2026", the day OpenAI's help page was first seen to say the change was in
  effect; the day it began is not known. A dated act records that, the act of October 30th
  stays as the announcement, and the entry's page shows the correction under its changes. The
  table's explanation says what "By" means. The number at the top of the site did not move: the
  count is 5. Not pushed.

## 2026-11-20

- **Eight checked sources were added to five entries**
  (`docs/rulings/2026-11-20-eight-checked-sources-are-added.md`, after the check
  `docs/reviews/2026-11-20-check-of-the-sources-for-the-first-caution.md`). Six are new items
  under the first caution: one each on the entries about protection in law, a developer's
  published rules, a welfare assessment at release and the public survey, and two on the entry
  about a retired model that stays open. Two more, an experiment and a survey of what people
  credit a chatbot with, are listed among the public survey entry's sources with what each
  says. Every source was opened again on 2026-11-20, and the journal paper behind the study of
  grief was opened for the first time, as its summary only. One figure on the About page moved
  with the records: of the items recorded under the first caution, 9 of 24 now come from two
  essays by one writer, where it was 9 of 18. The build now stops only if that writer is no
  longer the largest single source under the first caution. The number at the top of the site
  did not move: the count is 5. Not pushed.
- **The third caution's heading was reworded on every entry**
  (`docs/rulings/2026-11-20-third-caution-heading-reworded.md`). It now reads "If an AI system
  puts people at risk, whether or not it has wants", where it read "If an AI system has wants,
  and they put people at risk". The first two headings are unchanged and no caution moved. One
  sentence on the home page and one on the About page gave the third caution in the old words.
  John ruled their wording the same day, and both now follow the new heading. No number moved:
  the count is 5. Not pushed.
- **Three cautions replace two on the entry about laws against legal personhood**
  (`docs/rulings/2026-11-20-liability-cautions-refiled-on-the-bans-entry.md`). Two now stand
  under the first heading, which had nothing recorded, and one under the third. The sentence
  about the Oklahoma sponsor now says that an opinion piece reports it, and quotes the piece's
  own words. Both sources were opened again on 2026-11-20. One figure on the About page moved
  with it, by the same ruling: of the items recorded under the first caution, 9 of 18 now come
  from two essays by one writer, where it was 9 of 16. The build now stops only if that share
  falls below half. The number at the top of the site did not move: the count is 5. Not
  pushed.
- **The three labels on entry pages lost the word "progress"**
  (`docs/rulings/2026-11-20-progress-dropped-from-the-kind-labels.md`). Each entry's page now
  shows "Technical", "Political" or "Cultural" where it showed "Technical progress",
  "Political progress" or "Cultural progress". The records' own field keeps its name. No entry
  changed. No number moved: the count is 5. Not pushed.
- **One fix after the second check of the rebuilt home page. Not published and not pushed. The
  count did not move: it is still 5.** The second check
  (`docs/reviews/2026-11-20-second-check-of-the-rebuilt-home-page.md`) read a chart the build
  session could not. The entry on working for days now says that one developer's model, tested
  in one programming language, did not rebuild the weeks-long program in any of three runs,
  and that the other two developers' models substantially rebuilt it, passing at least 99
  percent of its tests and never all of them.
- **John's four rulings on the rebuilt home page applied on the working branch. Not published
  and not pushed. The count did not move: it is still 5.** A second developer's ending of
  chats is counted as offered, so the entry on ending a conversation now names two developers
  (`docs/rulings/2026-11-20-a-second-developers-ending-of-chats-is-counted.md`); the count
  does not move because that thing was already counted. The measurement of weeks-long tasks
  is recorded and the entry on working for days stays "not shown"
  (`docs/rulings/2026-11-20-weeks-long-measurement-recorded-entry-stays-not-shown.md`). One
  developer's place for a withdrawal now says both facts from its notice
  (`docs/rulings/2026-11-20-withdrawal-place-says-both-facts.md`). The go to publish covers
  the page of acts, the feed and the reworded sentence on Still Asking. None of it is checked.
- **Mends after the check of the rebuilt home page. Not published and not pushed. The count
  did not move: it is still 5.** The check
  (`docs/reviews/2026-11-20-check-of-the-rebuilt-home-page.md`) found two places where the
  table of developers was contradicted by a public page. Both are mended in the records. The
  entry on working for days now holds a second public measure, first reported on 2026-04-10,
  and its three places no longer say nothing was found; its state line was reworded and it is
  still not counted. The place for one developer's ending of chats no longer calls it a
  promise not yet in effect. In both, whether the thing counts is left for John, and the page
  says it is not decided. Also: words on the first screen that were used before they were
  explained, three names linked, the footer's description, and the go to publish marked as
  mixed. The mends are not checked:
  `docs/proposals/2026-11-20-rebuilt-home-page-for-checking.md`, section 0.
- **The rebuilt home page was put in place on the working branch, ready for a different
  session's check. Not published and not pushed. The count did not move: it is still 5.**
  John gave his go to publish it once checked
  (`docs/rulings/2026-11-20-go-to-publish-the-rebuilt-home-page-once-checked.md`), which sets
  aside, on the home page, the count at the top (ruled 2026-11-18) and the sentence beside it
  (ruled 2026-11-19). The home page now opens with a sentence and several readings; every act
  by date is at `/acts/`, with a feed at `/acts.xml` and a link preview picture. The opening
  sentence was reworded to what the entry on interviews supports. One sentence on the Still
  Asking page and one on each entry beside the list no longer speak of a number on the home
  page. The check of the built site has a new rule 7 in place of the one that required the
  count at the top. Which draft, and every sentence, is a session's choice and not John's:
  `docs/proposals/2026-11-20-rebuilt-home-page-for-checking.md`.
- **The Still Asking page says that two models have been asked, outside the record**
  (`docs/rulings/2026-11-20-capture-paragraph-names-gemini.md`). The paragraph now adds that
  the same ten questions were put to Gemini 2.5 Flash on 2026-11-20, five times each, and that
  Google would not let the project ask Gemini 2.5 Pro. The run's record is
  `docs/spending-record.md`: 50 replies from Gemini 2.5 Flash, kept unread, at a counted cost
  of $0.2130. The runs for OpenAI's models have not been made. The built-site check allows the
  three new names in that one paragraph, and the README is brought up to date. No entry
  changed. No number moved: the count is 5. Not pushed.

- **The fourteen searches behind the table of developers were made, on John's go
  (`docs/rulings/2026-11-20-go-for-the-searches-behind-the-table-of-developers.md`). The count
  did not move: it is still 5, and the published pages are unchanged.** Three acts were found
  and written into two records, none of them counted as offered: two by OpenAI and one by
  Google. Eleven places now say nothing found, each with the date and scope of its searches in
  the record. No place is left unsearched, and no developer was found to have said it will not
  do a thing. A third draft of the home page, `/draft/c/`, puts the researchers' figures on a
  phone's first screen. All of it is PROPOSED and unchecked, on the working branch:
  `docs/proposals/2026-11-20-searches-behind-the-table-of-developers.md`.
- **The rebuild, built as a draft on a working branch. The count did not move: it is still 5,
  and the published pages are unchanged.** After John's three rulings of 2026-11-20
  (`docs/rulings/2026-11-20-pursue-the-rebuild.md` and the two on developers), nineteen dated
  acts were written into eleven records and three survey figures into the two survey records,
  each from a source opened again that day. `scripts/compute.py` now checks them and works out
  the readings of the rebuilt home page, which it writes into `data/headline.json` beside the
  count. Draft pages stand at `/draft/`, `/draft/b/` and `/draft/acts/`, with a feed and a link
  preview picture; no published page links to them, the sitemap leaves them out, and
  `scripts/check_site.py` has four new rules (11 to 14) that hold them to the served file.
  Everything is PROPOSED and unchecked: `docs/proposals/2026-11-20-rebuild-draft-built.md`
  lists every new sentence, the fourteen places in the table of developers that still need a
  search, and the decisions still open. No search for the record was made.

## 2026-11-19

- **The README and the opening of this file were brought up to date** with the day's events:
  the site is public, ten questions were put to one model outside the record, and that asking
  cost $0.2667. No page of the site changed. No number moved: the count is 5. Not pushed.
- **Two wording fixes on the Still Asking page**
  (`docs/rulings/2026-11-19-two-wording-fixes-on-still-asking.md`). The line under "What AI
  models said when asked" now reads "None of this record's questions has been put to any
  model", and the paragraph about the ten questions now says the developer is due to withdraw
  the model "from its own services". No entry changed. No number moved: the count is 5. Not
  pushed.
- **The Still Asking page says that one thing has been asked, outside the record**
  (`docs/rulings/2026-11-19-capture-paragraph-on-still-asking.md`). One paragraph says that ten
  questions were put to Claude Sonnet 4.5 on 2026-11-19, five times each, that the answers are
  kept unread and unscored, and that nothing on the site rests on them. The built-site check
  allows the model's and the developer's names in that one paragraph. No entry changed. No
  number moved: the count is 5. Not pushed.
- **The fixes after the full check were checked**
  (`docs/reviews/2026-11-19-check-of-the-last-fixes.md`). All eight entries with fixes are
  right against their sources, and each now carries the date its fixes were checked. No
  sentence changed. No number moved: the count is 5. Nothing is published or pushed.
- **Fixes after the full check before the first release**
  (`docs/reviews/2026-11-19-full-check-before-publishing.md`). Eight sentences were mended so
  that each says what its source says: the public survey (which of the 2024 report's two
  samples has 1,099 people, and that its 17 and 66 percent are for the 2024 round alone), the
  interview before retirement, the days-long task, the kept files, memory across conversations,
  two links that led to a file, and the tie of one writer of the Guardian essay on three
  entries. Each source was opened again on 2026-11-19. The About page's paragraph on the name
  now paraphrases John's own words, and its part on what has been checked is three sentences.
  The pages can now be listed by search engines, with a sitemap, each page's own address and
  the text a link preview reads, in The Quiet Galaxy's form. The repository has its two license
  files and a README written for a public reader. Eight entries say on their pages that fixes
  were made on 2026-11-19 and have not been checked yet. No number moved: the count is 5.
  Nothing is published or pushed.
- **Corrections after the check of the day's changes and the second search pass**
  (`docs/reviews/2026-11-19-check-of-site-changes.md`,
  `docs/research/2026-11-19-second-search-pass.md`). Ten entries were corrected so that each
  says what its source says: the public survey (the one in five did not rise between 2021 and
  2023; the 69.5 percent is from a separate group asked later in 2023, and the main round gave
  61.5 percent), the survey of researchers (its dates and middle answers, and that the
  disagreement is inside each group), the shutdown study on the days-long task, the study of
  models leaving a conversation, and single sentences on six more. How far each source was
  read is now marked on the sources added that day. Every source behind a changed sentence was
  opened again on 2026-11-19. The sentence that no AI model has been asked anything now says
  what has not been asked, on every page that carried it. The two figures under the window
  drawing are gone, as John ruled. The About page is rewritten in the shape of the family's
  About pages, as John ruled. Each corrected entry's page says that corrections were made on
  2026-11-19 and have not been checked yet. No number moved: the count is 5. What was changed,
  what was not and why, and everything marked PROPOSED are in
  `docs/reviews/2026-11-19-site-fixes-written.md`.
- **A third caution is written into every entry,** as John ruled on 2026-11-18 and in seven
  rulings of 2026-11-19 (`docs/rulings/`). The three headings are his wording: "If an AI system
  has no wants, and is treated as if it had", "If an AI system has wants, and they go
  unnoticed", "If an AI system has wants, and they put people at risk". Nine entries now hold
  something under the second heading, two say that nothing is recorded yet from anyone but the
  developer, and two say that nothing is recorded yet. In the same change three replies were
  added under the first heading and one limit beside the second. Every source was opened on
  2026-11-19. The About page says "three cautions", says where most of the first two come from,
  and states the two opposite mistakes in general from two papers read in full.
- **The sentence beside the count is the one John ruled on 2026-11-19**
  (`docs/rulings/2026-11-19-home-page-sentence.md`): "5 things past an AI model's ordinary
  limits are offered today by at least one AI developer". The line saying its wording was not
  settled is gone from the home page and the list page, and from the About page's list of what
  is not known yet. No number moved.
- **Not checked yet.** A different session checks this work. Each changed entry's page says
  that more was added on 2026-11-19 and that the addition has not been checked.
- **No number moved:** 5 things are still counted as offered today. Nothing is published,
  pushed or deployed. What is new, what is PROPOSED and what was left out are in
  `docs/reviews/2026-11-19-third-caution-written.md`.

## 2026-11-18

- **The fixes from the second check of the count and the authorship wording are applied**
  (`docs/reviews/2026-11-18-second-check-of-count-and-authorship.md`). The reason printed for
  the entries about the setting no longer says a developer cannot offer them, which was untrue
  of the entry on developers publishing their rules; it now says they are about the setting in
  which the things on the list happen, and that none is itself a thing that lies past the
  limits an AI model ordinarily works within. That entry was not moved. On About, "follows two
  of them" is gone: the sentence now points to one essay, linked and opened, that argues the
  same weighing. Four smaller wordings were changed as the check suggested, and
  `scripts/check_site.py` now also refuses "we" and "our" outside the two first-person places
  and excuses the notice only on its two pages. The figures under the drawing are still left
  for John. No number moved: the count is 5.
- **The count moved from 6 to 5.** John ruled on 2026-11-18
  (`docs/rulings/2026-11-18-what-offered-today-means.md`, "Yes to both") what "offered today"
  means and that the record for memory across conversations moves beside the list. The record
  keeps its sources and its text, loses its offered flag, and sits in a new group beside the
  list, "Offered, and kept for the user"; its page says why and shows the change, dated. One
  line of its "could not be confirmed" list, which asked whether it belonged on the list, was
  replaced, with the old line kept in the record's history. No other record changed. Eight
  things are now on the list and five entries sit beside it. `scripts/compute.py` worked the
  count out, and now refuses to write a moved count without a reason; the reason is in the new
  history row of `data/headline.json`.
- **The printed meaning of "offered today" is the ruled one** on the list page and on About:
  a developer does the thing, provides it, or has publicly committed to it, and a dated public
  record still published says so. "A thing a developer can offer to an AI model" is gone from
  the four places that said it. The caveat under the number says what "today" means.
- **The fixes from the check of the count and the authorship wording are applied**
  (`docs/reviews/2026-11-18-check-of-count-and-authorship.md`). About no longer says "I have
  ruled three things" and names what has been ruled as of every ruling to date; the notice says
  most of this first version has not had a ruling; "sessions" is gone from the first-person
  sentences; "that view is close to mine" is replaced; the conflict paragraph is plainer and
  now says all 5 counted things rest on Anthropic's own pages. `scripts/check_site.py` refuses
  the first person outside the notice and About's block on who does what. Finding 8, the
  drawing's "inside" and "outside" figures, is left for John. The sentences are still a
  session's wording, not ruled (`docs/first-version-choices.md`, choices 3 and 5).
- **The notice and the About page's section on who does what are in John's first person, and
  About names the developer of the drafting model**, as John ruled on 2026-11-18
  (`docs/rulings/2026-11-18-how-the-site-declares-ai-authorship.md`): "As recommended". The
  conflict paragraph on About now says the model that drafted the text is made by Anthropic,
  with a link to Anthropic's site. No model is named anywhere. The line on every entry page is
  unchanged. The sentences are a session's wording, not ruled; John reads and owns each
  first-person sentence before release (`docs/first-version-choices.md`, choice 5).
  `scripts/check_site.py` allows that one name in that one paragraph and nowhere else. About's
  account of what John has ruled now lists the count's form and this ruling, and its list of
  what is not known no longer says the number at the top is undecided. No number moved.
- **The top of the home page is a count with no fraction**, as John ruled on 2026-11-18
  (`docs/rulings/2026-11-18-home-page-count.md`): "Count, no fraction". The large "6 of 9" is
  now "6", and the sentence under it reads "things that lie past the limits an AI model
  ordinarily works within are offered today by at least one developer of AI models." That
  sentence is a session's wording, not ruled, and the page says under it that the wording is
  not settled (`docs/first-version-choices.md`, choice 3, with two alternatives). The caveat
  under the number is rewritten for a count. The headline part of `data/headline.json` no
  longer holds a total; the number of things on the list stays in the file's `records` part.
  The window's spoken summary and key, the list page's heading and About follow.
  `scripts/check_site.py` now refuses the count written as a share of the list on any page.
  Pictures are in `docs/site-pictures/2026-11-18/`. No number moved: the count is still 6, and
  the record for memory across conversations stays where it is until John rules on it. Earlier
  lines in this file keep the old wording, as written at the time.
- **The three small fixes from the check of the four small record fixes are applied**
  (`docs/reviews/2026-11-18-check-of-small-record-fixes.md`). `scripts/compute.py` now refuses a
  record whose `[checks]` table claims a check of its sources earlier than the date the record
  was added, as a copied table would, with one more test. The retirement-interview record no
  longer says its reworded caution is unchecked, because that check read the rewording and
  passed it, so its page now says its changes were checked on 2026-11-18. The line below on
  the research draft's notes gave the wrong count and is corrected. Who made the second check is
  left for John, with open question 7. No number moved: 6 of 9 things on the list are still
  offered to at least one AI model today.
- **Four of the five small fixes from the check of the record fixes are applied**
  (`docs/reviews/2026-11-18-check-of-record-fixes.md`). The retirement-interview caution uses its
  page's word "misaligned" and quotes "in ways that models are less likely to find concerning".
  Each record now carries a `[checks]` table saying when it was checked against its sources,
  when it was changed, and when those changes were checked, and the entry page builds its
  sentence from that table, because the fixed sentence in the page template was untrue for the
  survey of AI researchers (nothing to correct) and would have been untrue for any later record;
  `scripts/compute.py` refuses a table with missing or out-of-order dates. About no longer says
  the corrections are unchecked. Dated notes are added under two entries in the research draft,
  and completed under two more (corrected 2026-11-18: this line first said "three dated notes are
  added"). The finding
  on who made the second check is left for John, with open question 7. No number moved: 6 of 9
  things on the list are still offered to at least one AI model today.
- **The remaining fixes from the two second checks are applied** to eight records and to the
  site's text: the welfare-assessment record now files the 2026 trade-off answers as statements,
  not choices made at a cost; two cautions now say what their pages say; the retired-model
  record says the other developer announced a withdrawal, not that it made one; the Microsoft AI
  arguments are filed as the cost of seeing more than is there; and the entry pages say a second
  check was made. No number moved: 6 of 9 things on the list are still offered to at least one
  AI model today. Notes are in `docs/research/2026-11-17-first-entries.md`.

## 2026-11-17

- **First version of the site built, on this Mac only.** Nothing is published, pushed or
  deployed. Pages: home, the list, one page for each of thirteen entries, About, Still Asking,
  and a page for an address that does not exist.
- **Thirteen records added**, all a first pass, turned from the drafts in
  `docs/research/2026-11-17-first-entries.md` with no fact changed. Nine are things on the
  list and four sit beside it and are not counted. Two drafts were left out
  (`docs/first-version-choices.md`, part 3).
- **The number is worked out for the first time: 6 of 9** things on the list are offered to at
  least one AI model today. It is in `data/headline.json`, written by `scripts/compute.py`.
  The list holds only things a dated source could be found for, so the number reads high and
  the home page says so.
- **Scripts added:** `scripts/compute.py` (checks the records, works out the number),
  `scripts/export.py` (the only reader of the data for the site), `scripts/check_site.py`
  (refuses a built page that breaks a rule of public text), `scripts/test_compute.py`
  (20 tests) and `scripts/pictures.sh`.
- **Every design point the build needed is a provisional choice by a session**, not a ruling,
  and is listed in `docs/first-version-choices.md`.
- No license files were added (choice 15 in that document).
