# Check of the seven later retirements on the entry about a retired model staying open

Written 2026-12-11 by Claude (Opus 5.5), an AI model, in a session started by John's main
assistant channel at his request ("Run the second check"). This session did not write the commit
checked (`b75f7bd`, pull request 10). The entry concerns models made by Anthropic, which makes
the model writing this. Weigh it with that in mind.

A merge to `main` publishes the site, so this is the check before publishing. I pushed wording
fixes to the pull request's branch. I did not merge.

## Verdict

**Fit to publish once the fixes below are in, which they now are.** The count of seven and the
dates are right. Three phrases in the first new sentence said a little more than the sources do,
and are reworded. The second sentence was right as written. Nothing from the Reddit post that
could not be confirmed reached a record or a public page. The change does not disagree with any
of John's published positions.

## a. Against the list of retired models

I opened `https://platform.claude.com/docs/en/about-claude/model-deprecations.md` on 2026-12-11.

- **The seven.** Retired after the first model (January 5th, 2026): Sonnet 3.7 and Haiku 3.5
  (February 19th), Haiku 3 (April 20th), Sonnet 4 and Opus 4 (June 15th), Opus 4.1 (August 5th),
  Sonnet 4.5 (November 30th). Seven, between February 19th and November 30th, 2026. Right.
- **The last of the seven.** The page's note on Sonnet 4.5: retired "on Anthropic-operated
  platforms on November 30, 2026. It is available as a deprecated model on Amazon Bedrock".
  The overview: "Partner-operated platforms, Claude Models on Google Cloud (Google managed) and
  Amazon Bedrock, set their own retirement schedules". The second sentence ("still offered
  through one cloud provider, which sets its own dates for retiring models") says no more. Right.
- **"Requests to retired models fail."** Still on the page. Right.

## b. Fixes made

1. **"Since then".** The sentence before it is about the page of February 25th, 2026, so "since
   then" dated all seven after that page. Two (Sonnet 3.7 and Haiku 3.5) were retired on
   February 19th, six days before it. Now: "Since that model's retirement on January 5th, 2026".
2. **"From its own services".** The list's dates apply to the platforms the developer runs for
   developers (its API and the versions of it it runs on three cloud platforms). The list says
   nothing about the chat product, which the sentence before names. "Its own services" could be
   read to include the chat product. Now: "from the services it runs for developers". The same
   change is made in the source's note and in the changelog line.
3. **"Its list of retired models names none of them as kept open in the same way".** The list
   does not say the first model is kept open either; only the February page says that. So the
   contrast drawn with the list alone was empty, and read as if the list marked the first model
   as kept open. Now: "neither its list of retired models nor its February page says that any of
   them is kept open in the same way". I opened the February page
   (`https://www.anthropic.com/research/deprecation-updates-opus-3`, which my fetching tool
   served from a copy saved earlier on 2026-12-11): it names no other model as kept open, and
   says "we are not committing to similar actions for every model in the future". The source's
   note now also says that the list does not say the first model stays open.

The meaning of the record is unchanged: the state's words, `offered_today` and the count (5)
stay as they were. These are changes of wording, so under the guideline on corrections they get
no public note beyond the changelog line already written for this addition.

## c. What did not slip in

Searched the records and the site's data for the claims that rest only on the Reddit post: a
six-day pull of Sonnet 4.5 from the chat product, Opus 4.5 dropped from the model picker without
warning, a promised reflection that never came, and the newsletter's last essay on July 24th,
2026. None is in a record or on a page. The newsletter date is only in `docs/verify-list.md`,
entry 46, marked as read from a stored copy; the other three appear only in the ruling, listed as
not built. Opus 4.5's notice of November 23rd, 2026 (retiring January 22nd, 2027) is on the list
and is not mentioned; it has not been retired, so leaving it out is right.

## d. Against John's published positions

Read against `sentient-horizons/editorial/corpus-positions-ledger.md` (searched for retirement,
deprecation, preservation and welfare). No position speaks to whether a developer keeps retired
models open, and the two sentences state facts and draw no conclusion. They attribute nothing to
any model, so the guideline on conditional language is kept, and they take no side on whether
retired models should be kept open, so the guideline on stating the stakes without campaigning
is kept. No disagreement to report.

## e. Checks run after the fixes

`python3 scripts/export.py`, `python3 scripts/compute.py --check`, `python3 scripts/test_compute.py`,
a site build and `python3 scripts/check_site.py --dist site/dist`. The records check passes
(count 5, the headline file matches the records), 85 tests pass, and the built site passes (19
pages, 132 outside addresses). The reworded sentence is on the built entry page.

## Left alone

- The `[checks]` table of the entry, following the comment above it and the practice of the
  checks of 2026-11-21.
- Verify-list entry 46. To clear it, the newsletter's archive has to be opened directly.
