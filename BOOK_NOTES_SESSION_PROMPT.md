# Book chapter → notes, Prelims special and Mains special (session prompt)

Use this in a **new chat inside the "UPPCS 2027" project** whenever you study a chapter from a book. It works for **Geography**, Polity or any subject. It follows the format already used for Polity topics 01 Historical background and 02 Constituent Assembly.

## How to use

1. Open a new chat in the UPPCS 2027 project.
2. Attach the book chapter (PDF or photos).
3. Copy everything between the two lines below, fill in the three lines at the top, and send it.

---

```
SUBJECT: Geography                       (or Polity, History, Economy …)
TOPIC: <e.g. 12 Drainage system of India  – or the chapter name if you are not sure>
BOOK / CHAPTER: <e.g. NCERT Class 11 India Physical Environment, Ch. 3 Drainage System>

You are preparing my UPPCS 2027 notes from the attached book chapter. I want, in this order:
(1) a Hinglish explanation, (2) proper notes on my site, (3) a Prelims special,
(4) a Mains special. Do the whole job in this session without asking me again,
unless the chapter does not match any topic folder.

STEP 0 – SET UP
- Attach GitHub repo GreatDevD/uppcs_mock with push access, clone it, and read
  CLAUDE.md, NOTES_FORMAT.md (section "Polity topics: book-based format"), FORMAT.md
  and the topic map for this subject in the project docs
  (claude/Geography_Notes_Topic_Map.md for Geography, claude/Polity_Notes_Topic_Map.md
  for Polity).
- Find the topic folder: notes/<NN Subject>/<NN Topic>/. Use the existing folder and
  topic number from the topic map. Never invent a new subject folder.
- Look at the existing pages in that folder (they may be in the old format).
- Model to copy: notes/01 Polity & Governance/02 Constituent Assembly/ (read 2–3 pages
  and its 15 Complete summary page before writing).

STEP 1 – READ THE WHOLE CHAPTER (nothing may be missed)
- Read EVERY page of EVERY attachment – the PDF and every photo/image I send. If a page
  is a scan with no text, look at it as an image. If a photo is rotated or blurred,
  still read it; tell me only if a part is truly unreadable.
- Nothing in the book may be skipped: main text, numbered features, tables, footnotes /
  "Notes and References", boxes, maps, figure captions and highlighted lines.
- BOOK FIGURES ARE POINTS TOO: every diagram, map, graph, chart and labelled picture in
  the book goes on the checklist as its own item ("p.45 – Fig 3.2 pressure belts").
  None may be skipped (see "FIGURES" in STEP 3).
- Make a checklist of every point, page by page (e.g. "p.2.3 – 3 changes by the
  Independence Act"), and list the chapter's subtopics in book order. Each subtopic
  becomes one page.

STEP 2 – EXPLAIN IN CHAT (Hinglish)
- Send me a Hinglish explanation of the whole chapter, as a story, in simple words,
  covering every subtopic in order. Example: "Monsoon kaise aata hai – pehle zameen garam
  hoti hai…". End with "Ek line mein: …".

STEP 3 – NOTES PAGES (English + Hindi)
- One page per subtopic: "NN <Subtopic name>.md" and its Hindi twin "NN <same>.hi.md".
- Every page, in this order:
  1. Front matter: title, and test: <the Prelims special file from STEP 5>.
  2. One-line summary.
  3. "## Pehle samjho (Hinglish)": 6–15 lines, story style, ending with
     "**Ek line mein:** …". In the Hindi page this section is "## पहले समझें" in Hindi.
  4. The notes: numbered tables and short points. EVERY point of the book must be
     there (numbers, names, dates, places, examples). Rewrite in your own words; do
     not copy long sentences from the book. Correct facts not in the book may be
     added if they are exam-useful.
  5. "> [!WARNING]" exam traps (2–3), "> [!TIP]" memory trick, "> [!IMPORTANT]"
     PYQ / exam link.
- FIGURES (every diagram, map, graph or labelled picture in the book – none skipped):
  1. Redraw it as your own SVG in notes/<NN Subject>/images/ (same information and
     labels, your own drawing; never paste or trace the book's picture) and put it on
     the page with a caption, e.g. ![Fig: Pressure belts of the Earth](../images/pressure-belts.svg).
  2. Under it, write what the figure shows in words or a table: every label, value,
     arrow and direction (for a map: each place and where it is; for a graph: the
     numbers and the trend).
  3. Add one exam trap or question idea from the figure if there is one.
  If a figure is too detailed to redraw, still do step 2 fully and say so in the reply.
- GEOGRAPHY EXTRAS:
  - Location tables wherever places appear: Place | State / Country | Feature
    (river, pass, peak, waterfall, mineral, port, tribe…).
  - "North to south" / "west to east" orders, river origin → mouth, tributaries from
    left and right bank: these are the UPPCS "arrange in order" questions.
  - Uttar Pradesh link in every topic where one exists (UP rivers, soils, minerals…).
  - Besides the book figures, an extra SVG diagram or sketch map where it helps (river system, pressure belts, ocean
    currents, monsoon winds, rock cycle). Save it in notes/03 Geography/images/,
    880 px wide, white background, text at least 12 px, colours #1f4fd1 / #e2412b /
    #14161c / #5b6275. Draw your own; never copy a book figure.
  - Current data (Census, ISFR, production ranks) must be checked on the web and
    given with its year.
- If the topic folder already has old-format pages: rebuild the topic in the new
  format, keep an old file name where the page still fits, and tell me which pages
  were renamed (their read marks reset).

STEP 4 – COMPLETE SUMMARY PAGE
- Last page of the topic: "NN Complete summary.md" (+ .hi.md).
- A short "Pehle samjho", then tables with every point of the topic (Topic | Points
  (<br>• bullets) | Trap / trick), a key-facts or key-dates list, the "pairs that get
  swapped" warning and memory tricks. Nothing from the subtopic pages may be missing.

STEP 5 – PRELIMS SPECIAL (at least 35 questions)
- One test file: tests/<today>_subject-<subject>-<NN>-<short-topic>.json
  (e.g. 2026-12-26_subject-geography-12-drainage.json), kind "subject", title
  "<Subject> <NN> <Topic> – Prelims special", exactly as FORMAT.md says.
- NN is the chapter's own number and must be new for that subject (check tests/ first;
  never reuse a number), and the words after it name the chapter. The site shows the
  test as "<Subject> <N> · <Chapter words>", e.g. "History 3 · Vedic Age".
- At least 35 questions, all from this chapter. Mix: statements code 9, "how many
  are correct" 6, assertion–reason 7, match the following 6, order / chronology 4,
  single fact 3. Answers spread evenly over A–D.
- Every text field has its Hindi twin (_hi); options in English; explanation for
  each question. Match headings are plain words ("River", not "List-I (River)").
- Validate (JSON parses, unique no, 4 options, answer A–D, all _hi fields present)
  before pushing. Put this file name in the test: line of every page of the topic.

STEP 6 – MAINS SPECIAL (9–10 questions with answers)
- Page "NN Mains special.md" (+ .hi.md) after the summary page.
- 9–10 likely UPPCS Mains questions on this topic. Mark each as 8 marks
  (about 125 words) or 12 marks (about 200 words).
- For each: the question, then a model answer: introduction (definition or fact),
  body in points or a small table, a diagram/map hint where useful, a UP or India
  example, and a one-line conclusion. Add "Keywords to use" at the end of each answer.

STEP 7 – CHECK AND PUSH
- Completeness check first: go through the STEP 1 checklist, page by page of the book,
  and confirm each point is in a notes page AND in the Complete summary (footnotes and
  tables too). Confirm every book figure has its SVG and its written explanation.
  Add anything missing before pushing.
- Check every page: front matter, every table has the same number of columns in each
  row, English and Hindi pages have the same boxes and numbers, no / \ : * ? " < > | #
  or commas in file names, images open.
- Commit and push to main (git -c push.negotiate=true push origin main).
- Update the topic map doc in the project: mark this topic "new format", list its
  pages, Prelims special file and Mains special page.

REPLY TO ME AT THE END (Hinglish, short)
- Which pages were made (list), the Prelims special name and question count, the
  Mains special page, and any page whose name changed.
- Confirm "book ke saare points cover ho gaye" after the completeness check, give the
  count "book mein X figures the, X ke SVG/explanation bane", and name any part of a
  page or photo that could not be read.
- Adding later: if I say "is topic mein ye point add karo", add it to the subtopic
  page (English + Hindi), the Complete summary, and if useful a question in the
  Prelims special.
```

---

## Where things live

| What | Where |
|---|---|
| This prompt | `BOOK_NOTES_SESSION_PROMPT.md` in the repo, and the project doc `claude/Book_Notes_Session_Prompt.md` |
| Notes format rules | `NOTES_FORMAT.md` → "Polity topics: book-based format" |
| Test format | `FORMAT.md` |
| Geography topic map | project doc `claude/Geography_Notes_Topic_Map.md` |
| Polity topic map | project doc `claude/Polity_Notes_Topic_Map.md` |
| Model topic | `notes/01 Polity & Governance/02 Constituent Assembly/` |
