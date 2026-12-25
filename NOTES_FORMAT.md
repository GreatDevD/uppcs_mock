# Notes format

Notes live in the `notes/` folder. The site builds the Notes section from the folder names, so adding a file is enough.

Use [NOTES_PROMPT_TEMPLATE.md](NOTES_PROMPT_TEMPLATE.md) to have any AI write a page in this format.

## Subject folders

`01 Polity & Governance`, `02 History & Culture`, `03 Geography`, `04 Environment & Ecology`, `05 Science & Technology`, `06 Economy`, `07 Current Affairs`, `08 Schemes & Social Development`, `09 UP Special`, `10 International Relations`, `11 CSAT`, `12 Constitution of India`.

`12 Constitution of India` holds the official text of the Constitution (Legislative Department edition as on 1 May 2026): an index of all Articles, the Preamble, one topic per Part, the twelve Schedules and the amendments. It was generated from the official PDF, so do not hand-edit its wording; regenerate it from a newer official edition instead. On the site it appears as the first group inside Polity & Governance (the files stay in this folder, so reading status is kept). Topic numbers for Polity are listed in NOTES_PROMPT_TEMPLATE.md.

## Polity topics: book-based format

Polity notes follow the standard book (Laxmikanth) chapter by chapter. `01 Historical background` and `02 Constituent Assembly` are the model; every other Polity topic is rebuilt the same way. **Geography and every other subject use the same format** when a book chapter is given; the session prompt is `BOOK_NOTES_SESSION_PROMPT.md`.

- **One page per subtopic** (one Act, one committee list, one stage), numbered in book order.
- Each page: summary line → `## Pehle samjho (Hinglish)` (Hindi page: `## पहले समझें`), a short story-style explanation ending with "Ek line mein" → the notes as numbered tables, every book point included → `[!WARNING]` traps, `[!TIP]` memory trick, `[!IMPORTANT]` exam link.
- Facts not in the book can be added if they are correct and exam-useful.
- The **last page of each topic is `NN Complete summary`**: tables with every point of the topic plus a key-dates list.
- **Adding a point later**: add it to the subtopic page (English and Hindi) **and** to the Complete summary. Do not rename existing files.
- **Prelims special** (planned): at least 35 prelims-pattern questions per topic, as a test in `tests/`, linked from the topic's pages.
- **Mains special** (planned): one page per topic, `NN Mains special.md`, with 9–10 likely Mains questions and model answers.

## Folders and files

```
notes/
  01 Polity & Governance/              ← subject
    images/                            ← images for this subject
      company-acts-timeline.svg
    01 Historical background/          ← topic
      02 Regulating Act 1773.md        ← one page (subtopic)
      02 Regulating Act 1773.hi.md     ← optional Hindi version of the same page
      21 Complete summary.md
    02 Constituent Assembly/
      01 Demand for a Constituent Assembly.md
```

- The leading number sets the order and is hidden on the site. Use two digits (`01`, `02` … `10`).
- The rest of the name is shown as the title. Avoid `/ \ : * ? " < > |` and `#` in names.
- Each `.md` file is one page. Keep a page to one subtopic.
- A `<name>.hi.md` next to a page is its Hindi version; the page then shows a हिंदी / English button.

## Inside a page

```markdown
---
title: Regulating Act, 1773
test: 2026-12-18_subject-polity-01.json
---

One-line summary of the subtopic.

![Caption shown under the image](../images/company-acts-timeline.svg)

## Section heading

- Point
- Point

| Column | Column |
|---|---|
| … | … |

> [!WARNING]
> An exam trap (shown as a red "Exam trap" box).

> [!TIP]
> A memory trick (green "Memory trick" box).

> [!IMPORTANT]
> Where it was asked or which test covers it (blue "In the exam" box).

> [!NOTE]
> Any other side note (grey "Note" box).
```

- `title` (optional) replaces the file name as the page heading.
- `test` (optional) is a file in `tests/`; the page then shows a "Practice questions on this topic" button.
- Images use paths relative to the page. SVG diagrams scroll sideways on phones and open full size when tapped.
- Standard Markdown works: headings, bold, lists, tables, links.

## Read / revise tracking

"Mark as read" and "Revise later" are saved per person in the **NoteStatus** tab of the Google Sheet, keyed by the page path. Renaming or moving a page file resets its status.
