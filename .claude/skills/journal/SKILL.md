---
name: journal
description: CM Monthly Journal — once a month, write ~10 self-reflection prompts drawing together that month's Book Club reading, Claude Mag picks and Tom's psychology threads, and send it to Kindle as its own edition (CM Monthly Journal - MON YYYY).
---

# CM Monthly Journal

Once a month (the `mag` skill triggers it on the last weekly run of the month, or Tom asks).
One short issue: about ten questions to sit with, ask himself and journal on.

## 1. Gather the month
- **Book Club:** `reading.md`, and the Book Club pieces sent this month
  (`issues/*/sent.json` with `section: bookclub`; the HTML is in `issues/<id>/*.html`).
- **Claude Mag:** this month's `issues/*/picks.yaml` and `sent.json`: what he chose, and
  especially the For Reflection guides.
- **Psychology and relationships:** `interests.md`: "Ongoing threads" (from his wellness
  conversations with Claude), "Every issue", and this month's "Recent signals", including
  what he pointedly skipped.
Claude can't see his other conversations directly; `interests.md` is the bridge. If a
recent conversation mattered and isn't reflected there, ask him for a line about it first.

## 2. Write ~10 prompts
`issues/<YYYY>-M<MM>/journal.html`, an HTML fragment (h2/h3/p/ol/blockquote):
- A short opening (3–4 sentences): the month's shape and the threads that ran through it.
- About ten prompts, grouped under 3–4 headings by theme (e.g. *Love and attachment*,
  *Fear and certainty*, *Work and worth*, *Body and rest*). Each prompt:
  - starts from something specific he read (name the book, chapter or article, with a
    one-line reminder of the idea), and
  - asks a real question of him: personal, concrete, answerable on paper, not rhetorical.
  - Mix kinds: a memory to examine, a pattern to notice, a belief to test, one small
    experiment for the coming month.
- A closing practice: one question to return to each week of the next month.
Plain British English. Gentle but not soft. No therapy-speak, no quotes longer than 25 words.

## 3. Send
`issues/<YYYY>-M<MM>/picks.yaml`:
```yaml
edition: journal
note: One or two sentences on the month.
picks:
  - title: "<Month>: ten questions to sit with"
    file: issues/<YYYY>-M<MM>/journal.html
    section: reflection
    author: Claude
    source: CM Monthly Journal
```
The Kindle title is `CM Monthly Journal - DEC 2026`, with a parchment, navy and plum
cover. Dry-build and epubcheck as in the `bookclub` skill, then commit straight to
`main` and push (starts `build-send`), wait for `sent.json`, and report back.
