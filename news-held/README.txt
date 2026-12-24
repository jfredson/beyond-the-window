Held news posts

This folder holds news posts that are written and checked but not published. The site is built from
site/src/content/news/, so nothing here appears on beyondthewindow.org.

They wait here for John's yes. Each week a scheduled job drafts posts from the weekly sweep
(docs/weekly-sweep.md), puts them here, and lists them on one task in TimeAssembler. John answers
yes or no per post. On a yes, a second job moves the post into the site under the day it goes live,
draws its card, runs every one of the site's own checks, and pushes. On a no, it removes the draft.

- A post here is always of the kind "a story from the field" (kind: story). It changes no record, no
  count and no entry's state. Those changes go to John in the usual way.
- A post is impersonal, and its title and summary name no AI model or developer. Its body may
  (docs/rulings/2026-12-11-the-news-section.md, points 2 and 3).
- A story whose news is what an AI model said about itself is not drafted. It is named in the drafting
  job's report, because such a post goes to John before it is written (point 4 of the same ruling).
- checks/ holds each post's notes on what was checked, which move to docs/news-checks/ when the post is
  published.
- story_date in a post's frontmatter is the day the news itself happened. The file name's date is the
  day it was drafted, and is replaced on publishing.

The design, the tool and its rules: docs/held-news.md and tools/held-news/ in the timeassembler
repository. Added 2026-12-24.
