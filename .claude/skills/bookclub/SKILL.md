---
name: bookclub
description: Claude Mag Book Club — write reading-companion articles about the books Tom is reading (commentary and summary, ideas to think about, what readers say, related reading), spoiler-free to where he is, and send them as a Book Club edition or as part of the weekly issue.
---

# Claude Mag Book Club

Used two ways:
- **Weekly:** the `mag` skill adds one Book Club article to each weekly issue.
- **Ad hoc:** Tom asks for a Book Club on one or more books ("run a Book Club on X").
  That's its own issue, a **Book Club edition**.

## 1. Which books, and where he's up to
`reading.md` lists his current books, where he's up to, and what he's finished. Ask with
AskUserQuestion, one question per current book: "Same place", "Further on" (he types where
in Other), "Finished", "Stopped". Offer Other to add a new book. Update `reading.md` and
commit it. For an ad-hoc request about a book that isn't in `reading.md`, add it; if you
can't tell whether he has read it, ask before writing anything that could spoil it.

## 2. Research
WebSearch only; don't open pages yourself. Look for Goodreads reviews and discussion
threads, book-club guides, critics' reviews, interviews, author talks, YouTube discussions
(titles, descriptions, and transcript excerpts that appear in results). Prefer readers and
critics who say something specific. Note each source's URL. Say plainly when you couldn't
find something (e.g. no spoiler-free video discussion) rather than inventing it.

## 3. No spoilers
Everything up to where he is, nothing past it: no themes, twists or endings beyond his
place, even when the sources lead with them. Study guides often connect early symbols to
the ending; leave those connections out. If he has finished, the whole book is open. Non-fiction
(e.g. philosophy, psychology) can be covered whole unless he asks otherwise.

## 4. Tie it to his threads
Read `interests.md` ("Ongoing threads", "Topics I love", "Recent signals") and the last few
issues' picks. Tom wants each piece to connect to what Claude Mag and his wellness project
explore: psychology, philosophy and relationships (attachment, jealousy, grief, love without
clinging, Stoics, Buddhist ideas, ACT, Kundera). Make the connections where they're honest;
don't force them.

## 5. Write
One HTML fragment per book in `issues/<id>/`, e.g. `anna-karenina.html` (h2/h3/p/ul/ol/
blockquote only; no html/body tags), ~1,200–2,000 words, plain British English:
- **Commentary and summary**, up to his place: what happens, how it's built, what to notice.
- **What readers are saying**: the main currents, paraphrased. Quotes short (25 words at
  most), attributed, and few.
- **Ideas to think about**: 5–9 questions and observations for self-reflection.
- **Related reading**: 2–3 books, each with a short summary and what book clubs and
  reviewers say that connects it to his current reading.
- **Sources**: the pages used, with links.
Our own words, so the files can be committed. Never paste reviews or transcripts.

## 6. picks.yaml
Each piece is a `file` pick:
```yaml
- title: "<Book>: <angle>"
  file: issues/<id>/<book>.html
  section: bookclub
  author: Claude
  source: Claude Mag Book Club
  note: One line on the angle.
```
**Ad-hoc Book Club edition:** its own issue, the next free suffix this week
(`2026-W50-4` etc.), with `edition: bookclub` at the top of `picks.yaml` and a short
`note`. Its Kindle title is `50.3 · Claude Mag Book Club · 2026`: the issue number is the
week, and ad-hoc extras that week are decimals (`-2` → `.1`, `-3` → `.2`). The cover is
green and gold with the number large.

## 7. Check and send
Dry-build first (no network needed for written pieces):
`python -m mag build --issue <id> --out <scratchpad>/<id>` and `python -m epubcheck <epub>`.
Look at the cover (unzip `EPUB/cover.png`). Then commit `issues/<id>/` (and `reading.md`)
straight to `main` and push; that starts `build-send`. Wait for `issues/<id>/sent.json` on
`origin/main` and report back.
